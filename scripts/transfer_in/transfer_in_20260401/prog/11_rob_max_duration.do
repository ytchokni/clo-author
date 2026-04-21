*-----------------------------------------------------------------
* 11_rob_max_duration.do — Robustness: alternative censoring thresholds
* Forschungsvorhaben: GWAP_9633_2_2024_07
* Bearbeitet von: Yogam Tchokni
*
* Tests sensitivity of main results to the maximum-duration cutoff
* used to define the risk set. The main analysis censors at 11 months;
* here the cutoff is varied to 12, 18, and 24 months, for both the
* acceptance (dec_acce) and subsidiary-protection (dec_fluc) outcomes.
*
* Changes from previous version (2026-03-10):
* - Added dec_fluc estimation block inside the foreach loop (previously
*   only dec_acce was estimated)
* - Updated esttab call to include dec_fluc results alongside dec_acce
*-----------------------------------------------------------------

cap log close
log using "${log}/11_rob_max_duration.log", replace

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

* Robustness test where we change the cutoff date for our risk set.
* In main analysis periods 12 months after the application are deleted.
* Here we change the observed periods to assess which periods are most affected by
* treatment
* We change the max duration to 12 18 and 24
********************************************************************************
eststo clear

use "${data}/05_application_panel_arson_25km.dta", clear

if $test == 1 sample 1

gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)


* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

* Keep observations within event window
gen in_window = inrange(event_time,$evt_min,$evt_max)

keep if (in_window == 1 | nevertreat == 1)

global fe b_app k_app time_since_app#time#nation


foreach max_dur in 24 18{

	*---------------------------------------------------------------------------
	disp in red "Running specification `max_dur' on Any protection"
	capture noisily{
	eststo acce_`max_dur': reghdfe dec_acce  pre_* post_* ${controls} if risk_acce & inrange(time_since_app,0,`max_dur'), absorb(${fe}) cluster(b_app)

	* Save Stats
	qui save_summary_stats, outcome(dec_acce)
	}

	* NEW: Add dec_fluc estimation
	disp in red "Running specification `max_dur' on Full protection"
	capture noisily{
	eststo fluc_`max_dur': reghdfe dec_fluc pre_* post_* ${controls} if risk_fluc & inrange(time_since_app,0,`max_dur'), absorb(${fe}) cluster(b_app)
	* Save Stats
	qui save_summary_stats, outcome(dec_fluc)
	}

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
