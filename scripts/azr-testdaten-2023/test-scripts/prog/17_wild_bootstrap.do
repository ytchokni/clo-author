*// FDZ Visit — NEW PROGRAM
* Wild Cluster Bootstrap P-Values
* Addresses small-cluster concern (48 BAMF offices)
*--------------------------------------------------------------------------------

cap log close
log using "${log}/17_wild_bootstrap.log", replace

********************************************************************************
* Description
********************************************************************************
* With only 48 clusters, conventional cluster-robust SEs may over-reject.
* This program computes wild bootstrap p-values (Roodman et al. 2019)
* for the peak effect months and pre-trend joint test.
*
* Method: Frisch-Waugh-Lovell residualization.
* boottest does not work after reghdfe with multiple absorbed FE.
* Solution: partial out all FE from Y and X using reghdfe resid(),
* then run OLS on residuals → identical coefficients, and boottest works.
*
* Requires: boottest (preferred) or cgmwildboot (fallback)
********************************************************************************

* Check package availability
capture which boottest
local has_boottest = (_rc == 0)

capture which cgmwildboot
local has_cgmwildboot = (_rc == 0)

if `has_boottest' == 0 & `has_cgmwildboot' == 0 {
    disp in red "ERROR: Neither boottest nor cgmwildboot available."
    log close
    error 199
}

if `has_boottest' {
    disp in green "Using boottest (Roodman et al. 2019)"
}
else {
    disp in yellow "boottest unavailable — using cgmwildboot fallback"
}

use "${main_panel_dataset}", clear

if $test == 1 sample 1

drop if time_since_app > $max_dur
keep if inrange(year,$min_year,$max_year)

* Define risk set
gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

* Create event time dummies
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

gen in_window = inrange(event_time,$evt_min,$evt_max)
keep if (in_window == 1 | nevertreat == 1)

global fe b_app k_app time_since_app#time#nation

* Build list of all regressors (event dummies + controls)
* pre_1..pre_4 post_1..post_11 + i.p_geschl i.p_famst birthy under18
unab pre_vars : pre_*
unab post_vars : post_*
local all_x `pre_vars' `post_vars' birthy under18

* Create dummies for factor variables manually (needed for residualization)
tab p_geschl, gen(_geschl_)
tab p_famst, gen(_famst_)
* Drop one level each (reference category)
drop _geschl_1 _famst_1
unab geschl_dummies : _geschl_*
unab famst_dummies : _famst_*
local all_x `all_x' `geschl_dummies' `famst_dummies'

disp in red "Regressors to residualize: `all_x'"

********************************************************************************
* Specification 1: Main spec — b_app + k_app + duration#time#nation
* Frisch-Waugh residualization approach
********************************************************************************
disp in red "=== Specification 1: Main OLS (Frisch-Waugh) ==="

* Step 1: Report coefficients from full reghdfe (for the paper)
qui reghdfe dec_acce pre_* post_* ${controls} if risk_acce, absorb($fe) cluster(b_app)
estimates store full_acce

disp in red "Full model coefficients (for reporting):"
esttab full_acce, keep(pre_* post_*) b(3) se(3) star(* 0.10 ** 0.05 *** 0.01)

* Step 2: Frisch-Waugh residualization
* Partial out FE from outcome
disp in red "Residualizing outcome and regressors against FE..."
qui reghdfe dec_acce if risk_acce, absorb($fe) resid(r_dec_acce)

* Partial out FE from each regressor
foreach var of local all_x {
    qui reghdfe `var' if risk_acce, absorb($fe) resid(r_`var')
}

* Step 3: OLS on residualized data — coefficients identical to full reghdfe
* Collect residualized regressor names
local r_all_x ""
foreach var of local all_x {
    local r_all_x "`r_all_x' r_`var'"
}

disp in red "Running OLS on residualized data..."
qui reg r_dec_acce `r_all_x' if risk_acce, cluster(b_app)

* Verify coefficients match (display for log comparison)
disp in red "Residualized OLS coefficients (should match full model):"
disp "post_7 (full):  " _b[r_post_7]
disp "post_8 (full):  " _b[r_post_8]

* Step 4: boottest on the residualized OLS
if `has_boottest' {
    disp in red "Bootstrap: post_7 (k+6)"
    boottest r_post_7, cluster(b_app) reps(9999) seed(12345)

    disp in red "Bootstrap: post_8 (k+7)"
    boottest r_post_8, cluster(b_app) reps(9999) seed(12345)

    disp in red "Bootstrap: post_9 (k+8)"
    boottest r_post_9, cluster(b_app) reps(9999) seed(12345)

    * Joint test of peak months
    disp in red "Bootstrap: Joint test of peak months"
    boottest r_post_7 r_post_8 r_post_9, cluster(b_app) reps(9999) seed(12345)

    * Joint pre-trend test
    disp in red "Bootstrap: Joint pre-trend test"
    boottest r_pre_1 r_pre_2 r_pre_3 r_pre_4, cluster(b_app) reps(9999) seed(12345)
}
else {
    disp in red "cgmwildboot: peak months"
    cgmwildboot r_dec_acce `r_all_x' if risk_acce, cluster(b_app) bootcluster(b_app) reps(9999) seed(12345)
}

* Clean up residuals
drop r_dec_acce r_*


********************************************************************************
* Repeat for Full Protection (dec_fluc)
********************************************************************************
disp in red "=== Full Protection: Main Spec (Frisch-Waugh) ==="

* Report coefficients
qui reghdfe dec_fluc pre_* post_* ${controls} if risk_fluc, absorb($fe) cluster(b_app)

disp in red "Full model coefficients (fluc):"
esttab ., keep(pre_* post_*) b(3) se(3) star(* 0.10 ** 0.05 *** 0.01)

* Residualize
qui reghdfe dec_fluc if risk_fluc, absorb($fe) resid(r_dec_fluc)

foreach var of local all_x {
    cap drop r_`var'
    qui reghdfe `var' if risk_fluc, absorb($fe) resid(r_`var')
}

local r_all_x ""
foreach var of local all_x {
    local r_all_x "`r_all_x' r_`var'"
}

qui reg r_dec_fluc `r_all_x' if risk_fluc, cluster(b_app)

if `has_boottest' {
    disp in red "Bootstrap: post_7 (k+6) — fluc"
    boottest r_post_7, cluster(b_app) reps(9999) seed(12345)

    disp in red "Bootstrap: post_8 (k+7) — fluc"
    boottest r_post_8, cluster(b_app) reps(9999) seed(12345)

    disp in red "Bootstrap: post_9 (k+8) — fluc"
    boottest r_post_9, cluster(b_app) reps(9999) seed(12345)

    disp in red "Bootstrap: Joint peak — fluc"
    boottest r_post_7 r_post_8 r_post_9, cluster(b_app) reps(9999) seed(12345)

    disp in red "Bootstrap: Joint pre-trend — fluc"
    boottest r_pre_1 r_pre_2 r_pre_3 r_pre_4, cluster(b_app) reps(9999) seed(12345)
}
else {
    disp in red "cgmwildboot: fluc — peak months"
    cgmwildboot r_dec_fluc `r_all_x' if risk_fluc, cluster(b_app) bootcluster(b_app) reps(9999) seed(12345)
}


log close
