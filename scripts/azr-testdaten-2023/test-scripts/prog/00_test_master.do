*-----------------------------------------------------------------
* TEST Master — runs all programs against local test data
* This file remaps FDZ paths to local Mac paths
*-----------------------------------------------------------------

version 18
clear all
set maxvar 20000
set emptycells drop
set more off

* LOCAL PATHS (remap from FDZ Windows paths)
local project_root "/Users/yogamtchokni/Dropbox/Apps/Overleaf/jmp-asylum"

global tran "`project_root'/Code/transfer_in/transfer_in_20260113"
global orig "`project_root'/Code/azr-testdaten-2023/data"
global data "`project_root'/Code/logs/next_transfer_out/testdata"
global out  "`project_root'/Code/logs/next_transfer_out/testout"
global prog "`project_root'/Code/logs/next_transfer_out/prog"
global log  "`project_root'/Code/logs/next_transfer_out/testlog"
global test = 1   // Enable test mode (sample 1% for speed)

* Create output directories
cap mkdir "$data"
cap mkdir "$out"
cap mkdir "$log"

* CONFIGURATION SETTINGS
********************************************************************************
global evt_min = -5
global evt_max = 11
global evt_ref -1
global max_dur = 11

global min_year = 2016
global max_year = 2018

global controls  i.p_geschl i.p_famst birthy under18
global main_panel_dataset "${data}/05_application_panel_arson_25km.dta"

* Load utility programs
do "$prog/utils.do"

* ============================================================================
* DATA PREPARATION (Programs 01-05)
* ============================================================================

disp in red "========================================"
disp in red "PROGRAM 01: Asylum Applications"
disp in red "========================================"
cap noisily do "$prog/01_asyl_applications.do"
if _rc != 0 disp in red ">>> 01 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 02: County Assignment"
disp in red "========================================"
cap noisily do "$prog/02_cty_assignment.do"
if _rc != 0 disp in red ">>> 02 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 03: Code Variables"
disp in red "========================================"
cap noisily do "$prog/03_code_variables.do"
if _rc != 0 disp in red ">>> 03 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 04: Recode Treatment"
disp in red "========================================"
cap noisily do "$prog/04_recode_treatment.do"
if _rc != 0 disp in red ">>> 04 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 05: Recode Panel"
disp in red "========================================"
cap noisily do "$prog/05_recode_panel.do"
if _rc != 0 disp in red ">>> 05 FAILED with rc=" _rc

* ============================================================================
* ANALYSIS PROGRAMS (06a onwards)
* Switch log directory to test output
* ============================================================================

disp in red "========================================"
disp in red "PROGRAM 06a: OLS Specification"
disp in red "========================================"
cap noisily do "$prog/06a_ols_specification.do"
if _rc != 0 disp in red ">>> 06a FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 07: News Specification"
disp in red "========================================"
cap noisily do "$prog/07_news_specification.do"
if _rc != 0 disp in red ">>> 07 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 09: Robustness Distances"
disp in red "========================================"
cap noisily do "$prog/09_rob_distances.do"
if _rc != 0 disp in red ">>> 09 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 10: Robustness Timeframe"
disp in red "========================================"
cap noisily do "$prog/10_rob_timeframe.do"
if _rc != 0 disp in red ">>> 10 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 11: Robustness Max Duration"
disp in red "========================================"
cap noisily do "$prog/11_rob_max_duration.do"
if _rc != 0 disp in red ">>> 11 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 12: Residence Treatment"
disp in red "========================================"
cap noisily do "$prog/12_residence_treatment.do"
if _rc != 0 disp in red ">>> 12 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 13: DiD Model"
disp in red "========================================"
cap noisily do "$prog/13_did_model.do"
if _rc != 0 disp in red ">>> 13 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 14: Balancing"
disp in red "========================================"
cap noisily do "$prog/14_balancing.do"
if _rc != 0 disp in red ">>> 14 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 15: Stacking"
disp in red "========================================"
cap noisily do "$prog/15_stacking.do"
if _rc != 0 disp in red ">>> 15 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 16: AfD Controls"
disp in red "========================================"
cap noisily do "$prog/16_afd_controls.do"
if _rc != 0 disp in red ">>> 16 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 17: Wild Bootstrap"
disp in red "========================================"
cap noisily do "$prog/17_wild_bootstrap.do"
if _rc != 0 disp in red ">>> 17 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 18: Placebo Residence"
disp in red "========================================"
cap noisily do "$prog/18_placebo_residence.do"
if _rc != 0 disp in red ">>> 18 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 19: Descriptive Treatment"
disp in red "========================================"
cap noisily do "$prog/19_descriptive_treatment.do"
if _rc != 0 disp in red ">>> 19 FAILED with rc=" _rc

disp in red "========================================"
disp in red "PROGRAM 06: PPML Specification"
disp in red "========================================"
cap noisily do "$prog/06_ppml_specification.do"
if _rc != 0 disp in red ">>> 06 FAILED with rc=" _rc

disp in red "========================================"
disp in red "ALL PROGRAMS COMPLETE"
disp in red "========================================"

cap log close
