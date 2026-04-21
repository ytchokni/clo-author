*-----------------------------------------------------------------
* 14_balancing.do — Pre-treatment balance tests
* Forschungsvorhaben: GWAP_9633_2_2024_07
* Bearbeitet von: Yogam Tchokni
*
* Tests whether applicant characteristics and predicted approval
* rates are balanced between treated and control offices before
* the arson event. Regresses each pre-treatment covariate on the
* post-treatment indicator and reports event-study coefficients.
*
* Changes from previous version (2026-03-10):
* - Fixed undefined sample`spec' reference: changed to sample1
* - Added mean_depvar and N_obs estadd scalars after each regression
* - Added mean_depvar and N_obs to esttab output
*-----------------------------------------------------------------

cap log close
log using "${log}/14_balancing.log", replace

global threshold arson_25km

********************************************************************************
* Description
********************************************************************************
* 1. Showing pre-post coefficients that several characeteristics don't changes
* 2. Showing that predicted approval does not change in pre and post periods
********************************************************************************

use "${main_panel_dataset}", clear

if $test == 1 sample 1

* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

gen pre_bin =  event_time < $evt_min & !missing(event_time)
gen post_bin =  event_time > $evt_max & !missing(event_time)

* Keep observations within event window
gen in_window = inrange(event_time,$evt_min,$evt_max)

keep if (in_window == 1 | nevertreat == 1)
keep if inrange(year,$min_year,$max_year)
keep if time_since_app == 0



* Specifications
* These specify the the sample and the fe structure
gen sample1 = 1

global fe b_app k_app time

eststo clear

gen syria = p_staat1 == 475
gen single_male = p_geschl == 1 & p_famst == 1
gen afric = inrange(nation,200,299)
gen meast = inrange(nation,400,499)
gen europ = inrange(nation,100,199)


foreach b_ctrl in single_male afric meast europ syria {

 	preserve

 	keep if sample1 == 1

	*---------------------------------------------------------------------------
	disp in red "Running specification `b_ctrl'"
	capture noisily{
	eststo c_`b_ctrl': reghdfe `b_ctrl' pre_* post_* , absorb(${fe}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_acce)
	sum `b_ctrl' if e(sample)
	estadd scalar mean_depvar = r(mean)
	estadd scalar N_obs = e(N)

	}

	restore

}

gen dur_12 = duration > 11

egen cell = group(nation time p_geschl p_famst under18)

* Create predicted-value variables BEFORE the loops that use them
egen acce_pr = mean(cond( event_time < 0,dec_acce,.)) ,by(cell)
egen fluc_pr = mean(cond( event_time < 0,dec_fluc,.)) ,by(cell)
egen dura_pr = mean(cond( event_time < 0,dur_12,.)) ,by(cell)

egen acce_nt = mean(cond( nevertreat == 1,dec_acce,.)) ,by(cell)
egen fluc_nt = mean(cond( nevertreat == 1,dec_fluc,.)) ,by(cell)
egen dura_nt = mean(cond( nevertreat == 1,dur_12,.)) ,by(cell)

foreach b_ctrl in acce_nt acce_pr fluc_nt fluc_pr dura_nt dura_pr {

 	preserve

 	keep if sample1 == 1

	*---------------------------------------------------------------------------
	disp in red "Running specification `b_ctrl' "
	capture noisily{
	eststo c_`b_ctrl': reghdfe `b_ctrl' pre_* post_* , absorb(${fe}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(`b_ctrl')
	sum `b_ctrl' if e(sample)
	estadd scalar mean_depvar = r(mean)
	estadd scalar N_obs = e(N)

	}

	restore

}

********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab c_* ,  ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons" "mean_depvar Mean Dep. Var." "N_obs N") ///
	replace

********************************************************************************

eststo clear

foreach b_ctrl in acce_nt acce_pr fluc_nt fluc_pr dura_nt dura_pr {

 	preserve

 	keep if sample1 == 1

	*---------------------------------------------------------------------------
	disp in red "Running specification `b_ctrl'"
	capture noisily{
	eststo c_`b_ctrl': reghdfe `b_ctrl' pre_* post_* , absorb(${fe}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(`b_ctrl')
	sum `b_ctrl' if e(sample)
	estadd scalar mean_depvar = r(mean)
	estadd scalar N_obs = e(N)

	}

	restore

}

********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab c_* ,  ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons" "mean_depvar Mean Dep. Var." "N_obs N") ///
	replace

	log close
