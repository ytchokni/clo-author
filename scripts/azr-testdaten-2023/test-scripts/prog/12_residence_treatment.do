*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. \\*



********************************************************************************
* Event Study Analysis - 
*--------------------------------------------------------------------------------	

cap log close
log using "${log}/12_residence_treatment.log", replace

********************************************************************************
* Description
********************************************************************************

* the outcome is
* - decision of acceptance in asylum
* - decision of full refugee protection

* the treatment:
* - Arson attack occurs near local BAMF Office where person applied

* Data is in panel format person x calendar period

* Repeats main analysis but now changes the treatment unit to be the residence 
* county of applicant instead of the bamf office
* Testing whether the treatment effect stems from change in behaviour of applicants
********************************************************************************


use "${main_panel_dataset}", clear

if $test == 1 sample 1

drop if time_since_app >  $max_dur

gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)


keep if inrange(year,$min_year,$max_year)


* Create event time dummies using program
* Here we take k_event_time and thereby use the residence location as treatment unit
create_event_dummies, event_time(k_event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

* Keep observations within event window
gen in_window = inrange(event_time,$evt_min,$evt_max)

keep if (in_window == 1 | nevertreat == 1)


* Specifications
// 1. Full Sample
// 2. Full Sample + Residence FE
// 3. Drop irregular app histories
// 4. Drop Applicants living in same county as bamf
// 6. Drop Applicants from MENA Regions
// 7. Drop High Acceptance Probability

gen sample1 = 1
gen sample2 = 1
gen sample3 = same_county == 0


global fe1 b_app 		k_app 		time_since_app#time#nation 
global fe2 b_app#time 	k_app 		time_since_app#time#nation 
global fe3 b_app 		k_app 		time_since_app#time#nation 

eststo clear

forvalues spec = 1/3 {

 	preserve
		
 	keep if sample`spec' == 1

	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Any protection"
	capture noisily{
	qui eststo acce_`spec': reghdfe dec_acce  pre_* post_* ${controls} if risk_acce , absorb(${fe`spec'}) cluster(k_app_ags)

	* Save Stats
	qui save_summary_stats, outcome(dec_acce) 
	 
	}
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Full protection"
	capture noisily{
	qui eststo fluc_`spec': reghdfe dec_fluc  pre_* post_* ${controls}  if risk_fluc , absorb(${fe`spec'}) cluster(k_app_ags)

	* Save Stats
	qui save_summary_stats, outcome(dec_fluc) 
	 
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