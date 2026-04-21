********************************************************************************
* Panel Data Temporal Aggregation (Sparse Data Version)
* Converts sparse daily crime panel to quarterly, monthly, or weekly frequency
* Note: Input data only contains rows where crimes > 0
********************************************************************************

clear all
set more off

********************************************************************************
* USER SETTINGS
********************************************************************************

global IN   "C:\Users\ytchokni\OneDrive - DIW Berlin\Projekte\bamf\04_dta\treatment_data\bamf_treatment\"
global OUT  "C:\Users\ytchokni\OneDrive - DIW Berlin\Projekte\bamf\02_prog\simulation\data\"

* Choose aggregation level: "quarterly", "monthly", or "weekly"
local aggregation "monthly"  // Change this to "monthly" or "weekly" as needed

* Input file names (adjust if different)
local crime_vars arson_25km heavy_arson_25km protesters_25km total_readership_25km n_nonregional_newspapers_25km

********************************************************************************
* LOOP THROUGH EACH CRIME FILE
********************************************************************************

	
    * Import the sparse daily panel data
    import delimited "${IN}\bamf_treatment.csv", clear
    
	
    * Convert date string to Stata date
    gen date_stata = date(date, "YMD")
    format date_stata %td
    drop date
    rename date_stata date
    
    * Label variables
    label var bkz "Station Code"
    label var date "Date"
    
    * Display input data info
    qui count
    di as text "Input observations (days with crimes > 0): " r(N)
    qui distinct bkz
    di as text "Number of unique stations: " r(ndistinct)
    qui distinct date
    di as text "Number of unique dates: " r(ndistinct)
    
    ********************************************************************************
    * CREATE TIME PERIOD VARIABLES
    ********************************************************************************
    
    * Year for reference
    gen year = year(date)
    label var year "Year"
    
    * Quarterly (create integer quarter 1-4)
    gen quarter_temp = qofd(date)
    gen quarter = quarter(dofq(quarter_temp))
    drop quarter_temp
    label var quarter "Quarter (1-4)"
    
    * Monthly (create integer month 1-12)
    gen month = month(date)
    label var month "Month (1-12)"
    
    * Weekly (create integer week 1-53)
    gen week = week(date)
    label var week "Week (1-53)"
    
    * Create time variable for panel (still using Stata format for xtset)
    if "`aggregation'" == "quarterly" {
        gen time_panel = qofd(date)
        format time_panel %tq
    }
    else if "`aggregation'" == "monthly" {
        gen time_panel = mofd(date)
        format time_panel %tm
    }
    else if "`aggregation'" == "weekly" {
        gen time_panel = wofd(date)
        format time_panel %tw
    }
    
    ********************************************************************************
    * AGGREGATE TO CHOSEN TIME PERIOD
    ********************************************************************************
    
    if "`aggregation'" == "quarterly" {
        local timevar "quarter"
        local groupvars "year quarter"
        local suffix "_quarterly"
    }
    else if "`aggregation'" == "monthly" {
        local timevar "month"
        local groupvars "year month"
        local suffix "_monthly"
    }
    else if "`aggregation'" == "weekly" {
        local timevar "week"
        local groupvars "year week"
        local suffix "_weekly"
    }
    else {
        di as error "Invalid aggregation level. Choose quarterly, monthly, or weekly"
        exit
    }
       
    
    * Collapse to the specified time period, summing crime counts
    collapse (sum) `crime_vars' (min) date_first=date (max) date_last=date ///
        (count) n_days=date, by(bkz time_panel `groupvars')
    
    * Label aggregated variables
    foreach var of local crime_vars {
        label var `var' "`var' (sum over period)"
    }
    
    * Rename time variable to 'time' for panel structure
    rename time_panel time
    label var time "Time period (`aggregation')"
    
	
	
    ********************************************************************************
    * FILTER: KEEP ONLY PERIODS WITH CRIMES
    ********************************************************************************
    
    * Calculate total crimes across all distance thresholds
    egen total_crimes = rowtotal(`crime_vars')
    
    * Keep only station-periods with at least one crime (matching Python logic)
    keep if total_crimes > 0
    drop total_crimes
    
    di as text _n "After aggregation (periods with crimes > 0): " _N
    
    ********************************************************************************
    * DECLARE PANEL STRUCTURE
    ********************************************************************************
    
    * Set as panel data (bkz is already numeric)
    xtset bkz time
    
    * Display panel summary
    di as text _n "Panel structure (sparse - only periods with crimes):"
    xtdescribe, patterns(20)
    
    ********************************************************************************
    * SUMMARY STATISTICS
    ********************************************************************************
    
    di as text _n "Summary statistics:"
    summarize `crime_vars', detail
    
    di as text _n "Days per period statistics:"
    summarize n_days, detail
    
    ********************************************************************************
    * CREATE BALANCED PANEL 
    ********************************************************************************
    
    di as text _n "Creating balanced panel (filling missing periods with zeros)..."
    
    
    * Save the sparse data temporarily
    tempfile sparse_data
    save `sparse_data', replace
    
    * Get full range of time periods and all unique stations
    qui sum time
    local min_time = r(min)
    local max_time = r(max)
    qui levelsof bkz, local(stations) clean
    
    * Create complete time series
    clear
    local n_periods = `max_time' - `min_time' + 1
    set obs `n_periods'
    gen time = `min_time' + _n - 1
    tempfile all_times
    save `all_times', replace
	
    * Create complete station list
    clear
    local n_stations : word count `stations'
    set obs `n_stations'
    gen bkz = .
    local i = 1
    foreach station of local stations {
        replace bkz = `station' in `i'
        local i = `i' + 1
    }
    
    * Cross join stations with all time periods
    cross using `all_times'
    
    * Sort before merge
    sort bkz time
    
    * Merge with actual crime data
    merge 1:1 bkz time using `sparse_data', nogen keep(master match) ///
        keepusing(`crime_vars' date_first date_last n_days `groupvars')
    
    * Fill missing crime counts with zeros (for periods without events)
    foreach var of local crime_vars {
        replace `var' = 0 if missing(`var')
    }
    replace n_days = 0 if missing(n_days)
    
    * Re-set panel
    xtset bkz time
    
	
	
	********************************************************************************
    * FILL MISSING YEAR/MONTH/QUARTER/WEEK VALUES
    ********************************************************************************
    
    * For balanced panel, fill in year and period values for rows that were added
    * Extract from time variable
    if "`aggregation'" == "quarterly" {
        replace year = yofd(dofq(time)) if missing(year)
        replace quarter = quarter(dofq(time)) if missing(quarter)
        order bkz time year quarter
    }
    else if "`aggregation'" == "monthly" {
        replace year = yofd(dofm(time)) if missing(year)
        replace month = month(dofm(time)) if missing(month)
        order bkz time year month
    }
    else if "`aggregation'" == "weekly" {
        replace year = yofd(dofw(time)) if missing(year)
        replace week = week(dofw(time)) if missing(week)
        order bkz time year week
    }
	

    * Display balanced panel info
    di as text _n "Balanced panel structure:"
    xtdescribe, patterns(10)
    
	
	drop n_days date_*
	
    * Save balanced panel
    save "${OUT}/`file'`suffix'_balanced.dta", replace
    di as result "Saved balanced panel: `file'`suffix'_balanced.dta"


********************************************************************************
* END OF DO-FILE
********************************************************************************