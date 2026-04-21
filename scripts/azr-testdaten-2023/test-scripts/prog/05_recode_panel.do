*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. \\*


	********************************************************************************
	* Create Application Status Panel
	* Expands each application into monthly observations from app to decision
	********************************************************************************
	
	cap log close
	log using "${log}/05_recode_panel.log", replace

	global outcome dec_acce
	global treat_unit b_app
	global controls p_staat1 nation p_geschl p_famst birthy age_app under18 b_app* b_dec* k_app*
	global subsamples s_* high_* low_* regular_s regular_w  same_county regions 
	********************************************************************************
	* LOAD AND PREPARE DATA
	********************************************************************************
	
	foreach treatment in arson_10km arson_25km arson_50km arson_cty {
	
	use "${data}\03_main_sample.dta", clear
	
	
	keep if inrange(yr_app,2015,2018)
	* Extract year-month for application and final decision
	

	replace bkz = $treat_unit
	
	format ym_app ym_dec %tm
	
	sort id
	* Keep essentials
	keep id bkz ym_app ym_dec dec_status $controls $subsamples

	********************************************************************************
	* EXPAND TO MONTHLY PANEL
	********************************************************************************

	* Calculate number of months from application to decision
	* Expand to create one row per month
	expand 12

	* Create month counter within each application
	bysort id: gen month_num = _n - 1

	* Create year-month for each observation
	gen year_month = ym_app + month_num
	format year_month %tm

	* Extract year and month
	gen year = yofd(dofm(year_month))
	gen month = month(dofm(year_month))

	* Set status: 0 (Processing) until final month, then final status
	gen status = 0
	replace status = dec_status if year_month >= ym_dec
	
	label copy vlab_dec_status vlab_status
	label define vlab_status 0 "[0] Processing", add
	label values status vlab_status
	

	* Set Decision Time
	gen  dec_period = year_month == ym_dec
	egen dec_time = min(cond(dec_period == 1, year_month, .)), by(id)

	gen duration = ym_dec - ym_app

	gen time_since_app = year_month - ym_app

	* Create outcome variable: binary approval (0=Rejected/Processing, 1=Accepted)
	gen dec_fluc = status == 1 | status == 2
	gen dec_subs = status == 3
	gen dec_verb = status == 4
	gen dec_reje = status == 5
	gen dec_acce = inlist(status,1,2,3,4)

	* Create time variable (Stata monthly format)
	gen time = ym(year, month)
	format time %tm
	label var time "Time period (monthly)"

	********************************************************************************
	* FINALIZE PANEL
	********************************************************************************
	order id bkz year month duration status time_since_app dec_acce dec_fluc dec_subs dec_verb dec_reje $controls $subsamples
	sort id year month



	********************************************************************************
	* IDENTIFY ARSON EVENTS AND CREATE t_treat
	********************************************************************************
	
	preserve
	use "${data}/ags_treatment_monthly_balanced.dta", clear

	
	di "Get AGS Treatment Data"
	* Identify treatment events
	gen event = `treatment'
	
	* Find first event for each station
	egen t_treat = min(cond(event > 0 & !missing(event), time,.)), by(ags)
	
	
	
	* Use heavy arson as more intense arson event
	if "`treatment'" == "arson_25km"{
		replace heavy_arson_25km = heavy_arson_25km > 0
		egen treat_int = min(cond(event > 0 & !missing(event), heavy_arson_25km,.)), by(ags)
	}
	else{
		egen treat_int = min(cond(event > 0 & !missing(event), event,.)), by(ags)
	}

	* For never-treated stations, set t_treat = 0
	replace t_treat = 0 if missing(t_treat)
	format t_treat %tm

	* Keep one row per station with treatment timing
	keep ags t_treat treat_int
	duplicates drop

	* Label t_treat
	label var t_treat "First treatment period (0 = never treated)"

	tempfile ags_treatment_timing
	save `ags_treatment_timing', replace
	restore
	

	di "Get BKZ Treatment Data"

	preserve
	use "${data}/bkz_treatment_monthly_balanced.dta", clear

	
	* Identify treatment events
	gen event = `treatment'
	
	egen t_treat = min(cond(event > 0 & !missing(event), time,.)), by(bkz)

	* Use heavy arson as more intense arson event
	if "`treatment'" == "arson_25km"{
		replace heavy_arson_25km = heavy_arson_25km > 0 
		egen treat_int = min(cond(event > 0 & !missing(event), heavy_arson_25km,.)), by(bkz)
	}
	else{
		egen treat_int = min(cond(event > 0 & !missing(event), event,.)), by(bkz)
	}


	* For never-treated stations, set t_treat = 0
	replace t_treat = 0 if missing(t_treat)
	format t_treat %tm

	* Keep one row per station with treatment timing
	keep bkz t_treat treat_int
	duplicates drop

	* Label t_treat
	label var t_treat "First treatment period (0 = never treated)"

	tempfile bkz_treatment_timing
	save `bkz_treatment_timing', replace
	restore
	
	
	gen ags = k_app_ags
	* Merge treatment timing (t_treat)
	merge m:1 ags using `ags_treatment_timing', nogen	
	
	rename (t_treat treat_int) (k_t_treat k_treat_int)

	drop ags
	
	* Merge treatment timing (t_treat)
	merge m:1 bkz using `bkz_treatment_timing', nogen


	********************************************************************************
	* CREATE EVENT-TIME INDICATOR
	********************************************************************************
	gen k_event_time = time - k_t_treat if k_t_treat > 0
	gen event_time = time - t_treat if t_treat > 0
	
	gen nevertreat = missing(event_time) 

	label var event_time "Relative time to treatment"
	label var nevertreat "Application bkz is never treated"

	********************************************************************************
	* CREATE CSDID-REQUIRED VARIABLES
	********************************************************************************
	
	merge m:1 id using  ${data}\numerical_ids, nogen keep(1 3)
	order id_num
	
	* Order variables for clarity
	order id_num bkz time year month t_treat treat_int status
	
	* ivar: Panel identifier (application ID)
	label var id_num "Application ID (panel identifier)"
	
	********************************************************************************
	* VERIFY CSDID REQUIREMENTS
	********************************************************************************

	* Check 1: Panel structure
	di as text _n "Panel structure:"
	xtset id_num time
	*xtdescribe, patterns(10)

	* Check 2: Treatment timing distribution
	di as text _n "Treatment cohorts (t_treat):"
	tab t_treat, missing

	* Check 3: Time periods
	di as text _n "Time periods:"
	sum time, detail

	* Check 4: Balance by treatment status
	di as text _n "Observations by treatment status:"
	gen treated = (t_treat > 0)
	tab treated

	* Check 5: Pre-treatment periods for each cohort
	di as text _n "Checking pre-treatment data availability:"
	levelsof t_treat if t_treat > 0, local(cohorts)
	foreach g of local cohorts {
		qui count if t_treat == `g' & time < `g'
		if r(N) > 0 {
			di as text "  Cohort `g': ✓ Has pre-treatment data"
		}
		else {
			di as error "  Cohort `g': ✗ WARNING - No pre-treatment data!"
		}
	}
	

	*PRELIMINARY FIX CHECK IF TRUE!
	replace  t_treat = 0 if missing(t_treat)	

	********************************************************************************
	* SAVE CSDID-READY DATASET
	********************************************************************************

	save "${data}/05_application_panel_`treatment'.dta", replace
}

log close