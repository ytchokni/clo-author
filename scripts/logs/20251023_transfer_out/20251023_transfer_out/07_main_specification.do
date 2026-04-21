// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen \

********************************************************************************
* Event Study Analysis - 
*--------------------------------------------------------------------------------	

cap log close
log using "${log}/07_main_specification.log", replace



* CONFIGURATION SETTINGS
********************************************************************************
global evt_min = -9              	// Minimum event time
global evt_max = 12              		// Maximum event time  
global evt_ref -1               	 				                 // Reference period (omitted)

global max_dur = 12            												
global main_panel_dataset 	"${data}/05_application_panel_csdid.dta"

global controls  i.p_geschl i.p_famst birthy under18               		

********************************************************************************
* ANALYSIS BEGINS
********************************************************************************
use "${main_panel_dataset}", clear

if $test == 1 sample 1

drop if time_since_app >  $max_dur

gen at_risk = time <= dec_time

* Keep observations within event window
gen in_window = event_time < ${evt_max}

keep if at_risk == 1  & (in_window == 1 | nevertreat == 1)

keep if inrange(year,2015,2018)

* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

* Specifications

* Repeat for dec_acce and dec_fluc

* 1. Main drop nevertreated, regular_w, arson_25km, FE  ym_app p_staat1 time_since_app

* 2. Add residential FE

* 3. Keep same_county and Add residential x Origin Country FE

* 4. Drop same_county


gen sample1 = regular_w == 1
gen sample2 = regular_w == 1
gen sample3 = regular_w == 1
gen sample4 = regular_w == 1 & same_county == 0

global fe1 b_app k_app_ags nation
global fe2 b_app k_app_ags fe_ti_cy
global fe3 b_app k_app_ags fe_ti_cy fe_ti_re
global fe4 b_app k_app_ags fe_ti_cy


global yn_re_ym  		No  No  Yes  Yes No
global yn_cy_re_ym  	No  No  No   Yes  No 

global yn_nt    	  No No No No
global yn_same_cty    No No No Yes

eststo clear

forvalues spec = 1/4 {
		
 	preserve
	
	keep if nevertreat == 0
 	keep if sample`spec' == 1
	
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on any protection"

	eststo acce_`spec': reghdfe dec_acce pre_* post_* ${controls} , absorb(${fe`spec'} hz_ti_cy) cluster(b_app)

	* Save Stats
	save_summary_stats, outcome($outc) 
	 
	plot_event_study, ///
	title("Any Protection Spec `spec' excl NT") ///
    ytitle("Coefficient") ///
    name(acce_`spec'_nt0) 
	*---------------------------------------------------------------------------
	
	disp in red "Running specification `spec' on full protection"

	eststo fluc_`spec': reghdfe dec_fluc pre_* post_* ${controls}, absorb(${fe`spec'} hz_ti_cy) cluster(b_app)
	
	* Save Stats
	save_summary_stats, outcome($outc)

	foreach yn in yn_nt yn_same_cty yn_re_ym yn_cy_re_ym  {
		local yes_no : word `spec' of ${`yn'}
		qui estadd local `yn' `yes_no' : acce_`spec' fluc_`spec'
	}
	
	plot_event_study, ///
	title("Any Protection Spec `spec' excl NT") ///
    ytitle("Coefficient") ///
    name(fluc_`spec'_nt0) 	
	restore
}



	graph combine acce_*_nt0 , /// 
    rows(2) cols(2) ///
    graphregion(color(white)) ///
    name(combined1, replace) 
	
	graph combine fluc_*_nt0  , /// 
    rows(2) cols(2) ///
    graphregion(color(white)) ///
    name(combined2, replace) 
	


********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab  fluc* acce*, ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons" ///
			"yn_nt Never-treated" "yn_re_ym Res x Mt" "yn_cy_re_ym Res x Nat x Mt"  "yn_same_cty Excl. same cty ") ///
	replace

********************************************************************************
* Repeat with incl never treated
********************************************************************************	
global yn_nt    	  Yes Yes Yes Yes

eststo clear

forvalues spec = 1/4 {
		
 	preserve
	
 	keep if sample`spec' == 1
	
	*---------------------------------------------------------------------------
	disp in red "Running specification `spec' on any protection"

	eststo acce_`spec': reghdfe dec_acce pre_* post_* ${controls} , absorb(${fe`spec'} hz_ti_cy) cluster(b_app)

	* Save Stats
	save_summary_stats, outcome($outc) 
	 
	* Store results
	plot_event_study, ///
	title("Any Protection Spec `spec' incl NT") ///
    ytitle("Coefficient") ///
    name(acce_`spec'_nt1) 	
	*---------------------------------------------------------------------------
	
	disp in red "Running specification `spec' on full protection"

	eststo fluc_`spec': reghdfe dec_fluc pre_* post_* ${controls}, absorb(${fe`spec'} hz_ti_cy) cluster(b_app)
	
	* Save Stats
	save_summary_stats, outcome($outc)

	foreach yn in yn_nt yn_same_cty yn_re_ym yn_cy_re_ym  {
		local yes_no : word `spec' of ${`yn'}
		qui estadd local `yn' `yes_no' : acce_`spec' fluc_`spec'
	}
	
	* Store results
	plot_event_study, ///
	title("Full Protection Spec `spec' incl NT") ///
    ytitle("Coefficient") ///
    name(fluc_`spec'_nt1) 	
	
	restore
}

********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab  fluc* acce*, ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons" ///
			"yn_nt Never-treated" "yn_re_ym Res x Mt" "yn_cy_re_ym Res x Nat x Mt"  "yn_same_cty Excl. same cty ") ///
	replace

	log close