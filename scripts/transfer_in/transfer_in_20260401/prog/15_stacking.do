*-----------------------------------------------------------------
* 15_stacking.do — Stacking estimator (Baker et al. 2022)
* Forschungsvorhaben: GWAP_9633_2_2024_07
* Bearbeitet von: Yogam Tchokni
*
* Implements the Baker et al. (2022) stacking estimator as a
* robustness check against heterogeneous treatment-timing bias.
* Each treated cohort is matched with clean controls; stacked
* datasets are pooled and estimated with reghdfe. Optionally
* runs the Sun/Abraham (2021) interaction-weighted estimator
* (requires eventstudyinteract).
*
* Changes from previous version (2026-03-10):
* - Replaced all areg with reghdfe (areg cannot absorb multiple
*   fixed-effect dimensions simultaneously)
* - Changed save path from relative path to ${data}/
* - Added event_var(event_time_stacked) to all save_summary_stats
*   calls
* - Added optional Sun/Abraham (2021) IW estimator section
*-----------------------------------------------------------------

cap log close
log using "${log}/15_stacking.log", replace

global threshold arson_25km

********************************************************************************
* Description
********************************************************************************
* This repeats the specification from 06_ols_specification but this time applies
* the Baker et al. (2022) stacking estimator to correct for false comparisons
********************************************************************************

use "${main_panel_dataset}", clear
keep if inrange(year,2016,2018)

if $test == 1 sample 1

replace t_treat = . if nevertreat == 1
keep if (t_treat >=  672)  | (nevertreat == 1) // Treatments before 2015

levelsof t_treat, local(cohorts)
keep id b_app k_app time nation time_since_app t_treat p_geschl p_famst birthy under18 nevertreat dec_time dec_fluc dec_acce same_county

qui tempfile base_data
qui save `base_data'

clear
foreach g in `cohorts'{


	disp in red `g'

	preserve
	use  `base_data', clear


	gen cohort = `g'

	gen notyet =  t_treat > time - $evt_min  & nevertreat == 0   // evt min is a negative number

	keep if t_treat == `g' | nevertreat == 1  | notyet == 1

	gen treated = t_treat == `g'

	gen event_time_stacked =  time - `g'

	keep if inrange(event_time_stacked,$evt_min, $evt_max)

	qui tempfile evt_stack
	qui save `evt_stack'

	restore

	qui append using `evt_stack'

}

format t_treat cohort %tm


replace event_time_stacked = . if treated == 0

save "${data}/stacked_panel_arson_25km.dta", replace

use "${data}/stacked_panel_arson_25km.dta", clear

create_event_dummies, event_time(event_time_stacked) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)


* Define risk set only take observations that are still at risk of being decided
gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

* NOTE (YELLOW-6): The following line drops risk_fluc observations — stacking DiD
* is run only on the risk_acce sample. If you want risk_fluc results here, you
* would need to replicate the section below using risk_fluc == 1 as the condition.
keep if risk_acce == 1

* Specifications
* These specify the the sample and the fe structure
global fe c_b_nat c_k_app c_hz

egen c_b_nat = group(b_app nation cohort)
egen c_k_app = group(k_app cohort)
egen c_hz = group(time_since_app time nation cohort)

gen yr_post = inrange(event_time,0,11)

egen sum_notyet = sum(notyet), by(cohort)

gen ctrl_ny = treated == 1| notyet == 1
gen ctrl_nt = treated == 1| nevertreat == 1


eststo clear
*--- Diff-in-Diff

* Outcome Any Acceptance
qui eststo did_acce_nt: reghdfe dec_acce  yr_post ${controls} if risk_acce== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_acce) event_var(event_time_stacked)

* Outcome Full Acceptance
qui eststo did_fluc_nt: reghdfe dec_fluc  yr_post ${controls} if risk_fluc== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_fluc) event_var(event_time_stacked)

* Outcome Any Acceptance
qui eststo did_acce_ny: reghdfe dec_acce  yr_post ${controls} if risk_acce== 1 & ctrl_ny == 1  & sum_notyet > 0, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_acce) event_var(event_time_stacked)

qui eststo did_fluc_ny: reghdfe dec_fluc  yr_post ${controls} if risk_fluc== 1 & ctrl_ny == 1  & sum_notyet > 0, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_fluc) event_var(event_time_stacked)


*--- Event Study

