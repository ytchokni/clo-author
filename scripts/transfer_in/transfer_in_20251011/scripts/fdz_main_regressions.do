********************************************************************************
* Event Study Analysis - BAMF and Court Decisions
* Configurable Event Study with Plots and Tables
*
* Contains 4 specification
* - Naive Regression on decision timing
* - Regression restricting on applications finished in X months
* - Hazard Model using LPM Model
* - Correctly specified hazard Model using cloglog
********************************************************************************

* CONFIGURATION SETTINGS
********************************************************************************
global evt_min = -12              	// Minimum event time
global evt_max = 12              		// Maximum event time  
global evt_ref -1               	// Reference period (omitted)
global fixed_fx bkz time nation     // Fixed effects for reghdfe
global cluster_var bkz         		// Clustering variable
global controls               		// Additional controls (leave empty if none)
global max_dur = 12            		// Additional controls (leave empty if none)

global max_dur_days = $max_dur * 30

global main_dataset 		"${IN}synthetic_full_bamf_applications.dta"
global main_panel_dataset 	"${IN}application_panel_csdid.dta"
global bkz_arson_dataset 	"${IN}bkz_arson_radius_monthly_balanced.dta"

global nevertreat = 0		// Keep never treated units

********************************************************************************
* ANALYSIS BEGINS
********************************************************************************

* Load data
use "${main_dataset}", clear

* Find first arson event for each station
preserve
use "${bkz_arson_dataset}", clear
keep if inrange(year,2015,2017)
keep if arson_25km == 1
bysort bkz (time): keep if _n == 1

keep bkz time
rename time first_arson_time
format first_arson_time %tm

tempfile first_arson
save `first_arson', replace
restore

merge m:1 bkz using `first_arson', keep(3) nogen

********************************************************************************
* Event Study Setup 
********************************************************************************

* Get BAMF decision time period
replace year = year(final_date)
replace month = month(final_date)
gen year_month = ym(year,month)

merge m:1 bkz year month using "${bkz_arson_dataset}", ///
    keep(1 3) keepus(time)

* Event time for BAMF decision (months relative to first arson)
gen event_time = time - first_arson_time


* Keep never treated
if $nevertreat == 0 drop if missing(first_arson_time) 

* Keep observations within event window
gen in_window = inrange(event_time, ${evt_min}, ${evt_max})

* Create event time dummies using program
create_event_dummies, event_time(event_time)

********************************************************************************
* Regression 1: Full Sample No Restrictionns
* This is a weighted sum of effects at bamf and court
********************************************************************************

reghdfe final_dec pre_* post_* ${controls} if in_window == 1, ///
    absorb(${fixed_fx}) cluster(${cluster_var})
	
* Save Stats
save_summary_stats, outcome(final_dec)	treat(post_1)
	
* Store results
estimates store reg1



* Create plot
plot_event_study, ///
    title("BAMF Final Decision - Full Sample") ///
    ytitle("Coefficient") ///
    name(bamf_full) 

* Display coefficients table
display_event_coefs, title("Event Study: BAMF Final Decision")


********************************************************************************
* Regression 2: Restricted to Shorter Timeframes (Duration < 365 days)
* This restricts to cases that weren't appealed therefore 
* effect loses power if high appeal rate
********************************************************************************

reghdfe final_dec pre_* post_* ${controls} if in_window == 1 & final_dur < $max_dur_days , ///
    absorb(${fixed_fx}) cluster(${cluster_var})

* Save Stats
save_summary_stats, outcome(final_dec) treat(post_1)
	
* Store results
estimates store reg2


* Create plot
plot_event_study, ///
    title("BAMF Decision - Duration < {$max_dur_days} Days") ///
    ytitle("Coefficient") ///
    name(bamf_short)


********************************************************************************
* Regression 3: Panel Data - Approval Status
********************************************************************************

use "${main_panel_dataset}", clear

egen dec_time = min(cond(dec_period == 1, time, .)), by(id)
gen at_risk = time <= dec_time

drop if time_since_app >  $max_dur
keep if at_risk == 1 

* Keep never treated
if $nevertreat == 0 drop if nevertreat == 1 

* Keep observations within event window
gen in_window = inrange(event_time, ${evt_min}, ${evt_max})

* Create event time dummies using program
create_event_dummies, event_time(event_time)

* Linear model
reghdfe approved pre_* post_* ${controls} if in_window == 1, ///
    absorb(${fixed_fx} time_since_app) cluster(${cluster_var})

* Save Stats
save_summary_stats, outcome(approved) treat(post_1)

* Store results
estimates store reg3

* Create plot
plot_event_study, ///
    title("Approval Rate - Panel Linear") ///
    ytitle("Coefficient") ///
    name(approval_panel_linear) 

	
* Logit model (optional)
cloglog approved pre_* post_* i.time_since_app i.nation ${controls} if in_window == 1, ///
    cluster(${cluster_var})

* Save Stats
save_summary_stats, outcome(approved) treat(post_1)

estimates store reg3_logit


* Create plot
plot_event_study, ///
    title("Approval Rate - Panel Logit") ///
    ytitle("Coefficient") ///
    name(approval_panel_logit)


********************************************************************************
* Combined Output Tables
********************************************************************************

* Also output as text table
esttab reg1 reg2 reg3 reg3_logit, ///
	keep(pre_* post_*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles("Full Sample" "Duration<365" "Panel Linear" "Panel Logit") ///
	scalars("mean_outcome Mean Outcome" "tot_treat Treated Obs" "n_unique Unique IDs") ///
	replace

	
********************************************************************************
* Combined Graph
********************************************************************************

graph combine bamf_full bamf_short approval_panel_linear approval_panel_logit, ///
    rows(2) cols(2) ///
    graphregion(color(white)) ///
    name(combined, replace) 
