********************************************************************************
* Event Study Analysis - Modular Subsample Analysis
* With Multi-Group Overlay Plots
*
* Contains 4 specifications
* - Naive Regression on decision timing
* - Regression restricting on applications finished in X months
* - Hazard Model using LPM Model
* - Correctly specified hazard Model using cloglog
********************************************************************************

* CONFIGURATION SETTINGS
********************************************************************************

* SUBSAMPLE CONFIGURATION - CHANGE THIS TO ANALYZE BY DIFFERENT VARIABLES
global subsample_var "nation"      // Variable to subsample by (nation, gender, age_group, etc.)
global subsample_label "Nation"    // Label for output (Nation, Gender, Age Group, etc.)

* EVENT STUDY SETTINGS
global evt_min = -12              	// Minimum event time
global evt_max = 12              		// Maximum event time  
global evt_ref -1               	// Reference period (omitted)
global cluster_var bkz         		// Clustering variable
global controls               		// Additional controls (leave empty if none)
global max_dur = 12            		// Maximum duration in months

* FIXED EFFECTS - Note: subsample_var will be automatically removed in subsample regressions
global fixed_fx "bkz time ${subsample_var}"

* DATA PATHS
global max_dur_days = $max_dur * 30
global main_dataset 		"${IN}synthetic_full_bamf_applications.dta"
global main_panel_dataset 	"${IN}application_panel_csdid.dta"
global bkz_arson_dataset 	"${IN}bkz_arson_radius_monthly_balanced.dta"
global nevertreat = 0		// Keep never treated units

********************************************************************************
* PREPARE FIRST ARSON DATA
********************************************************************************

* Find first arson event for each station
use "${bkz_arson_dataset}", clear
keep if inrange(year,2015,2017)
keep if arson_25km == 1
bysort bkz (time): keep if _n == 1

keep bkz time
rename time first_arson_time
format first_arson_time %tm

tempfile first_arson
save `first_arson', replace

********************************************************************************
* SUBSAMPLE ANALYSIS BY ${subsample_label}
********************************************************************************

* Get list of subsample groups
use "${main_dataset}", clear

* Check if subsample variable exists
capture confirm variable ${subsample_var}
if _rc {
    di as error "ERROR: Variable '${subsample_var}' not found in dataset"
    di as error "Available variables: "
    describe, simple
    exit 111
}

levelsof ${subsample_var}, local(groups)
local group_count : word count `groups'

* Initialize lists to store model names for combined plotting
local models_reg1 ""
local models_reg2 ""
local models_reg3 ""
local group_labels ""

* Create fixed effects list without subsample variable
local subsample_fx : subinstr global fixed_fx "${subsample_var}" "", all
local subsample_fx = trim("`subsample_fx'")

