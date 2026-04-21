*// FDZ Visit — NEW PROGRAM
* Descriptive Treatment Statistics
* Covers: treatment rollout, sample construction, office comparison,
*         top nationalities, time-series, conditional N
*--------------------------------------------------------------------------------

cap log close
log using "${log}/19_descriptive_treatment.log", replace

********************************************************************************
* [NEW] SECTION 0: bkz_treatment doubling diagnostic (YELLOW-5)
********************************************************************************
disp in red "========== SECTION 0: BKZ_TREATMENT DOUBLING CHECK =========="
preserve
use "${data}/bkz_treatment_monthly_balanced.dta", clear
duplicates report bkz time
disp in red "If duplicates > 0, mechanism table coefficients may be biased."
disp in red "Fix in 04_recode_treatment.do before re-running 07_news_specification.do."
restore

********************************************************************************
* SECTION A: Sample Construction / Attrition Table (Priority 13)
********************************************************************************
disp in red "========== SECTION A: SAMPLE CONSTRUCTION =========="

use "${main_panel_dataset}", clear

* Step 1: Raw panel
count
local n_raw = r(N)
unique id
local id_raw = r(unique)
disp in red "Step 1 — Raw panel: `n_raw' person-months, `id_raw' persons"

* Step 2: Drop observations beyond max duration
drop if time_since_app > $max_dur
count
local n_dur = r(N)
unique id
local id_dur = r(unique)
disp in red "Step 2 — After max duration restriction (<=`=$max_dur'): `n_dur' person-months, `id_dur' persons"

* Step 3: Restrict to sample years
keep if inrange(year,$min_year,$max_year)
count
local n_year = r(N)
unique id
local id_year = r(unique)
disp in red "Step 3 — After year restriction ($min_year-$max_year): `n_year' person-months, `id_year' persons"

* Step 4: Within event window OR never treated
gen in_window = inrange(event_time,$evt_min,$evt_max)
keep if (in_window == 1 | nevertreat == 1)
count
local n_window = r(N)
unique id
local id_window = r(unique)
disp in red "Step 4 — Within event window or never treated: `n_window' person-months, `id_window' persons"

* Step 5: Risk set (at-risk of acceptance)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)
count if risk_acce == 1
local n_risk = r(N)
unique id if risk_acce == 1
local id_risk = r(unique)
disp in red "Step 5 — At-risk person-months (estimation sample): `n_risk' person-months, `id_risk' persons"


********************************************************************************
* SECTION B: Treatment Rollout (Priority 6.5 + 12)
********************************************************************************
disp in red "========== SECTION B: TREATMENT ROLLOUT =========="

* Number of treated offices
preserve
keep if nevertreat == 0
bysort b_app: keep if _n == 1
count
local n_treated = r(N)
disp in red "Treated offices: `n_treated'"

* Earliest and latest treatment dates
sum t_treat, detail
disp in red "Earliest treatment: " %tm r(min) " Latest: " %tm r(max) " Median: " %tm r(p50)

* List each treated office with treatment date
list b_app t_treat, clean

* Histogram of first-attack months
histogram t_treat, discrete freq ///
    title("Distribution of First Attack Timing Across BAMF Offices") ///
    xtitle("Calendar Month of First Attack") ytitle("Number of Offices") ///
    graphregion(color(white)) bgcolor(white)
graph export "${out}/fig_treatment_rollout.png", replace width(800) height(500)
restore

* Total and fraction treated
count if nevertreat == 0
local n_treated_obs = r(N)
count
local n_total = r(N)
disp in red "Treated observations: `n_treated_obs' of `n_total' (" %4.1f 100*`n_treated_obs'/`n_total' "%)"


********************************************************************************
* SECTION C: Treated vs. Never-Treated Office Comparison (Priority 14)
********************************************************************************
disp in red "========== SECTION C: OFFICE COMPARISON =========="

* Restrict to pre-treatment period for treated, all for never-treated
preserve
keep if (event_time < 0 & nevertreat == 0) | nevertreat == 1

* Collapse to office-level means
gen s_single_male = p_geschl == 1 & p_famst == 1
gen s_maj_nat = nation == 475 | nation == 438

collapse (mean) dec_acce dec_fluc s_single_male s_maj_nat under18 ///
    (count) n_obs = dec_acce ///
    , by(b_app nevertreat)

* T-tests comparing treated vs never-treated offices
foreach var in dec_acce dec_fluc s_single_male s_maj_nat under18 n_obs {
    disp in red "T-test: `var'"
    ttest `var', by(nevertreat)
}

restore


********************************************************************************
* SECTION D: Top Nationalities Table (Priority 15)
********************************************************************************
disp in red "========== SECTION D: TOP NATIONALITIES =========="

preserve
* Collapse to applicant level
bysort id: keep if _n == 1

* Top 10 nationalities with counts
tab nation, sort
gen n = 1
collapse (sum) n (mean) dec_acce dec_fluc, by(nation)
gsort -n
gen rank = _n
keep if rank <= 15

disp in red "Top 15 nationalities:"
list rank nation n dec_acce dec_fluc, clean

restore


********************************************************************************
* SECTION E: Time-Series of Attacks and Approval Rates (Priority 16)
********************************************************************************
disp in red "========== SECTION E: TIME-SERIES =========="

* Panel A: Monthly attack counts
preserve
use "${data}/bkz_treatment_monthly_balanced.dta", clear
collapse (sum) arson_25km, by(time)
rename arson_25km n_attacks
tempfile attacks
save `attacks'
restore

* Panel B: Monthly average approval rate
preserve
collapse (mean) dec_acce dec_fluc, by(time)
merge 1:1 time using `attacks', nogen

format time %tm

* Two-axis figure
twoway (bar n_attacks time, yaxis(1) color(stc2%50)) ///
    (line dec_acce time, yaxis(2) lcolor(stc1) lwidth(medium)), ///
    title("Arson Attacks and Approval Rates Over Time") ///
    ytitle("Number of Attacks (25km)", axis(1)) ///
    ytitle("Monthly Approval Rate", axis(2)) ///
    xtitle("Calendar Month") ///
    legend(label(1 "Arson attacks") label(2 "Approval rate")) ///
    graphregion(color(white)) bgcolor(white)
graph export "${out}/fig_timeseries_attacks_approvals.png", replace width(800) height(500)
restore


********************************************************************************
* SECTION F: Descriptive Table Conditional N (Priority 17)
********************************************************************************
disp in red "========== SECTION F: CONDITIONAL N =========="

preserve
bysort id: keep if _n == 1
count if dec_acce == 1
disp in red "N accepted (conditional sample for protection-type shares): " r(N)
count
disp in red "N total applicants: " r(N)
restore


********************************************************************************
* SECTION G: Comparison Group Composition Over Time (Priority 12 addendum)
********************************************************************************
disp in red "========== SECTION G: COMPARISON GROUP COMPOSITION =========="

gen group = "Never treated" if nevertreat == 1
replace group = "Treated (post)" if nevertreat == 0 & event_time >= 0 & !missing(event_time)
replace group = "Not yet treated" if nevertreat == 0 & (event_time < 0 | missing(event_time))

tab time group, row nofreq


log close
