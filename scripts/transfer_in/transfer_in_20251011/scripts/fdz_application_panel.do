	********************************************************************************
	* Create Application Status Panel
	* Expands each application into monthly observations from app to decision
	********************************************************************************

	global threshold arson_25km

	********************************************************************************
	* LOAD AND PREPARE DATA
	********************************************************************************

	use "${IN}synthetic_bamf_applications.dta", clear

	* Extract year-month for application and final decision
	gen app_year = year(app_date)
	gen app_month = month(app_date)
	gen app_ym = ym(app_year, app_month)

	gen final_year = year(final_date)
	gen final_month = month(final_date)
	gen final_ym = ym(final_year, final_month)

	* Create status variable (1=Rejected, 2=Accepted)
	gen final_status = 1 + final_decision
	label define status_lbl 0 "Processing" 1 "Rejected" 2 "Accepted"
	label values final_status status_lbl

	format app_ym final_ym %tm

	sort id

	* Keep essentials
	keep id nation bkz app_ym final_ym final_status

	********************************************************************************
	* EXPAND TO MONTHLY PANEL
	********************************************************************************

	* Calculate number of months from application to decision
	* Expand to create one row per month
	expand 24

	* Create month counter within each application
	bysort id: gen month_num = _n - 1

	* Create year-month for each observation
	gen year_month = app_ym + month_num
	format year_month %tm

	* Extract year and month
	gen year = yofd(dofm(year_month))
	gen month = month(dofm(year_month))

	* Set status: 0 (Processing) until final month, then final status
	gen status = 0
	replace status = final_status if year_month >= final_ym
	label values status status_lbl

	* Set Decision Time
	gen dec_period = year_month == final_ym

	gen duration = final_ym - app_ym

	gen time_since_app = year_month - app_ym


	********************************************************************************
	* FINALIZE PANEL
	********************************************************************************
	keep  id bkz year month duration final_status status dec_period nation time_since_app
	* Order and sort
	order id bkz year month duration final_status status dec_period
	sort id year month



	********************************************************************************
	* IDENTIFY ARSON EVENTS AND CREATE t_treat
	********************************************************************************
	preserve
	use "${IN}bkz_arson_radius_monthly_balanced.dta", clear

	* Identify high arson events
	gen event = $threshold

	* Find first event for each station
	egen t_treat = min(cond(event == 1, time,.)), by(bkz)

	* For never-treated stations, set t_treat = 0
	replace t_treat = 0 if missing(t_treat)
	format t_treat %tm

	* Keep one row per station with treatment timing
	keep bkz t_treat
	duplicates drop

	* Label t_treat
	label var t_treat "First treatment period (0 = never treated)"

	tempfile treatment_timing
	save `treatment_timing', replace
	restore



	* Create time variable (Stata monthly format)
	gen time = ym(year, month)
	format time %tm
	label var time "Time period (monthly)"

	* Merge treatment timing (t_treat)
	merge m:1 bkz using `treatment_timing', nogen

	* Create outcome variable: binary approval (0=Rejected/Processing, 1=Accepted)
	gen approved = (status == 2)
	label var approved "Application approved (1=Yes, 0=No)"

	* Keep only final decisions (status != 0) for clean DiD
	* Uncomment next line if you want to analyze only completed applications
	* keep if status != 0

	********************************************************************************
	* CREATE EVENT-TIME INDICATOR
	********************************************************************************

	gen event_time = time - t_treat if t_treat > 0
	gen nevertreat = missing(t_treat) 

	label var event_time "Relative time to treatment"
	label var nevertreat "Application bkz is never treated"

	********************************************************************************
	* CREATE CSDID-REQUIRED VARIABLES
	********************************************************************************

	* ivar: Panel identifier (application ID)
	label var id "Application ID (panel identifier)"

	* Order variables for clarity
	order id bkz nation time year month t_treat approved status

	********************************************************************************
	* VERIFY CSDID REQUIREMENTS
	********************************************************************************

	* Check 1: Panel structure
	di as text _n "Panel structure:"
	xtset id time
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

	********************************************************************************
	* SAVE CSDID-READY DATASET
	********************************************************************************

	save "${IN}application_panel_csdid.dta", replace

