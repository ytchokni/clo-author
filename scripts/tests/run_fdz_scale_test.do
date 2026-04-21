* run_fdz_scale_test.do — Tests all reghdfe specs at FDZ scale
* Runs each regression in isolation to identify which FE structures work
*
* NOTE: Instead of `do utils.do` (which has inline data-creation code that
* requires FDZ originals), we inline the two program definitions we need:
* create_event_dummies and save_summary_stats.

version 18
clear all
set maxvar 20000
set emptycells drop
set more off

local project_root "/Users/yogamtchokni/Dropbox/Apps/Overleaf/jmp-asylum"

global data "`project_root'/Code/logs/next_transfer_out/testdata"
global out  "`project_root'/Code/logs/next_transfer_out/testout"
global log  "`project_root'/Code/logs/next_transfer_out/testlog"
global prog "`project_root'/Code/logs/next_transfer_out/testprog"
global test = 0

global evt_min = -5
global evt_max = 11
global evt_ref -1
global max_dur = 11
global min_year = 2016
global max_year = 2018
global controls  i.p_geschl i.p_famst birthy under18
global main_panel_dataset "${data}/05_application_panel_arson_25km.dta"

cap log close
log using "`project_root'/Code/tests/fdz_scale_test.log", replace

timer clear
local n_pass = 0
local n_fail = 0
local failures ""

********************************************************************************
* PROGRAM DEFINITIONS (inlined from utils.do — skipping inline data creation)
********************************************************************************

capture program drop create_event_dummies
program define create_event_dummies
    syntax, event_time(varname) [evt_min(integer -12) evt_max(integer 12) evt_ref(integer -1)]

    * Drop existing dummies if they exist
    capture drop pre_* post_*

    di as result "Creating event time dummies with reference period = `evt_ref'"

    local evt_max = `evt_max' -1

    * Create dummies for all periods except reference
    forvalues t = `evt_min'/`evt_max' {
        if `t' != `evt_ref' {
            * Calculate distance from reference
            local dist = `t' - `evt_ref'

            if `dist' < 0 {
                * Pre-reference period
                gen pre_`=abs(`dist')' = (`event_time' == `t')
                label var pre_`=abs(`dist')' "Event time = `t' (ref-`=abs(`dist')')"
                qui replace pre_`=abs(`dist')' = 0 if missing(pre_`=abs(`dist')')
            }
            else {
                * Post-reference period
                gen post_`dist' = (`event_time' == `t')
                label var post_`dist' "Event time = `t' (ref+`dist')"
                qui replace post_`dist' = 0 if missing(post_`dist')
            }
        }
    }

    * Count dummies created
    di as text "  Reference period: `evt_ref' (omitted)"
    di as text "  Pre-reference dummies: pre_1 to pre_`=abs(`evt_min' - `evt_ref')' (periods `evt_min' to `=`evt_ref'-1')"
    di as text "  Post-reference dummies: post_`=`evt_ref'+1-`evt_ref'' to post_`=`evt_max'-`evt_ref'' (periods `=`evt_ref'+1' to `evt_max')"
    di as text " Nevertreated also coded as zeros"
end

capture program drop save_summary_stats
program define save_summary_stats
    syntax, [outcome(string)]

    sum `outcome' if e(sample)
    estadd scalar mean_outcome = r(mean)

    egen max_outc = max(`outcome'), by(id)
    bysort id:gen n = _n
    sum max_outc if e(sample) & n == 1
    estadd scalar mean_outcome_id = r(mean)
    drop n max_outc

    count if event_time > -1 & e(sample) == 1
    estadd scalar tot_treat = r(N)

    unique id if  e(sample) == 1
    estadd scalar n_unique = r(unique)

end

********************************************************************************
* LOAD DATA
********************************************************************************
disp in red "Loading FDZ-scale panel..."
timer on 1
use "${main_panel_dataset}", clear
timer off 1
timer list 1
disp in red "Loaded: " _N " observations"

drop if time_since_app > $max_dur
keep if inrange(year,$min_year,$max_year)

* Risk sets
gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

* Event dummies — use inlined program definition
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

gen in_window = inrange(event_time,$evt_min,$evt_max)
keep if (in_window == 1 | nevertreat == 1)

gen same_county_flag = same_county
gen yr_post = inrange(event_time,0,11)

disp in red "Estimation sample: " _N " observations"
disp in red "Persons: "
unique id

********************************************************************************
* TEST 1: Main OLS Spec 1 — b_app k_app time_since_app#time#nation
*   (06a_ols_specification.do — the hazard-type FE)
********************************************************************************
disp in red "========================================"
disp in red "TEST 1: Spec 1 — b_app + k_app + duration#time#nation"
disp in red "========================================"
timer on 2
capture noisily {
    reghdfe dec_acc pre_* post_* ${controls} if risk_acce, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
}
timer off 2
if _rc == 0 {
    disp in green ">>> TEST 1: PASSED"
    timer list 2
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 1: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 1"
}

