*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. //*



cap program drop z_score
program define z_score 
	args variable
	qui sum `variable'
	qui replace `variable' = (`variable' - r(mean)) / r(sd)
	sum `variable'
	assert r(mean) >-.01 &  r(mean) <.01
	assert r(sd) >.99 &  r(sd) <1.01

end


cap program drop dummy_larger0
program define dummy_larger0 
	qui replace `variable' = `variable'  > 0 & !missing(`variable')
	assert inlist(`variable',0,1,.)
end


	cap program drop plot_event_month
	program define plot_event_month
	args t_min t_max base stub plot_name 
	
	mat results = J(-`t_min' + `t_max' + 1,7,.)
	
	forv t =  `t_min' (1) `t_max' {
		disp `t'
		mat results[`t'-`t_min'+1,1] = `t'
		
		if `t' < `base'{
			local m = -`t'
			qui lincom `stub'_n`m'
		}
		if `t' > `base' {
			qui lincom `stub'_`t'
			
		}
		
		if `t' != `base'{
			mat results[`t'-`t_min'+1,2] = `r(estimate)'
			mat results[`t'-`t_min'+1,3] = `r(lb)'
			mat results[`t'-`t_min'+1,4] = `r(ub)'
		}
	}
	
	preserve
	clear
	svmat results
	
	rename (results1 results2 results3 results4) (t b_pe b_lb b_ub)
	
	replace b_pe = 0 if t == `base'

	
	twoway  (scatter  b_pe t, color(stblue)) (rcap  b_lb b_ub t, color(stblue)) ///
			, xline(-0.5) xlabel(-12(1)12) yline(0) name(`plot_name', replace)
			
	restore
	end
	
	cap program drop plot_event_month
	program define plot_event_month
	args range base stub plot_name 
	
	
	mat results = J(`range'*2 + 1,7,.)
	
	local m = 0
	local t_min = `base' - `range'
	local t_max = `base' + `range'
	
	forv t =  `t_min' (1) `t_max' {
		disp `t'
		local m = `m' + 1 
		mat results[`m',1] = `t'
		qui lincom `t'.`stub'_pos
		
		
		if `t' != `base'{
			mat results[`m',2] = `r(estimate)'
			mat results[`m',3] = `r(lb)'
			mat results[`m',4] = `r(ub)'
		}
			}
	
	preserve
	clear
	svmat results
	
	
	rename (results1 results2 results3 results4) (t b_pe b_lb b_ub)
	
	disp $offset
	replace t = t - $offset
	replace b_pe = 0 if t == `base' - $offset

	local xmin = -`range'
	local xmax = `range'
	
	list
	
	twoway  (scatter  b_pe t, color(stblue)) (rcap  b_lb b_ub t, color(stblue)) ///
			, xline(-0.5) xlabel(`xmin'(1)`xmax') yline(0) name(`plot_name', replace)
			
	restore
	end	
	
		
	
********************************************************************************
**# Create numerical  id
********************************************************************************		
	use  ${orig}/1_P_Personendaten, clear
	
	keep id 
	duplicates drop
	gen id_num = _n
	save  ${data}/numerical_ids, replace

	
********************************************************************************
**# Create bkz to bula mapping
********************************************************************************	
	
	use ${orig}/3_M_Meldestatus.dta, clear
	
	keep m_mb_bl zm_mb
	
	rename zm_mb bkz
	rename m_mb_bl bkz_state
	duplicates drop
	save  ${data}/bkz_bula, replace
	


********************************************************************************
**#Program to Create Event Time Dummies
********************************************************************************
capture program drop create_event_dummies
program define create_event_dummies
    syntax, event_time(varname) [evt_min(integer -12) evt_max(integer 12) evt_ref(integer -1)]
    

    * Drop existing dummies if they exist
    capture drop pre_* post_*
    
    di as result "Creating event time dummies with reference period = `evt_ref'"
    
	
	local evt_max = `evt_max' -1
    
	* Create dummies for all periods except reference
    forvalues t = `evt_min'/`evt_max' {
        if `t' != `evt_ref' {
            * Calculate distance from reference
            local dist = `t' - `evt_ref'
            
            if `dist' < 0 {
                * Pre-reference period
                gen pre_`=abs(`dist')' = (`event_time' == `t')
                label var pre_`=abs(`dist')' "Event time = `t' (ref-`=abs(`dist')')"
				qui replace pre_`=abs(`dist')' = 0 if missing(pre_`=abs(`dist')')
            }
            else {
                * Post-reference period
                gen post_`dist' = (`event_time' == `t')
                label var post_`dist' "Event time = `t' (ref+`dist')"
				qui replace post_`dist' = 0 if missing(post_`dist')
            }
        }
    }
    
    * Count dummies created
	di as text "  Reference period: `evt_ref' (omitted)"
    di as text "  Pre-reference dummies: pre_1 to pre_`=abs(`evt_min' - `evt_ref')' (periods `evt_min' to `=`evt_ref'-1')"
    di as text "  Post-reference dummies: post_`=`evt_ref'+1-`evt_ref'' to post_`=`evt_max'-`evt_ref'' (periods `=`evt_ref'+1' to `evt_max')"
	 di as text " Nevertreated also coded as zeros"
