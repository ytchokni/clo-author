********************************************************************************
* Event Study Analysis - Modular Subsample Analysis
* Updated to match main specification naming conventions
* Analyzes subsamples with consistent variable names and fixed effects
********************************************************************************

cap log close
log using "${log}/07_subsample_analysis.log", replace

* CONFIGURATION SETTINGS
********************************************************************************

* SUBSAMPLE CONFIGURATION - CHANGE THIS TO ANALYZE BY DIFFERENT VARIABLES
global subsample_var syria p_geschl     // Variable to subsample by (nation, p_geschl, etc.)

* SPECIFICATION SELECTION (1-4)
global spec = 1                    // Which specification to run (1, 2, 3, or 4)

* EVENT STUDY SETTINGS
global evt_min = -9              	// Minimum event time
global evt_max = 12              	// Maximum event time  
global evt_ref -1               	// Reference period (omitted)
global max_dur = 12            		// Maximum duration in months
global t_min = 2015
global t_max = 2018
* CONTROLS AND FIXED EFFECTS
global controls i.p_geschl i.p_famst birthy under18

* FIXED EFFECTS
global fe b_app k_app_ags nation

* SAMPLE RESTRICTION
global sample "regular_w == 1 & same_county == 0"


* DATA PATHS
global main_panel_dataset "${data}/05_application_panel_csdid.dta"

* OUTCOME VARIABLE
global outcome "dec_acce"          // dec_acce or dec_fluc

********************************************************************************
* SUBSAMPLE ANALYSIS BY`subsample_var'
********************************************************************************

use "${main_panel_dataset}", clear

if $test == 1 sample 1

* Main sample restrictions
keep if nevertreat == 0
keep if $sample
    
drop if time_since_app > $max_dur

gen at_risk = time <= dec_time

* Keep observations within event window
gen in_window = event_time < ${evt_max}

keep if at_risk == 1 & (in_window == 1 | nevertreat == 1)

* Keep observations within timeframe
keep if inrange(year, $t_min, $t_max)

* Create event time dummies
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)


foreach subsample_var in $subsample_vars{

    * Get list of subsample groups
    levelsof `subsample_var', local(groups)
    local group_count : word count `groups'

    * Initialize lists to store model names for combined plotting
    local models 
    local group_labels
    local sub_models

    di as text ""
    di as text "=========================================="
    di as text "ANALYZING BY `subsample_var'"
    di as text "Number of groups: `group_count'"
    di as text "=========================================="

    * Loop through each group
    foreach grp of local groups {
        
        di in red "ANALYZING`subsample_var': `grp'"
        
        * Clean group name for use in variable/graph names
        local grp_clean = subinstr("`grp'", " ", "_", .)
        local grp_clean = subinstr("`grp_clean'", "-", "_", .)
        local grp_clean = subinstr("`grp_clean'", ".", "_", .)
        local grp_clean = subinstr("`grp_clean'", "(", "", .)
        local grp_clean = subinstr("`grp_clean'", ")", "", .)
        local group_labels `"`group_labels' "`grp'""'
        
        **************************************************************************
        * Prepare data for this subsample
        **************************************************************************
        preserve

        * Keep only this subsample group
        keep if ${subsample_var} == `grp'
        
    
        **************************************************************************
        * Run regression for this group
        **************************************************************************
        

        di as text "  Running ${spec_name} for group: `grp'"
        
        quietly reghdfe ${outcome} pre_* post_* ${controls}, ///
            absorb($fe hz_ti_cy) cluster(b_app)
        
        save_summary_stats, outcome(${outcome})
        estimates store grp_`grp_clean'
        local sub_models "`sub_models' grp_`subsample_var'_`grp_clean'"
        
        restore
        
        di as text "  Completed analysis for`subsample_var': `grp'"
        di as text ""
    }

    ********************************************************************************
    * COMBINED MULTI-GROUP PLOTS
    ********************************************************************************

    plot_event_study_multigroup, ///
        models(`sub_models') ///
        labels(`group_labels') ///
        title("Spec ${spec}: ${spec_name} - All`subsample_var's") ///
        name(`subsample_var')

    * Add to models
    local models `models' `sub_models'

}
********************************************************************************
* OUTPUT TABLES
********************************************************************************


esttab `models', ///
    keep(pre_* post_*) ///
    b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
    title("Event Study Results") ///
    mtitles(`group_labels') ///
    scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved" ///
            "tot_treat Treated Periods" "n_unique Persons") ///
    replace

log close
