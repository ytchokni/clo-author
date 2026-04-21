*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. \\*


	*-----------------------------------------------------------------
	* Master-Datei für Forschungsvorhaben FDZ_9633_2_2024_07
	* Vertragsende: Jan 2025
	* Bearbeitet von: Yogam Tchokni
	*-----------------------------------------------------------------
	
	version 18 // Stata-Version gem. aktuellster Version im BAMF-FDZ
	clear all
	set maxvar 20000
	set emptycells drop
	set more off // Programm soll durchlaufen	
	
	global tran "C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\transfer_Tchokni"
	global orig "C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\orig"
	global data "C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\data"
	global out "C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\out"
	global prog "C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\prog"
	global log "C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\log"
	global test = 0
	
	
	* CONFIGURATION SETTINGS
	********************************************************************************
	global evt_min = -5              		// Minimum event time
	global evt_max = 11              		// Maximum event time  
	global evt_ref -1             			// Reference period (omitted)
	global max_dur = 11            			// Max duration before censoring									
	
	global min_year = 2016					// Min Year in Sample
	global max_year = 2018					// Max Year in Sample
	
	global controls  i.p_geschl i.p_famst birthy under18         
	global main_panel_dataset 	"${data}/05_application_panel_arson_25km.dta"

	

	do ${prog}\utils.do
	
	* do ${prog}\00_attrition.do	

	* This file compiles all asylum applications and there result 
	do ${prog}\01_asyl_applications.do
	
	* This file compiles all  places of residence
	do ${prog}\02_cty_assignment.do
	
	* This file com piles socio demographics and additional info on acceptance rates
	do ${prog}\03_code_variables.do
	
	* This file formats the treatment data
	do ${prog}\04_recode_treatment.do
	
	* This file merges treatment data to AZR data and put data in long format
	do ${prog}\05_recode_panel.do	
	
	* Output the following logs into the transfer directory
	
	
	global log "C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\transfer_Tchokni\20260310_Tchokni_Transfer_out\log"

	* This file runs the main specifications using ppml on different subsamples
	do ${prog}\06a_ols_specification.do
	
	
	* This file uses interactions variables
	do ${prog}\07_news_specification.do
	
	
	* Robustnes Checks
	
	* This file tests different distance thresholds for treatment
	do ${prog}\09_rob_distances.do
	
	* This file tests different sample timeframes
	do ${prog}\10_rob_timeframe.do
	
	* This file tests increasing the cut-off duration
	do ${prog}\11_rob_max_duration.do
	
	* This file tests treatment at residence
	do ${prog}\12_residence_treatment.do
	
	* This file tests treatment in Diff-in-Diff in subsamples
	do ${prog}\13_did_model.do
		
	* This file tests treatment at residence
	do ${prog}\14_balancing.do
		
	* This file tests treatment at residence
	do ${prog}\15_stacking.do
	
	* This file tests treatment at residence
	do ${prog}\06_ppml_specification.do
	
	cap log close
// 	log using "$log/filelist.log", replace
// 	dir $prog/
// 	dir $log/
// 	dir $data/
// 	dir $orig/
// 	log close