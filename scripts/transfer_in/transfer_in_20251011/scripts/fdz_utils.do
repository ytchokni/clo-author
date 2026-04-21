
********************************************************************************
* Program to Create Event Time Dummies
********************************************************************************
capture program drop create_event_dummies
program define create_event_dummies
    syntax, event_time(varname) [evt_min(integer -12) evt_max(integer 12) evt_ref(integer -1)]
    
    * Use globals if not specified
    if `evt_min' == -12 & "${evt_min}" != "" local evt_min = ${evt_min}
    if `evt_max' == 12 & "${evt_max}" != "" local evt_max = ${evt_max}
    if `evt_ref' == -1 & "${evt_ref}" != "" local evt_ref = ${evt_ref}
    
    * Drop existing dummies if they exist
    capture drop pre_* post_*
    
    di as result "Creating event time dummies with reference period = `evt_ref'"
    
    * Create dummies for all periods except reference
    forvalues t = `evt_min'/`evt_max' {
        if `t' != `evt_ref' {
            * Calculate distance from reference
            local dist = `t' - `evt_ref'
            
            if `dist' < 0 {
                * Pre-reference period
                gen pre_`=abs(`dist')' = (`event_time' == `t')
                label var pre_`=abs(`dist')' "Event time = `t' (ref-`=abs(`dist')')"
            }
            else {
                * Post-reference period
                gen post_`dist' = (`event_time' == `t')
                label var post_`dist' "Event time = `t' (ref+`dist')"
            }
        }
    }
    
    * Count dummies created
	di as text "  Reference period: `evt_ref' (omitted)"
    di as text "  Pre-reference dummies: pre_1 to pre_`=abs(`evt_min' - `evt_ref')' (periods `evt_min' to `=`evt_ref'-1')"
    di as text "  Post-reference dummies: post_`=`evt_ref'+1-`evt_ref'' to post_`=`evt_max'-`evt_ref'' (periods `=`evt_ref'+1' to `evt_max')"
end

* Usage examples:
*   create_event_dummies, event_time(event_time)                    // Uses globals
*   create_event_dummies, event_time(my_evt_time) evt_min(-24)     // Custom window
*   create_event_dummies, event_time(event_time) evt_ref(-3)       // Custom reference

