*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. \\*


	*--------------------------------------------------------------------------------
	* Author: Yogam Tchokni
	* Date: Jan 2025
	* This file compiles all  places of residence
	*--------------------------------------------------------------------------------
	cap log close
	log using "${log}/02_cty_assignment.log", replace

	
	use "${orig}/3_M_Meldestatus", clear
	tostring m_ed, gen(date_str)
	gen t_mel = date(date_str,"YMD")
	drop date_str
	
	replace zm_mb = . if inlist(zm_mb,80105,222200) // Set as missing as these codes are Behoerdenname unbekannt
	
	merge m:1 id using  ${data}\01_asyl_applications.dta, keep(3) nogen keepus(b_app b_dec t_app t_dec dec_status)

	* Drop moves after decision
	drop  if t_mel > t_dec
	drop if !inlist(m_stat,1,2)
	duplicates drop

	* Drop consecutive duplicate records
	bysort id (m_ed): gen dupli = (m_stat[_n] == m_stat[_n - 1]) &  (zm_mb[_n] == zm_mb[_n - 1])
	drop if dupli == 1

	* Save first location / einreise
	gen k_einreise = zm_mb if m_stat == 1 & zm_mb > 0
	gen t_einreise = t_mel if m_stat == 1
		

	* Save move before/after application
	gen bef_app =  t_mel <= t_app

	* Save move before application
	gen k_move_bef_app = zm_mb if m_stat == 2  & bef_app & zm_mb > 0
	gen t_move_bef_app= t_mel  if m_stat == 2  & bef_app

	* Save move after application
	gen k_move_aft_app = zm_mb if m_stat == 2  & bef_app == 0  & zm_mb > 0
	gen t_move_aft_app = t_mel if m_stat == 2  & bef_app == 0 

	* Count number of moves
	quietly unique zm_mb, by(id bef_app) gen(aux_bef)
	quietly unique zm_mb, by(id) gen(aux_tot)

	replace aux_bef = . if aux_bef == 0

	egen n_moves_bef_app = max(aux_bef), by(id)
	egen n_moves_tot = max(aux_tot), by(id)



	* Keep Einreise, Last before application, first after application
	bysort id bef_app (m_ed): gen keep_last_bef = _n == _N if bef_app == 1
	bysort id bef_app (m_ed): gen keep_firs_aft = _n == 1 if bef_app == 0

	keep if (keep_last_bef == 1) | (keep_firs_aft == 1) | (m_stat == 1)

	collapse (max)  *einreise *move_bef_app *move_aft_app n_* t_app t_dec b_dec b_app, by(id)

	
	label variable k_einreise "County of Einreise"
	label variable t_einreise "Date of Einreise"

	label variable k_move_bef_app "County last move before application"
	label variable k_move_aft_app "County first move after application"

	label variable t_move_bef_app "Date last move before application"
	label variable t_move_aft_app "Date first move after application"

	label variable n_moves_bef "N moves before application"
	label variable n_moves_tot "N moves before decision"
	
	label values k_einreise vlab_zm_mb

	label values k_move_bef_app vlab_zm_mb
	label values k_move_aft_app vlab_zm_mb


	* Assumption-based: Location where person was assigned to
	gen 	k_app = k_move_aft_app  if (t_move_aft_app - t_app) < 90
	replace k_app = k_move_bef_app 	if missing(k_app)
	replace k_app = k_einreise 		if missing(k_app)
	
	label variable k_app "County where individual was assigned"
	label values k_app vlab_zm_mb

	
	
	format t_* %tdDD-NN-CCYY

	save  ${data}\02_cty_assignment.dta, replace



	* Sanity Checks
	gen diff_mov_aft_app =  t_move_aft_app - t_app 
	
	sum diff_mov_aft_app, d
	
	gen sh_temp = ( t_move_aft_app - t_app ) / ( t_dec - t_app )
	gen duration = ( t_dec - t_app )
	
	log close