end

* Usage examples:
*   create_event_dummies, event_time(event_time)                    // Uses globals
*   create_event_dummies, event_time(my_evt_time) evt_min(-24)     // Custom window
*   create_event_dummies, event_time(event_time) evt_ref(-3)       // Custom reference

********************************************************************************
**#Event Study Plot Program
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
**#Program to Extract and Display Event Time Coefficients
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
    
	local evt_max = `evt_max' - 1
	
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
            scalars("N Observations" "mean_outcome DV" "tot_treat Treated" "n_unique Unique .") ///
            replace
    }
    else {
        esttab, ///
            keep(`keep_list') ///
            b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
            title("`title'") ///
            note("Reference period: `evt_ref' (omitted)") ///
            mtitles ///
            scalars("N Observations" "mean_outcome Mean DV" "tot_treat N Treated" "n_unique Unique Ind.") 
    }
end

********************************************************************************
**# Multi-Group Event Study Plot Program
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
**# Store summary statistics
********************************************************************************
capture program drop save_summary_stats
program define save_summary_stats
	syntax, [outcome(string) event_var(string)]

	* Default event variable
	if "`event_var'" == "" local event_var "event_time"

	sum `outcome' if e(sample)
	estadd scalar mean_outcome = r(mean)

	egen max_outc = max(`outcome'), by(id)
	bysort id:gen n = _n
	sum max_outc if e(sample) & n == 1
	estadd scalar mean_outcome_id = r(mean)
	drop n max_outc

	* Use the specified event variable for treated-period count
	count if `event_var' > -1 & e(sample) == 1
	estadd scalar tot_treat = r(N)

	unique id if  e(sample) == 1
	estadd scalar n_unique = r(unique)

end

**# Value label AGS

********************************************************************************
**#Import bkz Mapping
********************************************************************************
	import delimited ${tran}/20260106_in/final/bkz_info.csv, clear   varnames(1)
	
destring bkz ags lat lon service_ags , replace  force    
drop if missing(bkz)
#del ;
	label define vlab_ags
		1001    "[1001] Flensburg"
		1002    "[1002] Kiel"
		1003    "[1003] Lübeck"
		1004    "[1004] Neumünster"
		1051    "[1051] Dithmarschen"
		1053    "[1053] Herzogtum Lauenburg"
		1054    "[1054] Nordfriesland"
		1055    "[1055] Ostholstein"
		1056    "[1056] Pinneberg"
		1057    "[1057] Plön"
		1058    "[1058] Rendsburg-Eckernförde"
		1059    "[1059] Schleswig-Flensburg"
		1060    "[1060] Segeberg"
		1061    "[1061] Steinburg"
		1062    "[1062] Stormarn"
		2000    "[2000] Hamburg"
		3101    "[3101] Braunschweig"
		3102    "[3102] Salzgitter"
		3103    "[3103] Wolfsburg"
		3151    "[3151] Gifhorn"
		3153    "[3153] Goslar"
		3154    "[3154] Helmstedt"
		3155    "[3155] Northeim"
		3157    "[3157] Peine"
		3158    "[3158] Wolfenbüttel"
		3159    "[3159] Göttingen"
		3241    "[3241] Region Hannover"
		3251    "[3251] Diepholz"
		3252    "[3252] Hameln-Pyrmont"
		3254    "[3254] Hildesheim"
		3255    "[3255] Holzminden"
		3256    "[3256] Nienburg (Weser)"
		3257    "[3257] Schaumburg"
		3351    "[3351] Celle"
		3352    "[3352] Cuxhaven"
		3353    "[3353] Harburg"
		3354    "[3354] Lüchow-Dannenberg"
		3355    "[3355] Lüneburg"
		3356    "[3356] Osterholz"
		3357    "[3357] Rotenburg (Wümme)"
		3358    "[3358] Heidekreis"
		3359    "[3359] Stade"
		3360    "[3360] Uelzen"
		3361    "[3361] Verden"
		3401    "[3401] Delmenhorst"
		3402    "[3402] Emden"
		3403    "[3403] Oldenburg (Oldb)"
		3404    "[3404] Osnabrück"
		3405    "[3405] Wilhelmshaven"
		3451    "[3451] Ammerland"
		3452    "[3452] Aurich"
		3453    "[3453] Cloppenburg"
		3454    "[3454] Emsland"
		3455    "[3455] Friesland"
		3456    "[3456] Grafschaft Bentheim"
		3457    "[3457] Leer"
		3458    "[3458] Oldenburg"
		3459    "[3459] Osnabrück"
		3460    "[3460] Vechta"
		3461    "[3461] Wesermarsch"
		3462    "[3462] Wittmund"
		4011    "[4011] Bremen"
		4012    "[4012] Bremerhaven"
		5111    "[5111] Düsseldorf"
		5112    "[5112] Duisburg"
		5113    "[5113] Essen"
		5114    "[5114] Krefeld"
		5116    "[5116] Mönchengladbach"
		5117    "[5117] Mülheim an der Ruhr"
		5119    "[5119] Oberhausen"
		5120    "[5120] Remscheid"
		5122    "[5122] Solingen"
		5124    "[5124] Wuppertal"
		5154    "[5154] Kleve"
		5158    "[5158] Mettmann"
		5162    "[5162] Rhein-Kreis Neuss"
		5166    "[5166] Viersen"
		5170    "[5170] Wesel"
		5314    "[5314] Bonn"
		5315    "[5315] Köln"
		5316    "[5316] Leverkusen"
		5334    "[5334] Städteregion Aachen"
		5358    "[5358] Düren"
		5362    "[5362] Rhein-Erft-Kreis"
		5366    "[5366] Euskirchen"
		5370    "[5370] Heinsberg"
		5374    "[5374] Oberbergischer Kreis"
		5378    "[5378] Rheinisch-Bergischer Kreis"
		5382    "[5382] Rhein-Sieg-Kreis"
		5512    "[5512] Bottrop"
		5513    "[5513] Gelsenkirchen"
		5515    "[5515] Münster"
		5554    "[5554] Borken"
		5558    "[5558] Coesfeld"
		5562    "[5562] Recklinghausen"
		5566    "[5566] Steinfurt"
		5570    "[5570] Warendorf"
		5711    "[5711] Bielefeld"
		5754    "[5754] Gütersloh"
		5758    "[5758] Herford"
		5762    "[5762] Höxter"
		5766    "[5766] Lippe"
		5770    "[5770] Minden-Lübbecke"
		5774    "[5774] Paderborn"
		5911    "[5911] Bochum"
		5913    "[5913] Dortmund"
		5914    "[5914] Hagen"
		5915    "[5915] Hamm"
		5916    "[5916] Herne"
		5954    "[5954] Ennepe-Ruhr-Kreis"
		5958    "[5958] Hochsauerlandkreis"
		5962    "[5962] Märkischer Kreis"
		5966    "[5966] Olpe"
		5970    "[5970] Siegen-Wittgenstein"
		5974    "[5974] Soest"
		5978    "[5978] Unna"
		6411    "[6411] Darmstadt"
		6412    "[6412] Frankfurt am Main"
		6413    "[6413] Offenbach am Main"
		6414    "[6414] Wiesbaden"
		6431    "[6431] Bergstraße"
		6432    "[6432] Darmstadt-Dieburg"
		6433    "[6433] Groß-Gerau"
		6434    "[6434] Hochtaunuskreis"
		6435    "[6435] Main-Kinzig-Kreis"
		6436    "[6436] Main-Taunus-Kreis"
		6437    "[6437] Odenwaldkreis"
		6438    "[6438] Offenbach"
		6439    "[6439] Rheingau-Taunus-Kreis"
		6440    "[6440] Wetteraukreis"
		6531    "[6531] Gießen"
		6532    "[6532] Lahn-Dill-Kreis"
		6533    "[6533] Limburg-Weilburg"
		6534    "[6534] Marburg-Biedenkopf"
		6535    "[6535] Vogelsbergkreis"
		6611    "[6611] Kassel"
		6631    "[6631] Fulda"
		6632    "[6632] Hersfeld-Rotenburg"
		6633    "[6633] Kassel"
		6634    "[6634] Schwalm-Eder-Kreis"
		6635    "[6635] Waldeck-Frankenberg"
		6636    "[6636] Werra-Meißner-Kreis"
		7111    "[7111] Koblenz"
		7131    "[7131] Ahrweiler"
		7132    "[7132] Altenkirchen (Westerwald)"
		7133    "[7133] Bad Kreuznach"
		7134    "[7134] Birkenfeld"
		7135    "[7135] Cochem-Zell"
		7137    "[7137] Mayen-Koblenz"
		7138    "[7138] Neuwied"
		7140    "[7140] Rhein-Hunsrück-Kreis"
		7141    "[7141] Rhein-Lahn-Kreis"
		7143    "[7143] Westerwaldkreis"
		7211    "[7211] Trier"
		7231    "[7231] Bernkastel-Wittlich"
		7232    "[7232] Eifelkreis Bitburg-Prüm"
		7233    "[7233] Vulkaneifel"
		7235    "[7235] Trier-Saarburg"
		7311    "[7311] Frankenthal (Pfalz)"
		7312    "[7312] Kaiserslautern"
		7313    "[7313] Landau in der Pfalz"
		7314    "[7314] Ludwigshafen am Rhein"
		7315    "[7315] Mainz"
		7316    "[7316] Neustadt an der Weinstraße"
		7317    "[7317] Pirmasens"
		7318    "[7318] Speyer"
		7319    "[7319] Worms"
		7320    "[7320] Zweibrücken"
		7331    "[7331] Alzey-Worms"
		7332    "[7332] Bad Dürkheim"
		7333    "[7333] Donnersbergkreis"
		7334    "[7334] Germersheim"
		7335    "[7335] Kaiserslautern"
		7336    "[7336] Kusel"
		7339    "[7339] Mainz-Bingen"
		7340    "[7340] Südwestpfalz"
		8111    "[8111] Stuttgart"
		8115    "[8115] Böblingen"
		8116    "[8116] Esslingen"
		8117    "[8117] Göppingen"
		8118    "[8118] Ludwigsburg"
		8119    "[8119] Rems-Murr-Kreis"
		8121    "[8121] Heilbronn"
		8125    "[8125] Heilbronn"
		8126    "[8126] Hohenlohekreis"
		8127    "[8127] Schwäbisch Hall"
		8128    "[8128] Main-Tauber-Kreis"
		8135    "[8135] Heidenheim"
		8136    "[8136] Ostalbkreis"
		8212    "[8212] Karlsruhe"
		8215    "[8215] Karlsruhe"
		8216    "[8216] Rastatt"
		8221    "[8221] Heidelberg"
		8222    "[8222] Mannheim"
		8225    "[8225] Neckar-Odenwald-Kreis"
		8226    "[8226] Rhein-Neckar-Kreis"
		8231    "[8231] Pforzheim"
		8235    "[8235] Calw"
		8236    "[8236] Enzkreis"
		8237    "[8237] Freudenstadt"
		8311    "[8311] Freiburg im Breisgau"
		8315    "[8315] Breisgau-Hochschwarzwald"
		8316    "[8316] Emmendingen"
		8317    "[8317] Ortenaukreis"
		8325    "[8325] Rottweil"
		8326    "[8326] Schwarzwald-Baar-Kreis"
		8327    "[8327] Tuttlingen"
		8335    "[8335] Konstanz"
		8336    "[8336] Lörrach"
		8337    "[8337] Waldshut"
		8415    "[8415] Reutlingen"
		8416    "[8416] Tübingen"
		8417    "[8417] Zollernalbkreis"
		8421    "[8421] Ulm"
		8425    "[8425] Alb-Donau-Kreis"
		8426    "[8426] Biberach"
		8435    "[8435] Bodenseekreis"
		8436    "[8436] Ravensburg"
		8437    "[8437] Sigmaringen"
		9161    "[9161] Ingolstadt"
		9162    "[9162] München"
		9163    "[9163] Rosenheim"
		9171    "[9171] Altötting"
		9172    "[9172] Berchtesgadener Land"
		9173    "[9173] Bad Tölz-Wolfratshausen"
		9174    "[9174] Dachau"
		9175    "[9175] Ebersberg"
		9176    "[9176] Eichstätt"
		9177    "[9177] Erding"
		9178    "[9178] Freising"
		9179    "[9179] Fürstenfeldbruck"
		9180    "[9180] Garmisch-Partenkirchen"
		9181    "[9181] Landsberg am Lech"
		9182    "[9182] Miesbach"
		9183    "[9183] Mühldorf a.Inn"
		9185    "[9185] Neuburg-Schrobenhausen"
		9186    "[9186] Pfaffenhofen a.d.Ilm"
		9188    "[9188] Starnberg"
		9189    "[9189] Traunstein"
		9190    "[9190] Weilheim-Schongau"
		9261    "[9261] Landshut"
		9262    "[9262] Passau"
		9263    "[9263] Straubing"
		9271    "[9271] Deggendorf"
		9272    "[9272] Freyung-Grafenau"
		9273    "[9273] Kelheim"
		9274    "[9274] Landshut"
		9275    "[9275] Passau"
		9276    "[9276] Regen"
		9277    "[9277] Rottal-Inn"
		9279    "[9279] Dingolfing-Landau"
		9361    "[9361] Amberg"
		9362    "[9362] Regensburg"
		9363    "[9363] Weiden i.d.OPf."
		9371    "[9371] Amberg-Sulzbach"
		9372    "[9372] Cham"
		9373    "[9373] Neumarkt i.d.OPf."
		9374    "[9374] Neustadt a.d.Waldnaab"
		9376    "[9376] Schwandorf"
		9377    "[9377] Tirschenreuth"
		9461    "[9461] Bamberg"
		9462    "[9462] Bayreuth"
		9463    "[9463] Coburg"
		9464    "[9464] Hof"
		9472    "[9472] Bayreuth"
		9473    "[9473] Coburg"
		9474    "[9474] Forchheim"
		9476    "[9476] Kronach"
		9477    "[9477] Kulmbach"
		9478    "[9478] Lichtenfels"
		9479    "[9479] Wunsiedel i.Fichtelgebirge"
		9561    "[9561] Ansbach"
		9562    "[9562] Erlangen"
		9563    "[9563] Fürth"
		9564    "[9564] Nürnberg"
		9565    "[9565] Schwabach"
		9571    "[9571] Ansbach"
		9572    "[9572] Erlangen-Höchstadt"
		9573    "[9573] Fürth"
		9574    "[9574] Nürnberger Land"
		9575    "[9575] Neustadt a.d.Aisch-Bad Windsheim"
		9576    "[9576] Roth"
		9577    "[9577] Weißenburg-Gunzenhausen"
		9661    "[9661] Aschaffenburg"
		9662    "[9662] Schweinfurt"
		9663    "[9663] Würzburg"
		9671    "[9671] Aschaffenburg"
		9672    "[9672] Bad Kissingen"
		9673    "[9673] Rhön-Grabfeld"
		9674    "[9674] Haßberge"
		9675    "[9675] Kitzingen"
		9676    "[9676] Miltenberg"
		9677    "[9677] Main-Spessart"
		9678    "[9678] Schweinfurt"
		9761    "[9761] Augsburg"
		9762    "[9762] Kaufbeuren"
		9763    "[9763] Kempten (Allgäu)"
		9764    "[9764] Memmingen"
		9771    "[9771] Aichach-Friedberg"
		9772    "[9772] Augsburg"
		9773    "[9773] Dillingen a.d.Donau"
		9774    "[9774] Günzburg"
		9775    "[9775] Neu-Ulm"
		9776    "[9776] Lindau (Bodensee)"
		9777    "[9777] Ostallgäu"
		9778    "[9778] Unterallgäu"
		9779    "[9779] Donau-Ries"
		9780    "[9780] Oberallgäu"
		10041    "[10041] Regionalverband Saarbrücken"
		10042    "[10042] Merzig-Wadern"
		10043    "[10043] Neunkirchen"
		10044    "[10044] Saarlouis"
		10045    "[10045] Saarpfalz-Kreis"
		10046    "[10046] St. Wendel"
		11000    "[11000] Berlin"
		12051    "[12051] Brandenburg an der Havel"
		12052    "[12052] Cottbus"
		12053    "[12053] Frankfurt (Oder)"
		12054    "[12054] Potsdam"
		12060    "[12060] Barnim"
		12061    "[12061] Dahme-Spreewald"
		12062    "[12062] Elbe-Elster"
		12063    "[12063] Havelland"
		12064    "[12064] Märkisch-Oderland"
		12065    "[12065] Oberhavel"
		12066    "[12066] Oberspreewald-Lausitz"
		12067    "[12067] Oder-Spree"
		12068    "[12068] Ostprignitz-Ruppin"
		12069    "[12069] Potsdam-Mittelmark"
		12070    "[12070] Prignitz"
		12071    "[12071] Spree-Neiße"
		12072    "[12072] Teltow-Fläming"
		12073    "[12073] Uckermark"
		13003    "[13003] Rostock"
		13004    "[13004] Schwerin"
		13071    "[13071] Mecklenburgische Seenplatte"
		13072    "[13072] Rostock"
		13073    "[13073] Vorpommern-Rügen"
		13074    "[13074] Nordwestmecklenburg"
		13075    "[13075] Vorpommern-Greifswald"
		13076    "[13076] Ludwigslust-Parchim"
		14511    "[14511] Chemnitz"
		14521    "[14521] Erzgebirgskreis"
		14522    "[14522] Mittelsachsen"
		14523    "[14523] Vogtlandkreis"
		14524    "[14524] Zwickau"
		14612    "[14612] Dresden"
		14625    "[14625] Bautzen"
		14626    "[14626] Görlitz"
		14627    "[14627] Meißen"
		14628    "[14628] Sächsische Schweiz-Osterzgebirge"
		14713    "[14713] Leipzig"
		14729    "[14729] Leipzig"
		14730    "[14730] Nordsachsen"
		15001    "[15001] Dessau-Roßlau"
		15002    "[15002] Halle (Saale)"
		15003    "[15003] Magdeburg"
		15081    "[15081] Altmarkkreis Salzwedel"
		15082    "[15082] Anhalt-Bitterfeld"
		15083    "[15083] Börde"
		15084    "[15084] Burgenlandkreis"
		15085    "[15085] Harz"
		15086    "[15086] Jerichower Land"
		15087    "[15087] Mansfeld-Südharz"
		15088    "[15088] Saalekreis"
		15089    "[15089] Salzlandkreis"
		15090    "[15090] Stendal"
		15091    "[15091] Wittenberg"
		16051    "[16051] Erfurt"
		16052    "[16052] Gera"
		16053    "[16053] Jena"
		16054    "[16054] Suhl"
		16055    "[16055] Weimar"
		16061    "[16061] Eichsfeld"
		16062    "[16062] Nordhausen"
		16063    "[16063] Wartburgkreis"
		16064    "[16064] Unstrut-Hainich-Kreis"
		16065    "[16065] Kyffhäuserkreis"
		16066    "[16066] Schmalkalden-Meiningen"
		16067    "[16067] Gotha"
		16068    "[16068] Sömmerda"
		16069    "[16069] Hildburghausen"
		16070    "[16070] Ilm-Kreis"
		16071    "[16071] Weimarer Land"
		16072    "[16072] Sonneberg"
		16073    "[16073] Saalfeld-Rudolstadt"
		16074    "[16074] Saale-Holzland-Kreis"
		16075    "[16075] Saale-Orla-Kreis"
		16076    "[16076] Greiz"
		16077    "[16077] Altenburger Land",
		modify
	;
# del cr;
	
	label  define vlab_state    1 	"[01] SH" 2  "[02] HH" 3  "[03] NI" 4  "[04] HB" /// 
								5 	"[05] NW" 6  "[06] HE" 7  "[07] RP" 8  "[08] BW" /// 
								9 	"[09] BY" 10 "[10] SL" 11 "[11] BE" 12 "[12] BB" /// 
								13  "[13] MV" 14 "[14] SN" 15 "[15] ST" 16 "[16] TH", modify
								



	encode beh_type, gen(bkz_type)

	gen byte state = floor(ags/1000)
	
	label values service_ags vlab_ags
	label values ags vlab_ags
	label values state vlab_state

	drop gen lat lon
	
	save  ${data}/bkz_info.dta, replace