* Loop through each group
foreach grp of local groups {
    
    di in red "ANALYZING ${subsample_label}: `grp'"

    * Clean group name for use in variable/graph names
    local grp_clean = subinstr("`grp'", " ", "_", .)
    local group_labels `"`group_labels' "`grp'""'
    
    **************************************************************************
    * Specification 1: Full Sample
    **************************************************************************
    
    use "${main_dataset}", clear
    
    * Merge first arson
    merge m:1 bkz using `first_arson', keep(3) nogen
    
    * Setup event time
    replace year = year(final_date)
    replace month = month(final_date)
    merge m:1 bkz year month using "${bkz_arson_dataset}", keep(1 3) keepus(time)
    gen event_time = time - first_arson_time
    
    if $nevertreat == 0 drop if missing(first_arson_time)
    gen in_window = inrange(event_time, ${evt_min}, ${evt_max})
    create_event_dummies, event_time(event_time)
   
    * Run regression for this group
    reghdfe final_dec pre_* post_* ${controls} ///
        if in_window == 1 & ${subsample_var} == `grp', ///
        absorb(`subsample_fx') cluster(${cluster_var})
    
    save_summary_stats, outcome(final_dec) treat(post_1)

	estimates store reg1_`grp_clean'

    local models_reg1 "`models_reg1' reg1_`grp_clean'"

    **************************************************************************
    * Specification 2: Short Duration
    **************************************************************************
    
    reghdfe final_dec pre_* post_* ${controls} ///
        if in_window == 1 & ${subsample_var} == `grp' & final_dur < $max_dur_days, ///
        absorb(`subsample_fx') cluster(${cluster_var})
    
    save_summary_stats, outcome(final_dec) treat(post_1)
    estimates store reg2_`grp_clean'
    local models_reg2 "`models_reg2' reg2_`grp_clean'"
    
    **************************************************************************
    * Specification 3: Panel Approval Linear
    **************************************************************************
    
    use "${main_panel_dataset}", clear
    
    * Check if subsample variable exists in panel data
    capture confirm variable ${subsample_var}
    if _rc {
        di as text "  Warning: ${subsample_var} not found in panel dataset, skipping Spec 3"
        continue
    }
    
    egen dec_time = min(cond(dec_period == 1, time, .)), by(id)
    gen at_risk = time <= dec_time
    drop if time_since_app > $max_dur
    keep if at_risk == 1
    
    if $nevertreat == 0 drop if nevertreat == 1
    gen in_window = inrange(event_time, ${evt_min}, ${evt_max})
    create_event_dummies, event_time(event_time)
    
    * Linear model
    reghdfe approved pre_* post_* ${controls} ///
        if in_window == 1 & ${subsample_var} == `grp', ///
        absorb(`subsample_fx' time_since_app) cluster(${cluster_var})
    
    save_summary_stats, outcome(approved) treat(post_1)
    estimates store reg3_`grp_clean'
    local models_reg3 "`models_reg3' reg3_`grp_clean'"
 
     **************************************************************************
    * Specification 4: Panel Approval Loglog
    ***********************************************************************
     * Linear model
    cloglog approved pre_* post_* ${controls} `subsample_fx' i.time_since_app ///
        if in_window == 1 & ${subsample_var} == `grp', ///
        cluster(${cluster_var})
    
    save_summary_stats, outcome(approved) treat(post_1)
    estimates store reg4_`grp_clean'
    local models_reg4 "`models_reg4' reg4_`grp_clean'"
 
}

********************************************************************************
* COMBINED MULTI-GROUP PLOTS
********************************************************************************

di as text ""
di as text "=========================================="
di as text "CREATING MULTI-GROUP OVERLAY PLOTS"
di as text "=========================================="

* Plot all groups together for each specification
plot_event_study_multigroup, ///
	models(`models_reg1') ///
	labels(`group_labels') ///
	title("Naive All ${subsample_label}s") ///
	ytitle("Coefficient") ///
	name(multi_reg1) 

	
plot_event_study_multigroup, ///
	models(`models_reg2') ///
	labels(`group_labels') ///
	title("Short Duration - All ${subsample_label}s") ///
	ytitle("Coefficient") ///
	name(multi_reg2) ///
	save("${OUT}event_study_${subsample_var}_reg2.png")


plot_event_study_multigroup, ///
	models(`models_reg3') ///
	labels(`group_labels') ///
	title("Panel Linear - All ${subsample_label}s") ///
	ytitle("Coefficient") ///
	name(multi_reg3) 

plot_event_study_multigroup, ///
	models(`models_reg4') ///
	labels(`group_labels') ///
	title("Panel Log - All ${subsample_label}s") ///
	ytitle("Coefficient") ///
	name(multi_reg4) 
	
********************************************************************************
* OUTPUT TABLES
********************************************************************************

* Individual group tables
foreach grp of local groups {
    local grp_clean = subinstr("`grp'", " ", "_", .)
    local grp_clean = subinstr("`grp_clean'", "-", "_", .)
    local grp_clean = subinstr("`grp_clean'", ".", "_", .)
    local grp_clean = subinstr("`grp_clean'", "(", "", .)
    local grp_clean = subinstr("`grp_clean'", ")", "", .)
    
    * Check which models exist for this group
    capture estimates dir reg1_`grp_clean'
    local has_reg1 = _rc == 0
    capture estimates dir reg2_`grp_clean'
    local has_reg2 = _rc == 0
    capture estimates dir reg3_`grp_clean'
    local has_reg3 = _rc == 0
    
    local group_models ""
    local group_titles ""
    if `has_reg1' {
        local group_models "`group_models' reg1_`grp_clean'"
        local group_titles `"`group_titles' "Full Sample""'
    }
    if `has_reg2' {
        local group_models "`group_models' reg2_`grp_clean'"
        local group_titles `"`group_titles' "Duration<${max_dur_days}""'
    }
    if `has_reg3' {
        local group_models "`group_models' reg3_`grp_clean'"
        local group_titles `"`group_titles' "Panel Linear""'
    }
    
    if "`group_models'" != "" {
        esttab `group_models', ///
            keep(pre_* post_*) ///
            b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
            title("Event Study Results - ${subsample_label}: `grp'") ///
            mtitles(`group_titles') ///
            scalars("mean_outcome Mean Outcome" "tot_treat Treated Obs" "n_unique Unique IDs")
    }
}

* Cross-group comparison tables (key coefficients)	
esttab `models_reg1', ///
	keep(post_1 post_2 post_3 post_6 post_12) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Cross-${subsample_label} Comparison - Full Sample") ///
	mtitles(`group_labels') ///
	scalars("mean_outcome Mean Outcome" "tot_treat Treated Obs")


esttab `models_reg2', ///
	keep(post_1 post_2 post_3 post_6 post_12) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Cross-${subsample_label} Comparison - Short Duration") ///
	mtitles(`group_labels') ///
	scalars("mean_outcome Mean Outcome" "tot_treat Treated Obs")


esttab `models_reg3', ///
	keep(post_1 post_2 post_3 post_6 post_12) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Cross-${subsample_label} Comparison - Panel Approval") ///
	mtitles(`group_labels') ///
	scalars("mean_outcome Mean Outcome" "tot_treat Treated Obs")


di as text ""
di as text "=========================================="
di as text "ANALYSIS COMPLETE"
di as text "Subsample variable: ${subsample_var}"
di as text "Number of groups analyzed: `group_count'"
di as text "=========================================="