*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. //*


********************************************************************************
* Event Study Analysis - 
* Main Specification but using PPML Estimator carried out for different samples
*--------------------------------------------------------------------------------	

cap log close
log using "${log}/06_ppml_specification.log", replace

global threshold arson_25km

* CONFIGURATION SETTINGS
********************************************************************************
global evt_min = -5              	// Minimum event time
global evt_max = 12              		// Maximum event time  
global evt_ref -1               	 				                 // Reference period (omitted)

global max_dur = 12            												
global main_panel_dataset 	"${data}/05_application_panel_arson_25km.dta"

global controls  i.p_geschl i.p_famst birthy under18               		

********************************************************************************
* ANALYSIS BEGINS
********************************************************************************
use "${main_panel_dataset}", clear

if $test == 1 sample 1

drop if time_since_app >  $max_dur

gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

* Keep observations within event window
gen in_window = event_time < ${evt_max}

keep if (in_window == 1 | nevertreat == 1)

keep if inrange(year,$min_year,$max_year)


* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

* Specifications
// 1. Full Sample
// 2. Full Sample + Residence FE


global fe1 b_app k_app 		time_since_app#time#nation //hz_ti_cy
global fe2 b_app k_app#time time_since_app#time#nation //hz_ti_cy


********************************************************************************
* Repeat and include never treated units
********************************************************************************	
global yn_nt   Yes Yes Yes Yes

eststo clear


forvalues spec = 1/2 {

 	preserve
		
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Any protection"
	capture noisily{
	qui eststo acce_`spec': ppmlhdfe dec_acce  pre_* post_* ${controls} if risk_acce == 1 , absorb(${fe`spec'}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_acce) 
	 
	}
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on Full protection"
	capture noisily{
	qui eststo fluc_`spec': ppmlhdfe dec_fluc  pre_* post_* ${controls}  if risk_fluc == 1 , absorb(${fe`spec'}) cluster(b_app)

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