********************************************************************************
* Event Study Plot Program
********************************************************************************
capture program drop plot_event_study
program define plot_event_study
    syntax, [title(string) ytitle(string) name(string) yline(real 0) ///
             save(string) width(integer 6) height(integer 4)]
    
    * Set defaults
    if "`title'" == "" local title "Event Study"
    if "`ytitle'" == "" local ytitle "Coefficient"
    if "`name'" == "" local name "event_study"
    
    * Extract event window from globals
    local evt_min = ${evt_min}
    local evt_max = ${evt_max}
    local evt_ref = ${evt_ref}
    
    * Extract coefficients by looping through event times
    local coef_list ""
    local se_list ""
    local time_list ""
    
    forvalues t = `evt_min'/`evt_max' {
        if `t' == `evt_ref' {
            * Reference period - coefficient is 0
            local coef_list "`coef_list' 0"
            local se_list "`se_list' 0"
            local time_list "`time_list' `t'"
        }
        else {
            * Calculate distance from reference to get dummy name
            local dist = `t' - `evt_ref'
            
            if `dist' < 0 {
                * Pre-reference: use pre_#
                local varname "pre_`=abs(`dist')'"
            }
            else {
                * Post-reference: use post_#
                local varname "post_`dist'"
            }
            
            * Try to extract coefficient
            capture {
                local b = _b[`varname']
                local se = _se[`varname']
                local coef_list "`coef_list' `b'"
                local se_list "`se_list' `se'"
                local time_list "`time_list' `t'"
            }
        }
    }
    
    * Create temporary dataset for plotting
    preserve
    clear
    
    local n : word count `coef_list'
    set obs `n'
    
    gen event_time = .
    gen coef = .
    gen se = .
    
    forvalues j = 1/`n' {
        local t : word `j' of `time_list'
        local b : word `j' of `coef_list'
        local s : word `j' of `se_list'
        
        qui replace event_time = `t' in `j'
        qui replace coef = `b' in `j'
        qui replace se = `s' in `j'
    }
    
    * Calculate 95% confidence intervals
    qui gen ci_low = coef - 1.96*se
    qui gen ci_high = coef + 1.96*se
    
    * Determine xline position (between reference and first post period)
    local xline_pos = `evt_ref' + 0.5
    
    * Create the plot
    twoway (rcap ci_low ci_high event_time, lcolor(stc1%50) lwidth(medium)) ///
           (scatter coef event_time, mcolor(stc1) msize(medium)), ///
           xline(`xline_pos', lpattern(dash) lcolor(red%60) lwidth(medium)) ///
           yline(`yline', lpattern(solid) lcolor(gs10)) ///
           xlabel(`evt_min'(2)`evt_max', labsize(small)) ///
           xtitle("Event Time (Months Relative to First Arson)", size(medium)) ///
           ytitle("`ytitle'", size(medium)) ///
           title("`title'", size(medlarge)) ///
           legend(off) ///
           graphregion(color(white)) bgcolor(white) ///
           name(`name', replace)
    
    * Save if requested
    if "`save'" != "" {
        graph export "`save'", replace width(`width'00) height(`height'00)
    }
    
    restore
end

********************************************************************************
* Program to Extract and Display Event Time Coefficients
********************************************************************************
capture program drop display_event_coefs
program define display_event_coefs
    syntax, [save(string) title(string)]
    
    if "`title'" == "" local title "Event Study Coefficients"
    
    * Extract event window
    local evt_min = ${evt_min}
    local evt_max = ${evt_max}
    local evt_ref = ${evt_ref}
    
    * Build keep list for esttab based on distance from reference
    local keep_list ""
    
    forvalues t = `evt_min'/`evt_max' {
        if `t' != `evt_ref' {
            local dist = `t' - `evt_ref'
            
            if `dist' < 0 {
                * Pre-reference
                local keep_list "`keep_list' pre_`=abs(`dist')'"
            }
            else {
                * Post-reference
                local keep_list "`keep_list' post_`dist'"
            }
        }
    }
    
    * Display with esttab
    if "`save'" != "" {
        esttab using "`save'", ///
            keep(`keep_list') ///
            b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
            title("`title'") ///
            note("Reference period: `evt_ref' (omitted)") ///
            mtitles ///
            scalars("N Observations" "r2_a Adjusted R-squared") ///
            replace
    }
    else {
        esttab, ///
            keep(`keep_list') ///
            b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
            title("`title'") ///
            note("Reference period: `evt_ref' (omitted)") ///
            mtitles ///
            scalars("N Observations" "r2_a Adjusted R-squared")
    }
end

********************************************************************************
* Multi-Group Event Study Plot Program
* Plots all groups on the same graph with different colors/markers
* Works for any categorical variable (nations, gender, age groups, etc.)
********************************************************************************
capture program drop plot_event_study_multigroup
program define plot_event_study_multigroup
    syntax, models(string) labels(string) [title(string) ytitle(string) ///
            name(string) yline(real 0) save(string) width(integer 8) height(integer 6)]
    
    * Set defaults
    if "`title'" == "" local title "Event Study - Multi-Group Comparison"
    if "`ytitle'" == "" local ytitle "Coefficient"
    if "`name'" == "" local name "event_study_multi"
    

	* Extract event window from globals
	local evt_min = ${evt_min}
	local evt_max = ${evt_max}
	local evt_ref = ${evt_ref}

	* Count number of models
	local n_models : word count `models'

	* Define colors and markers for up to 12 groups
	local colors "stc1 stc2 stc3 dkorange purple teal cranberry brown gold emerald blue red"
	local markers "circle diamond triangle square plus x Oh Dh Th Sh"
	local patterns "solid dash shortdash dash_dot longdash_dot"

	* Initialize plot command
	local plot_cmd ""
	local legend_order ""
	local legend_labels ""

	* Create temporary dataset for all groups
	preserve
	clear

	* Calculate total observations needed
	local n_times = `evt_max' - `evt_min' + 1
	local total_obs = `n_times' * `n_models'
	set obs `total_obs'

	gen event_time = .
	gen coef = .
	gen se = .
	gen group_id = .
	gen group_label = ""

	local obs_counter = 1
	local model_counter = 1

	* Loop through each model/group
	foreach model of local models {
		
		* Get label for this group
		local group_label : word `model_counter' of `labels'
		
		* Restore estimates for this model
		qui estimates restore `model'
		
		* Extract coefficients for this group
		forvalues t = `evt_min'/`evt_max' {
			
			if `t' == `evt_ref' {
				* Reference period - coefficient is 0
				qui replace event_time = `t' in `obs_counter'
				qui replace coef = 0 in `obs_counter'
				qui replace se = 0 in `obs_counter'
				qui replace group_id = `model_counter' in `obs_counter'
				qui replace group_label = "`group_label'" in `obs_counter'
				local obs_counter = `obs_counter' + 1
			}
			else {
				* Calculate distance from reference to get dummy name
				local dist = `t' - `evt_ref'
				
				if `dist' < 0 {
					local varname "pre_`=abs(`dist')'"
				}
				else {
					local varname "post_`dist'"
				}
				
				* Extract coefficient
				capture {
					local b = _b[`varname']
					local se_val = _se[`varname']
					
					qui replace event_time = `t' in `obs_counter'
					qui replace coef = `b' in `obs_counter'
					qui replace se = `se_val' in `obs_counter'
					qui replace group_id = `model_counter' in `obs_counter'
					qui replace group_label = "`group_label'" in `obs_counter'
					local obs_counter = `obs_counter' + 1
				}
			}
		}
		
		local model_counter = `model_counter' + 1
	}

	* Calculate confidence intervals
	qui gen ci_low = coef - 1.96*se
	qui gen ci_high = coef + 1.96*se

	* Build twoway plot command for each group
	local model_counter = 1
	foreach model of local models {
		
		* Get color, marker, and pattern
		local color : word `model_counter' of `colors'
		local marker : word `model_counter' of `markers'
		local pattern : word `model_counter' of `patterns'
		local label : word `model_counter' of `labels'
		if "`color'" == "" local color "stc1"
		if "`marker'" == "" local marker "circle"
		if "`pattern'" == "" local pattern "solid"
		
		* Get label
		local group_label : word `model_counter' of `labels'
		
		* Add confidence interval bands (rcap)
		local plot_cmd "`plot_cmd' (rcap ci_low ci_high event_time if group_id == `model_counter', lcolor(`color'%30) lwidth(thin))"
		
		* Add coefficient line and points
		local plot_cmd "`plot_cmd' (scatter coef event_time if group_id == `model_counter', lcolor(`color') mcolor(`color') msymbol(`marker') lpattern(`pattern') msize(medium))"
		
		* Build legend
		local legend_order "`legend_order' `=`model_counter'*2'"
		local legend_labels `"`legend_labels' label(`=`model_counter'*2' "`label'")"'
		
		local model_counter = `model_counter' + 1
	}

	* Determine xline position
	local xline_pos = `evt_ref' + 0.5

	* Create the plot
	twoway `plot_cmd', ///
		   xline(`xline_pos', lpattern(dash) lcolor(red%60) lwidth(medium)) ///
		   yline(0, lpattern(solid) lcolor(gs10)) ///
		   xlabel(`evt_min'(2)`evt_max', labsize(small)) ///
		   xtitle("Event Time (Months Relative to First Arson)", size(medium)) ///
		   ytitle("`ytitle'", size(medium)) ///
		   title("`title'", size(medlarge)) ///
		   legend(order(`legend_order') `legend_labels' rows(3) size(small) region(lcolor(gs12))) ///
		   graphregion(color(white)) bgcolor(white) ///
		   name(`name', replace)


	restore
end

********************************************************************************
* Program to Extract and Display Event Time Coefficients
********************************************************************************


********************************************************************************
* Store summary statistics
********************************************************************************
capture program drop save_summary_stats
program define save_summary_stats
	syntax, [outcome(string) treat(string)]

	sum `outcome' if e(sample), detail
	estadd scalar mean_outcome = r(mean)
	
	count if `treat' == 1 & e(sample) == 1
	estadd scalar tot_treat = r(N)

	unique id if  e(sample) == 1
	estadd scalar n_unique = r(unique)

end