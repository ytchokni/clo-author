*// FDZ Visit — NEW PROGRAM
* AfD Vote Trend Controls
* Tests robustness to controlling for time-varying local far-right sentiment
*--------------------------------------------------------------------------------

cap log close
log using "${log}/16_afd_controls.log", replace

********************************************************************************
* Description
********************************************************************************
* Strengthens exogeneity argument: if results survive controlling for
* time-varying local far-right sentiment (interpolated AfD vote share),
* the concern that arson proxies for sentiment is mitigated.
********************************************************************************

use "${data}/05_application_panel_arson_25km.dta", clear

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

* Merge election data
gen ags = b_app_ags
merge m:1 ags using ${data}/fed_elections.dta, nogen

* [CHANGED] FIX YELLOW-4: Use far_213/far_217 (raw vote shares from fed_elections.dta)
* rnk_far_213/217 don't exist in the data — create ranks if needed
egen rnk_far_213 = rank(far_213)
egen rnk_far_217 = rank(far_217)

* Interpolate AfD vote share rank between 2013 and 2017 federal elections
gen afd_trend = rnk_far_213 + (year - 2013) * (rnk_far_217 - rnk_far_213) / 4

* Controls with AfD trend added
global controls_afd i.p_geschl i.p_famst birthy under18 c.afd_trend

global fe b_app k_app time_since_app#time#nation

eststo clear

********************************************************************************
* Main spec with AfD controls
********************************************************************************

* Any protection
disp in red "AfD controls: Any protection"
eststo acce_afd: reghdfe dec_acce pre_* post_* ${controls_afd} if risk_acce, ///
    absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)

* Full protection
disp in red "AfD controls: Full protection"
eststo fluc_afd: reghdfe dec_fluc pre_* post_* ${controls_afd} if risk_fluc, ///
    absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_fluc)

********************************************************************************
* With residence-month FE
********************************************************************************
global fe2 b_app k_app#time time_since_app#time#nation

disp in red "AfD controls + residence-month FE: Any protection"
eststo acce_afd2: reghdfe dec_acce pre_* post_* ${controls_afd} if risk_acce, ///
    absorb($fe2) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)

disp in red "AfD controls + residence-month FE: Full protection"
eststo fluc_afd2: reghdfe dec_fluc pre_* post_* ${controls_afd} if risk_fluc, ///
    absorb($fe2) cluster(b_app)
qui save_summary_stats, outcome(dec_fluc)

********************************************************************************
* Output
********************************************************************************

esttab acce_afd fluc_afd acce_afd2 fluc_afd2, ///
    keep(pre_* post_*) ///
    b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
    title("Event Study with AfD Vote Trend Controls") ///
    mtitles("Acce" "Fluc" "Acce+ResFE" "Fluc+ResFE") ///
    scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved" "tot_treat Treated Periods" "n_unique Persons") ///
    replace


log close