********************************************************************************
* TEST 2: Main OLS Spec 2 — b_app k_app#time time_since_app#time#nation
*   (06a_ols_specification.do with residence-month FE)
********************************************************************************
disp in red "========================================"
disp in red "TEST 2: Spec 2 — b_app + k_app#time + duration#time#nation"
disp in red "========================================"
timer on 3
capture noisily {
    reghdfe dec_acc pre_* post_* ${controls} if risk_acce, ///
        absorb(b_app k_app#time time_since_app#time#nation) cluster(b_app)
}
timer off 3
if _rc == 0 {
    disp in green ">>> TEST 2: PASSED"
    timer list 3
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 2: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 2"
}

********************************************************************************
* TEST 3: Spec 3 — same as Spec 2 but drop same_county
*   (06a_ols_specification.do Column 3)
********************************************************************************
disp in red "========================================"
disp in red "TEST 3: Spec 3 — drop same county"
disp in red "========================================"
timer on 4
capture noisily {
    reghdfe dec_acc pre_* post_* ${controls} if risk_acce & same_county_flag == 0, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
}
timer off 4
if _rc == 0 {
    disp in green ">>> TEST 3: PASSED"
    timer list 4
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 3: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 3"
}

********************************************************************************
* TEST 4: Full protection outcome (dec_fluc) — same FE
********************************************************************************
disp in red "========================================"
disp in red "TEST 4: dec_fluc with Spec 1 FE"
disp in red "========================================"
timer on 5
capture noisily {
    reghdfe dec_fluc pre_* post_* ${controls} if risk_fluc, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
}
timer off 5
if _rc == 0 {
    disp in green ">>> TEST 4: PASSED"
    timer list 5
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 4: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 4"
}

********************************************************************************
* TEST 5: DiD FE — b_app#nation k_app time_since_app#time#nation
*   (13_did_model.do)
********************************************************************************
disp in red "========================================"
disp in red "TEST 5: DiD FE — b_app#nation + k_app + duration#time#nation"
disp in red "========================================"
timer on 6
capture noisily {
    reghdfe dec_acc yr_post ${controls} if risk_acce, ///
        absorb(b_app#nation k_app time_since_app#time#nation) cluster(b_app)
}
timer off 6
if _rc == 0 {
    disp in green ">>> TEST 5: PASSED"
    timer list 6
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 5: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 5"
}

********************************************************************************
* TEST 6: DiD with k_app#time FE — b_app#nation k_app#time time_since_app#time#nation
*   (13_did_model.do fe2)
********************************************************************************
disp in red "========================================"
disp in red "TEST 6: DiD FE2 — b_app#nation + k_app#time + duration#time#nation"
disp in red "========================================"
timer on 7
capture noisily {
    reghdfe dec_acc yr_post ${controls} if risk_acce, ///
        absorb(b_app#nation k_app#time time_since_app#time#nation) cluster(b_app)
}
timer off 7
if _rc == 0 {
    disp in green ">>> TEST 6: PASSED"
    timer list 7
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 6: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 6"
}

********************************************************************************
* TEST 7: Interaction model — c.yr_post##c.measure
*   (07_news_specification.do)
********************************************************************************
disp in red "========================================"
disp in red "TEST 7: Interaction model (news)"
disp in red "========================================"

* Create a fake interaction variable
gen fake_measure = rnormal()

timer on 8
capture noisily {
    reghdfe dec_acc c.pre_*##c.fake_measure c.post_*##c.fake_measure ${controls} if risk_acce, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
}
timer off 8
if _rc == 0 {
    disp in green ">>> TEST 7: PASSED"
    timer list 8
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 7: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 7"
}

********************************************************************************
* TEST 8: Stacking FE — group(b_app nation cohort) group(k_app cohort) group(duration time nation cohort)
*   (15_stacking.do)
********************************************************************************
disp in red "========================================"
disp in red "TEST 8: Stacking FE (grouped)"
disp in red "========================================"

* Create fake cohort variable
gen cohort = t_treat if nevertreat == 0
replace cohort = 672 if nevertreat == 1  // dummy cohort for never-treated

egen c_b_nat = group(b_app nation cohort)
egen c_k_app = group(k_app cohort)
egen c_hz = group(time_since_app time nation cohort)

timer on 9
capture noisily {
    reghdfe dec_acc yr_post ${controls} if risk_acce, ///
        absorb(c_b_nat c_k_app c_hz) cluster(b_app)
}
timer off 9
if _rc == 0 {
    disp in green ">>> TEST 8: PASSED"
    timer list 9
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 8: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 8"
}

********************************************************************************
* TEST 9: Residence treatment clustering — cluster(k_app_ags)
*   (12_residence_treatment.do)
********************************************************************************
disp in red "========================================"
disp in red "TEST 9: Residence treatment — cluster by county"
disp in red "========================================"
timer on 10
capture noisily {
    reghdfe dec_acc pre_* post_* ${controls} if risk_acce, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(k_app_ags)
}
timer off 10
if _rc == 0 {
    disp in green ">>> TEST 9: PASSED"
    timer list 10
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 9: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 9"
}

********************************************************************************
* TEST 10: areg workaround for boottest
*   (17_wild_bootstrap.do)
********************************************************************************
disp in red "========================================"
disp in red "TEST 10: areg + boottest workaround"
disp in red "========================================"

egen fe_hz = group(time_since_app time nation)

timer on 11
capture noisily {
    areg dec_acc pre_* post_* ${controls} i.k_app i.fe_hz if risk_acce, absorb(b_app) cluster(b_app)
}
timer off 11
if _rc == 0 {
    disp in green ">>> TEST 10: PASSED (areg)"
    timer list 11
    local n_pass = `n_pass' + 1

    * Now test boottest itself
    capture which boottest
    if _rc == 0 {
        disp in red "Testing boottest after areg..."
        capture noisily boottest post_7, cluster(b_app) reps(999) seed(12345)
        if _rc == 0 {
            disp in green ">>> boottest: PASSED"
        }
        else {
            disp in red ">>> boottest: FAILED (rc=" _rc ")"
        }
    }
    else {
        disp in yellow "boottest not installed — skipping"
    }
}
else {
    disp in red ">>> TEST 10: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 10"
}

********************************************************************************
* TEST 11: testparm pre_* after reghdfe
*   (06a_ols_specification.do — pre-trend F-test)
********************************************************************************
disp in red "========================================"
disp in red "TEST 11: testparm pre_* + lincom"
disp in red "========================================"
timer on 12
capture noisily {
    qui reghdfe dec_acc pre_* post_* ${controls} if risk_acce, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
    testparm pre_*
    lincom (pre_1 + pre_2 + pre_3 + pre_4) / 4
}
timer off 12
if _rc == 0 {
    disp in green ">>> TEST 11: PASSED"
    timer list 12
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 11: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 11"
}

********************************************************************************
* TEST 12: Balance test FE — b_app k_app time (simpler)
*   (14_balancing.do)
********************************************************************************
disp in red "========================================"
disp in red "TEST 12: Balance test FE — b_app k_app time"
disp in red "========================================"

gen single_male = p_geschl == 1 & p_famst == 1

timer on 13
capture noisily {
    reghdfe single_male pre_* post_* if time_since_app == 0, ///
        absorb(b_app k_app time) cluster(b_app)
}
timer off 13
if _rc == 0 {
    disp in green ">>> TEST 12: PASSED"
    timer list 13
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 12: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 12"
}

********************************************************************************
* TEST 13: PPML specification
*   (06_ppml_specification.do)
********************************************************************************
disp in red "========================================"
disp in red "TEST 13: PPML (ppmlhdfe)"
disp in red "========================================"
timer on 14
capture noisily {
    ppmlhdfe dec_acc pre_* post_* ${controls} if risk_acce, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
}
timer off 14
if _rc == 0 {
    disp in green ">>> TEST 13: PASSED"
    timer list 14
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 13: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 13"
}

********************************************************************************
* TEST 14: esttab output after stored estimates
********************************************************************************
disp in red "========================================"
disp in red "TEST 14: eststo + esttab pipeline"
disp in red "========================================"
eststo clear
timer on 15
capture noisily {
    eststo acce_1: reghdfe dec_acc pre_* post_* ${controls} if risk_acce, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
    save_summary_stats, outcome(dec_acc)

    eststo fluc_1: reghdfe dec_fluc pre_* post_* ${controls} if risk_fluc, ///
        absorb(b_app k_app time_since_app#time#nation) cluster(b_app)
    save_summary_stats, outcome(dec_fluc)

    esttab acce_1 fluc_1, ///
        keep(pre_* post_*) ///
        b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
        title("Test esttab output") mtitles ///
        scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved" "tot_treat Treated Periods" "n_unique Persons") ///
        replace
}
timer off 15
if _rc == 0 {
    disp in green ">>> TEST 14: PASSED"
    timer list 15
    local n_pass = `n_pass' + 1
}
else {
    disp in red ">>> TEST 14: FAILED (rc=" _rc ")"
    local n_fail = `n_fail' + 1
    local failures "`failures' 14"
}


********************************************************************************
* SUMMARY
********************************************************************************
disp in red ""
disp in red "========================================"
disp in red "FDZ-SCALE REGRESSION TEST SUMMARY"
disp in red "========================================"
disp in red "PASSED: `n_pass'"
disp in red "FAILED: `n_fail'"
if `n_fail' > 0 {
    disp in red "Failed tests: `failures'"
}
disp in red "========================================"

timer list

log close
