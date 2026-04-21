*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. \\*



********************************************************************************
* Event Study Analysis - 
* This file repeats the main analysis using alternative treatments,
* Treatment: Protests and News Articles about Arson Events
*--------------------------------------------------------------------------------	

cap log close
log using "${log}/07_news_specification.log", replace



global controls  i.p_geschl i.p_famst birthy under18               		

********************************************************************************
* ANALYSIS BEGINS
********************************************************************************
* This uses the main specification and interacts with newsarticles and intensity
* of arson attack

* the outcome is
* - decision of acceptance in asylum
* - decision of full refugee protection

* the treatment:
* - Arson attack occurs near local BAMF Office where person applied interacted

* Data is in panel format person x calendar period

********************************************************************************

use "${data}/bkz_treatment_monthly_balanced.dta", clear

rename time t_treat
rename bkz b_app

tempfile treat_intensity
save `treat_intensity'

use 	"${data}/05_application_panel_arson_25km.dta"

merge m:1 b_app t_treat using  `treat_intensity', keepus(heavy_arson_25km n_nonregional_newspapers_25km total_readership_25km) nogen


rename (heavy_arson_25km n_nonregional_newspapers_25km total_readership_25km) ///
	   (heavy_arson n_natio n_readers)

foreach var in heavy_arson n_natio n_readers{
	replace `var' = 0 if missing(`var')
}

replace n_readers = n_readers / 10^6

global fe b_app k_app	time_since_app#time#nation 


if $test == 1 sample 1

drop if time_since_app >  $max_dur

gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

* Keep observations within event window
gen in_window = inrange(event_time,$evt_min,$evt_max)

keep if (in_window == 1 | nevertreat == 1)


eststo clear
* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)
	
	
foreach measure in  n_natio n_readers heavy_arson {

	*-----------------------------------------------------------------------
	disp in red "Running specification `measure' on Any protection"

	eststo acce_`measure': reghdfe dec_acce  c.pre_*##c.`measure' c.post_*##c.`measure'    ${controls} if risk_acce , absorb(${fe}) cluster(b_app)

	* Save Stats
	cap qui save_summary_stats, outcome(dec_acce) 

	*---------------------------------------------------------------------------
	disp in red "Running specification `measure' on Full protection"

	eststo fluc_`measure': reghdfe dec_fluc c.pre_*##c.`measure' c.post_*##c.`measure'    ${controls} if risk_fluc , absorb(${fe}) cluster(b_app)

	* Save Stats
	cap qui save_summary_stats, outcome(dec_fluc) 
}


********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab acce* fluc*,  ///
	keep(*pre_* *post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

	log close