* Outcome Any Acceptance
qui eststo evt_acce_nt: reghdfe dec_acce  pre* post* ${controls} if risk_acce== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_acce) event_var(event_time_stacked)

* Outcome Full Acceptance

qui eststo evt_fluc_nt: reghdfe dec_fluc  pre* post* ${controls} if risk_fluc== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_fluc) event_var(event_time_stacked)

* Outcome Any Acceptance
qui eststo evt_acce_ny:reghdfe dec_acce  pre* post* ${controls} if risk_acce== 1 & ctrl_ny == 1  & sum_notyet > 0, absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_acce) event_var(event_time_stacked)

* Outcome Full Acceptance
qui eststo evt_acce_ny:reghdfe dec_fluc  pre* post* ${controls} if risk_fluc== 1 & ctrl_ny == 1 & sum_notyet > 0 , absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_fluc) event_var(event_time_stacked)



********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab did_*,  ///
	keep(yr_post) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Diff-in-Diff - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

* Also output as text table
esttab evt_*,  ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace



********************************************************************************
* Diff-in-Diff Baker et al (2022) by Cohort
********************************************************************************

eststo clear

levelsof cohort, local(groups)

* Repeating DiD For each treatment cohort
foreach g in `groups'{

	qui eststo did_`g'_acce__nt: reghdfe dec_acce  yr_post ${controls} if risk_acce== 1 & ctrl_nt == 1 & cohort == `g', absorb(c_b_nat c_k_app c_hz) cluster(b_app)
	qui save_summary_stats, outcome(dec_acce) event_var(event_time_stacked)

}

*--- Diff-in-Diff


* Also output as text table
esttab did_*,  ///
keep(yr_post) ///
b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
title("Diff-in-Diff by Cohort") ///
mtitles ///
scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
replace




********************************************************************************
* Sun/Abraham (2021) Interaction-Weighted Estimator (Optional)
********************************************************************************
* This section runs the Sun & Abraham (2021) estimator as an alternative to
* the stacking approach. It requires the -eventstudyinteract- package.
* If the package is not installed, this section is skipped silently.

* Sun/Abraham requires the ORIGINAL (non-stacked) data, not the stacked panel.
* Reload the main panel dataset for this section.

capture which eventstudyinteract
if _rc == 0 {

	disp in red "Running Sun/Abraham (2021) estimator on original panel"

	use "${main_panel_dataset}", clear
	keep if inrange(year,2016,2018)
	drop if time_since_app > $max_dur

	gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
	gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

	create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)
	gen in_window = inrange(event_time,$evt_min,$evt_max)
	keep if (in_window == 1 | nevertreat == 1)

	* Cohort variable: treatment timing (missing for never-treated)
	gen cohort_sa = t_treat if nevertreat == 0
	* control_cohort must be binary: 1 = never-treated
	* cohort_sa is missing for control units — this is correct for eventstudyinteract

	* FE variables (must be numeric for absorb())
	egen sa_b_nat = group(b_app nation)
	egen sa_k_app = group(k_app)
	egen sa_hz    = group(time_since_app time nation)

	* Run estimator for dec_acce
	* NOTE: controls go in covariates(), NOT in the main varlist
	*       use vce(cluster), not cluster()
	capture noisily {
		eventstudyinteract dec_acce pre_* post_*, ///
			absorb(sa_b_nat sa_k_app sa_hz) ///
			vce(cluster b_app) ///
			cohort(cohort_sa) control_cohort(nevertreat) ///
			covariates(${controls})

		matrix sa_acce_b  = e(b_iw)
		matrix sa_acce_V  = e(V_iw)
		disp "Sun/Abraham acceptance estimates:"
		matrix list sa_acce_b
	}

	* Run estimator for dec_fluc
	capture noisily {
		eventstudyinteract dec_fluc pre_* post_*, ///
			absorb(sa_b_nat sa_k_app sa_hz) ///
			vce(cluster b_app) ///
			cohort(cohort_sa) control_cohort(nevertreat) ///
			covariates(${controls})

		matrix sa_fluc_b  = e(b_iw)
		matrix sa_fluc_V  = e(V_iw)
		disp "Sun/Abraham full protection estimates:"
		matrix list sa_fluc_b
	}

}
else {
	disp in red "eventstudyinteract not installed — skipping Sun/Abraham section"
}

log close
