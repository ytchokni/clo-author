*-----------------------------------------------------------------
* 18_placebo_residence.do — Falsification test: residence-county treatment
* Forschungsvorhaben: GWAP_9633_2_2024_07
* Bearbeitet von: Yogam Tchokni
*
* Falsification test using arson attacks near the applicant's residence
* county (not the BAMF office) as treatment. Restricted to applicants
* whose residence is far from their assigned BAMF office (same_county == 0).
* The expected result is no significant effect, confirming that it is
* proximity to the decision-maker — not to the applicant — that drives
* the main findings.
*-----------------------------------------------------------------

cap log close
log using "${log}/18_placebo_residence.log", replace

********************************************************************************
* Description
********************************************************************************
* Falsification test for geographic separation argument.
* Treatment: arson near applicant's residence county, NOT near BAMF office
* Key restriction: only applicants whose residence is FAR from their BAMF office
* Expected result: NO effect — supporting that decision-maker location matters
*
* Variable coding (from 05_recode_panel.do):
*   k_event_time = time - k_t_treat if k_t_treat > 0
*   k_t_treat = 0 for never-treated-at-residence AGS → k_event_time is MISSING
*   nevertreat = based on OFFICE-level treatment (missing(event_time))
*   So: missing(k_event_time) correctly identifies never-treated-at-residence
********************************************************************************

use "${main_panel_dataset}", clear

if $test == 1 sample 1

drop if time_since_app > $max_dur
keep if inrange(year,$min_year,$max_year)

* [CHANGED] Diagnostic: verify k_event_time coding
disp in red "=== DIAGNOSTIC: k_event_time coding ==="
disp in red "k_event_time summary (should be missing for never-treated-at-residence):"
sum k_event_time, detail
disp in red "k_event_time missing count:"
count if missing(k_event_time)
disp in red "Cross-tab: office nevertreat vs residence k_event_time missing:"
gen _k_missing = missing(k_event_time)
tab nevertreat _k_missing
drop _k_missing

* Define risk set
gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

* Create event dummies based on RESIDENCE-county attacks
* k_event_time = event time using residence location as treatment unit
create_event_dummies, event_time(k_event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

gen in_window = inrange(k_event_time,$evt_min,$evt_max)

* [CHANGED] Never-treated at residence = missing k_event_time (verified from 05_recode_panel.do)
* k_t_treat == 0 → k_event_time is missing → these are the residence-level controls
gen nevertreat_res = missing(k_event_time)
keep if (in_window == 1 | nevertreat_res == 1)

disp in red "After event window restriction:"
count
disp in red "Never treated at residence:"
count if nevertreat_res == 1
disp in red "Treated at residence (in window):"
count if in_window == 1

********************************************************************************
* CRUCIAL: Restrict to applicants whose residence is FAR from their BAMF office
* This ensures residence attacks don't also affect the processing office
********************************************************************************
keep if same_county == 0

disp in red "Placebo sample: applicants with residence far from BAMF office"
count
* [CHANGED] Use unique (confirmed available) instead of distinct
unique id

global fe b_app k_app time_since_app#time#nation

eststo clear

********************************************************************************
* Placebo Event Study
********************************************************************************

* Any protection
disp in red "Placebo: Any protection"
eststo placebo_acce: reghdfe dec_acce pre_* post_* ${controls} if risk_acce, ///
    absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce) event_var(k_event_time)

* Formal pre-trend test
testparm pre_*

* Full protection
disp in red "Placebo: Full protection"
eststo placebo_fluc: reghdfe dec_fluc pre_* post_* ${controls} if risk_fluc, ///
    absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_fluc) event_var(k_event_time)

testparm pre_*

********************************************************************************
* Output Tables
********************************************************************************

esttab placebo_acce placebo_fluc, ///
    keep(pre_* post_*) ///
    b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
    title("Placebo Test: Residence-Based Treatment") ///
    mtitles("Any Protection" "Full Protection") ///
    scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved" "tot_treat Treated Periods" "n_unique Persons") ///
    replace


log close
