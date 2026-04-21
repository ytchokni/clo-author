*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. \\*



********************************************************************************
* Event Study Analysis - 
* Main Specification carried out for different samples
* 
*--------------------------------------------------------------------------------	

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
keep id b_app k_app time nation time_since_app t_treat p_geschl p_famst birthy under18 nevertreat dec_time dec_fluc dec_acc same_county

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

save "stacked_panel_arson_25km.dta", replace

use  "stacked_panel_arson_25km.dta", clear

create_event_dummies, event_time(event_time_stacked) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)


* Define risk set only take observations that are still at risk of being decided
gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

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
qui eststo did_acce_nt: areg dec_acce  yr_post ${controls} if risk_acce== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_acce) 

* Outcome Full Acceptance
qui eststo did_fluc_nt: areg dec_fluc  yr_post ${controls} if risk_fluc== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_fluc) 

* Outcome Any Acceptance
qui eststo did_acce_ny: reghdfe dec_acce  yr_post ${controls} if risk_acce== 1 & ctrl_ny == 1  & sum_notyet > 0, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_acce) 

qui eststo did_fluc_ny: reghdfe dec_fluc  yr_post ${controls} if risk_fluc== 1 & ctrl_ny == 1  & sum_notyet > 0, absorb($fe) cluster(b_app)

* Save Stats
qui save_summary_stats, outcome(dec_fluc) 


*--- Event Study

* Outcome Any Acceptance
qui eststo evt_acce_nt:areg dec_acce  pre* post* ${controls} if risk_acce== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_acce) 

* Outcome Full Acceptance

qui eststo evt_fluc_nt:areg dec_fluc  pre* post* ${controls} if risk_fluc== 1 & ctrl_nt == 1, absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_fluc) 

* Outcome Any Acceptance
qui eststo evt_acce_ny:reghdfe dec_acce  pre* post* ${controls} if risk_acce== 1 & ctrl_ny == 1  & sum_notyet > 0, absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_acce) 

* Outcome Full Acceptance
qui eststo evt_acce_ny:reghdfe dec_fluc  pre* post* ${controls} if risk_fluc== 1 & ctrl_ny == 1 & sum_notyet > 0 , absorb($fe) cluster(b_app)
* Save Stats
qui save_summary_stats, outcome(dec_fluc) 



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
	
	qui eststo did_`g'_acce__nt: areg dec_acce  yr_post ${controls} if risk_acce== 1 & ctrl_nt == 1 & cohort == `g', absorb(c_b_nat c_k_app c_hz) cluster(b_app)
	qui save_summary_stats, outcome(dec_acce) 
	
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




log close