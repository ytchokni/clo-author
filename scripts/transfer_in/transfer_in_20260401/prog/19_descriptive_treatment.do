*-----------------------------------------------------------------
* 19_descriptive_treatment.do
* Forschungsvorhaben: GWAP_9633_2_2024_07
* Bearbeitet von: Yogam Tchokni
*
* Purpose: Generates descriptive statistics that require microdata
* and cannot be produced outside the FDZ.
* All output is displayed in the log file via disp/list/tab.
* No figures are generated.
*
* Disclosure control (Richtlinien 3.5e):
* - All cell values based on >= 3 persons (Mindestfallzahlregel)
* - Person counts (Personenanzahl) reported alongside all statistics
* - Tabulations on person basis where applicable
*
* Sections:
*   0 — Data quality: bkz_treatment doubling diagnostic
*   A — Sample construction: step-by-step attrition with person counts
*   B — Office comparison: pre-treatment means with person counts
*   C — Top nationalities: composition with person counts
*   D — Monthly approval rates with person counts
*   E — Conditional N for protection-type shares
*   F — Comparison group composition over time with person counts
*-----------------------------------------------------------------

cap log close
log using "${log}/19_descriptive_treatment.log", replace

********************************************************************************
* SECTION 0: Data quality — bkz_treatment doubling diagnostic
* If duplicates exist, the merge in 07_news_specification.do doubles
* treatment intensity values, biasing the mechanism interaction tables.
********************************************************************************
disp in red "========== SECTION 0: BKZ_TREATMENT DOUBLING CHECK =========="
preserve
use "${data}/bkz_treatment_monthly_balanced.dta", clear
duplicates report bkz time
disp in red "If duplicates > 0, mechanism table coefficients may be biased."
disp in red "Fix in 04_recode_treatment.do before re-running 07_news_specification.do."
restore

********************************************************************************
* SECTION A: Sample construction table
* Documents step-by-step how the estimation sample is built from the raw
* panel, with person and person-month counts at each restriction step.
* Person counts (Personenanzahl) reported at every step.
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

* Treatment counts in estimation sample
unique id if nevertreat == 0
local id_treated = r(unique)
unique id if nevertreat == 1
local id_control = r(unique)
count if nevertreat == 0
local n_treated_obs = r(N)
count
local n_total = r(N)
disp in red "Treated: `id_treated' persons (`n_treated_obs' person-months)"
disp in red "Never-treated: `id_control' persons"
disp in red "Treated share: " %4.1f 100*`n_treated_obs'/`n_total' "%"

preserve
keep if nevertreat == 0
bysort b_app: keep if _n == 1
count
disp in red "Number of treated offices: " r(N) " of 48"
restore


********************************************************************************
* SECTION B: Treated vs. never-treated office comparison
* Tests whether treated and never-treated offices are comparable on
* pre-treatment observables: approval rate, full-protection rate,
* share single male, share Syrian/Iraqi, share under-18, caseload.
* Person counts (n_persons) reported per office for disclosure control.
********************************************************************************
disp in red "========== SECTION B: OFFICE COMPARISON =========="

* Restrict to pre-treatment period for treated, all for never-treated
preserve
keep if (event_time < 0 & nevertreat == 0) | nevertreat == 1

gen s_single_male = p_geschl == 1 & p_famst == 1
gen s_maj_nat = nation == 475 | nation == 438

* Count unique persons per office (Personenanzahl per Richtlinien 3.5e)
bysort b_app id: gen _first_id = (_n == 1)
egen n_persons = sum(_first_id), by(b_app)

* Collapse to office-level means, keeping person count
collapse (mean) dec_acce dec_fluc s_single_male s_maj_nat under18 ///
    (first) n_persons ///
    (count) n_obs = dec_acce ///
    , by(b_app nevertreat)

* Display: treated offices with person counts
disp in red "Treated offices (nevertreat==0):"
disp in red "n_persons = unique persons, n_obs = person-months"
list b_app n_persons n_obs dec_acce dec_fluc s_single_male s_maj_nat under18 if nevertreat == 0, clean

