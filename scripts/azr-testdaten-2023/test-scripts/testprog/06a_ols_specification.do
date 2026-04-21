*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. //*


********************************************************************************
* Event Study Analysis -
* Main Specification carried out for different samples
*
*--------------------------------------------------------------------------------

cap log close
log using "${log}/06a_ols_specification.log", replace






********************************************************************************
* Description
********************************************************************************
* This is the main specification, event study

* the outcome is
* - decision of acceptance in asylum
* - decision of full refugee protection

* the treatment:
* - Arson attack occurs near local BAMF Office where person applied

* Data is in panel format person x calendar period

* Analysis is performed for several subsamples
// 1. Full Sample
// 2. Full Sample + Residence FE
// 3. Drop irregular application histories
// 4. Drop applicants living in same county as bamf offic
// 6. Drop applicants from MENA Regions
// 7. Drop applicants with high acceptance probability

********************************************************************************

use "${main_panel_dataset}", clear

if $test == 1 sample 1

drop if time_since_app >  $max_dur

* Define risk set only take observations that are still at risk of being decided
gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)


keep if inrange(year,$min_year,$max_year)


* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)



gen pre_bin =  event_time < $evt_min & !missing(event_time)
gen post_bin =  event_time > $evt_max & !missing(event_time)

* Keep observations within event window
gen in_window = inrange(event_time,$evt_min,$evt_max)

keep if (in_window == 1 | nevertreat == 1)


* Specifications
* These specify the the sample and the fe structure
gen sample1 = 1
gen sample2 = 1
gen sample3 = same_county == 0

global fe1 b_app k_app#time time_since_app#time#nation //hz_ti_cy
global fe2 b_app k_app 		time_since_app#time#nation //hz_ti_cy
global fe3 b_app k_app 		time_since_app#time#nation //hz_ti_cy

eststo clear

forvalues spec = 1/3 {

 	preserve

	keep if nevertreat == 0
 	keep if sample`spec' == 1

	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Any protection"
	qui eststo acce_`spec': reghdfe dec_acce  pre_* post_* ${controls} if risk_acce== 1, absorb(${fe`spec'}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_acce)

	* Formal joint F-test of pre-treatment coefficients
	disp in red "Pre-trend F-test for dec_acce_`spec'"
	testparm pre_*
	lincom (pre_1 + pre_2 + pre_3 + pre_4) / 4


	plot_event_study, ///
	title("Full Protection Spec `spec' excl NT") ///
    ytitle("Coefficient") ///
    name(acce_`spec'_nt0)


	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Full protection"
	qui eststo fluc_`spec': reghdfe dec_fluc  pre_* post_* ${controls}  if risk_fluc == 1, absorb(${fe`spec'}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_fluc)

	* Formal joint F-test of pre-treatment coefficients
	disp in red "Pre-trend F-test for dec_fluc_`spec'"
	testparm pre_*
	lincom (pre_1 + pre_2 + pre_3 + pre_4) / 4

	plot_event_study, ///
	title("Full Protection Spec `spec' excl NT") ///
    ytitle("Coefficient") ///
    name(fluc_`spec'_nt0)


	restore

}


********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab acce* fluc*,  ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

********************************************************************************
* Repeat and include never treated units
********************************************************************************
global yn_nt   Yes Yes Yes Yes

eststo clear


forvalues spec = 1/3 {

 	preserve

 	keep if sample`spec' == 1

	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Any protection"
	capture noisily{
	qui eststo acce_`spec': reghdfe dec_acce  pre_* post_* ${controls} if risk_acce== 1 , absorb(${fe`spec'}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_acce)

	* Formal joint F-test of pre-treatment coefficients
	disp in red "Pre-trend F-test for dec_acce_`spec'"
	testparm pre_*
	lincom (pre_1 + pre_2 + pre_3 + pre_4) / 4

	}
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Full protection"
	capture noisily{
	qui eststo fluc_`spec': reghdfe dec_fluc  pre_* post_* ${controls}  if risk_fluc == 1 , absorb(${fe`spec'}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_fluc)

	* Formal joint F-test of pre-treatment coefficients
	disp in red "Pre-trend F-test for dec_fluc_`spec'"
	testparm pre_*
	lincom (pre_1 + pre_2 + pre_3 + pre_4) / 4

	}

	restore

}


********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab acce* fluc*,  ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

	log close
