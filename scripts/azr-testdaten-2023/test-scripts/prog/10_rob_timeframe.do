*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. \\*


********************************************************************************
* Event Study Analysis - 
* Main Specification carried out for different samples
* 
*--------------------------------------------------------------------------------	

cap log close
log using "${log}/10_rob_timeframe.log", replace

********************************************************************************
* Description
********************************************************************************

* the outcome is
* - decision of acceptance in asylum
* - decision of full refugee protection

* the treatment:
* - Arson attack occurs near local BAMF Office where person applied

* Data is in panel format person x calendar period

* Repeats main analysis but now changes the maximum year that we look at, meaning
* we change the observation period to go from 2015 to either 2016,2017 or 2018
********************************************************************************
eststo clear
		
use "${data}/05_application_panel_arson_25km.dta", clear

if $test == 1 sample 1

drop if time_since_app >  $max_dur

gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)


* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)




global fe b_app k_app time_since_app#time#nation 

	
foreach max_year in 2016{
	preserve
	
	keep if (inrange(event_time,-5,12) == 1 | nevertreat == 1)
	keep if inrange(year,2016,`max_year')

	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Any protection"
	capture noisily{
	qui eststo acce_m`min_year': reghdfe dec_acce  pre_* post_* ${controls} if risk_acce , absorb(${fe}) cluster(b_app)
	
	* Save Stats
	qui save_summary_stats, outcome(dec_acce) 
	}
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Full protection"
	capture noisily{
	qui eststo fluc_m`min_year': reghdfe dec_fluc  pre_* post_* ${controls}  if risk_fluc , absorb(${fe}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_fluc) 
	} 
	restore
	
}
	

foreach max_year in 2018 2017 2016{
	preserve
	
	keep if inrange(year,2015,`max_year')
	keep if (inrange(event_time,-9,12) == 1 | nevertreat == 1)

	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Any protection"
	capture noisily{
	qui eststo acce_`max_year': reghdfe dec_acce  pre_* post_* ${controls} if risk_acce , absorb(${fe}) cluster(b_app)
	
	* Save Stats
	qui save_summary_stats, outcome(dec_acce) 
	}
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Full protection"
	capture noisily{
	qui eststo fluc_`max_year': reghdfe dec_fluc  pre_* post_* ${controls}  if risk_fluc , absorb(${fe}) cluster(b_app)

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