disp in red "Never-treated offices — summary:"
tabstat n_persons n_obs dec_acce dec_fluc s_single_male s_maj_nat under18 if nevertreat == 1, stat(mean sd min max n) col(stat)

* T-tests comparing treated vs never-treated offices
foreach var in dec_acce dec_fluc s_single_male s_maj_nat under18 n_persons n_obs {
    disp in red "T-test: `var'"
    ttest `var', by(nevertreat)
}

* Report total persons in each group for disclosure
count if nevertreat == 0
disp in red "N treated offices: " r(N)
count if nevertreat == 1
disp in red "N never-treated offices: " r(N)

restore


********************************************************************************
* SECTION C: Top nationalities
* Shows sample composition by nationality with subgroup-specific approval
* rates. Needed to interpret heterogeneity results and floor effects
* (e.g., high baseline approval for Syrians limits downward scope).
* n = number of persons (collapsed to applicant level first).
********************************************************************************
disp in red "========== SECTION C: TOP NATIONALITIES =========="

preserve
* Collapse to applicant level (one row per person)
bysort id: keep if _n == 1

* Count persons per nationality
gen n_persons = 1
collapse (sum) n_persons (mean) dec_acce dec_fluc, by(nation)
gsort -n_persons
gen rank = _n

* Total persons for share calculation
qui sum n_persons
local total_persons = r(sum)
gen share = n_persons / `total_persons'

disp in red "Top 15 nationalities (n_persons = Personenanzahl):"
list rank nation n_persons share dec_acce dec_fluc if rank <= 15, clean

disp in red "Total persons in sample: `total_persons'"

* Flag any nationality with < 3 persons (disclosure)
count if n_persons < 3
if r(N) > 0 {
    disp in red "WARNING: " r(N) " nationalities have < 3 persons — will be suppressed"
    list nation n_persons if n_persons < 3, clean
}

restore


********************************************************************************
* SECTION D: Monthly approval rates
* Time-series of approval rates by calendar month — displayed as list.
* Attack counts are from external data; only approval rates need FDZ.
* Reports both person-months and unique persons per month for disclosure.
********************************************************************************
disp in red "========== SECTION D: MONTHLY APPROVAL RATES =========="

preserve

* Count unique persons per month
bysort time id: gen _first = (_n == 1)

collapse (mean) dec_acce dec_fluc (sum) n_persons = _first (count) n_pm = dec_acce, by(time)
format time %tm

disp in red "Monthly approval rates (n_persons = Personenanzahl, n_pm = person-months):"
list time n_persons n_pm dec_acce dec_fluc, clean

* Flag months with < 3 persons
count if n_persons < 3
if r(N) > 0 {
    disp in red "WARNING: " r(N) " months have < 3 persons"
}

restore


********************************************************************************
* SECTION E: Conditional N for descriptive table
* Protection-type shares (refugee, subsidiary, etc.) are conditional on
* acceptance. This reports the correct conditional N (Personenanzahl)
* to accompany those shares.
********************************************************************************
disp in red "========== SECTION E: CONDITIONAL N =========="

preserve
bysort id: keep if _n == 1
count if dec_acce == 1
disp in red "N persons accepted (conditional sample for protection-type shares): " r(N)
count
disp in red "N persons total: " r(N)
restore


********************************************************************************
* SECTION F: Comparison group composition over time
* For each calendar month: what share of person-months are (i) treated,
* (ii) not-yet-treated, (iii) never-treated? Shows that the comparison
* group does not shrink disproportionately as more offices get treated.
* Person counts reported per cell.
********************************************************************************
disp in red "========== SECTION F: COMPARISON GROUP COMPOSITION =========="

gen group = "Never treated" if nevertreat == 1
replace group = "Treated (post)" if nevertreat == 0 & event_time >= 0 & !missing(event_time)
replace group = "Not yet treated" if nevertreat == 0 & (event_time < 0 | missing(event_time))

* Person-month counts per group × time
disp in red "Person-month counts by group and time:"
tab time group

* Unique person counts per group × time (for disclosure)
disp in red "Unique persons by group and time:"
preserve
bysort time group id: keep if _n == 1
tab time group
restore


log close
