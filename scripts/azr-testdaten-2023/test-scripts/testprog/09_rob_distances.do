*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. //*



********************************************************************************
* Event Study Analysis - 
* Robustness test changing distance thresholds
*--------------------------------------------------------------------------------	

cap log close
log using "${log}/09_rob_distances.log", replace

* CONFIGURATION SETTINGS
********************************************************************************
global evt_min = -9              	// Minimum event time
global evt_max = 12              		// Maximum event time  
global evt_ref -1               	 				                 // Reference period (omitted)
global max_dur = 12            												

global controls  i.p_geschl i.p_famst birthy under18               		


********************************************************************************
* Description
********************************************************************************

* the outcome is
* - decision of acceptance in asylum
* - decision of full refugee protection

* the treatment:
* - Arson attack occurs near local BAMF Office where person applied

* Data is in panel format person x calendar period

* Repeats main analysis but now changes the distance threshold in which an attack
* has to occur for a BAMF Office to count as treated
* Outputs the regresssions for distance thresholds within cty, 10, 25 and 50km.
********************************************************************************


eststo clear

foreach spec in 10km 25km 50km{
			
	use "${data}/05_application_panel_arson_`spec'.dta", clear

	if $test == 1 sample 1

	drop if time_since_app >  $max_dur

	gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
	gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

	keep if inrange(year,$min_year,$max_year)
	
	* Create event time dummies using program
	create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

	* Keep observations within event window
	gen in_window = inrange(event_time,$evt_min,$evt_max)

	keep if (in_window == 1 | nevertreat == 1)
		
	global fe b_app k_app time_since_app#time#nation 
	
	*---------------------------------------------------------------------------
	
	disp in red "Running specification `spec' on Any protection"
	capture noisily{

	qui eststo acce_`spec': reghdfe dec_acce  pre_* post_* ${controls} if risk_acce , absorb(${fe}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_acce) 
	 
		}
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Full protection"
	capture noisily{

	qui eststo fluc_`spec': reghdfe dec_fluc  pre_* post_* ${controls}  if risk_fluc , absorb(${fe}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_fluc) 
	}
}



********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
	esttab acce_10km acce_25km acce_50km   fluc_10km fluc_25km fluc_50km,  ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

	log close