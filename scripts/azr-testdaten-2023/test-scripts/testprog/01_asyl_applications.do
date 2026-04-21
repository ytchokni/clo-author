*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. //*


	*--------------------------------------------------------------------------------
	* Author: Yogam Tchokni
	* Date: Jan 2025
	* This file compiles all asylum applications and there result
	*--------------------------------------------------------------------------------
	cap log close
	
	log using "${log}/01_asyl_applications.log", replace

	*--------------------------------------------------------------------------------
	use  ${orig}/19_AS_Asyl, clear
	
	* For debugging
	merge m:1 id using  ${data}/numerical_ids, nogen keep(1 3)
	order id_num
	
	* Start with 831k individuals
	unique id
	
	* Set as missing as these codes are Behoerdenname unbekannt
	replace zas_mb = . if inlist(zas_mb,80105,222200)
	*--------------------------------------------------------------------------------

	tostring as_ed, gen(date)
	gen t = date(date,"YMD")

	*--------------------------------------------------------------------------------
	* Date of Application (Only use first applications)
	*--------------------------------------------------------------------------------
	
	* Only keep individuals that did not apply outside of Germany
	
	egen outside_deu = max(cond(inlist(as_stat,14,15),1,0)), by(id)
	unique id  if outside_deu == 1
	drop if outside_deu
	
	
	* Only keep first applications 
	* These have the pattern
	* Entries: (1) Asylgesuch gestellt / uebernahme von Dublinstaat (2) Asylantrag gestellt (3) ...
	* Entries: (1) Asylantrag gestellt (2) ..

	bysort id (as_ed): gen n_entry = _n
	
	gen invalid_pre_app = !inlist(as_stat,25,18)  // Asylgesuch or Received from Dublin
	gen application = as_stat == 1
	sort id as_ed
	bysort id (as_ed): gen sum_invalid = sum(invalid_pre_app)
	
	
	* Check that before 1. Antrag gestellt there werent any invalid values
	egen valid = max(cond(sum_invalid == 1 & as_stat == 1 & as_ed  > 0 ,1,0)), by(id)
	
	
	* Some applications have missing time stamps, drop these
	egen t_min = min(t), by(id)
	
	unique id if t_min < 0
	drop if t_min < 0
	
	keep if valid == 1
	
	* Down to 592k individuals with valid first application info
	unique id 
	
	* Keep only results from first application
	gen dec_asyl = as_stat == 6
	gen dec_fluc = as_stat == 13
	gen dec_subs = as_stat == 21
	gen dec_reje = inlist(as_stat,7,34,35,46)
	
	
	gen dublin     = inlist(as_stat,17,24,44,45 )
	gen dropout    = inlist(as_stat, 10,11,23,36,37,47)
	
	egen completed = rowtotal(dec* dublin dropout)
	
	* Delete subsequent info after first result is entered
	egen stop = min(cond(completed == 1,t,.)), by(id)
	
	drop if t > stop  
	
	preserve		  
	* Keep entry of application and use 1. Antrag gestellt
	keep if as_stat == 1 
	unique id
	
	* Only keep applications applied to at bamf
	keep if inrange(zas_mb,90000,99999)
	
	* 523k individuals that applied at bamf 
	unique id
	
	gen t_app = t
	clonevar  b_app = zas_mb 
	clonevar  b_app_state = as_mb_bl 	
	
	label values b_app vlab_zas_mb
	label values b_app_state vlab_as_mb_bl
	
	// Remove duplicates but should be 0
	sort id as_ed 
	duplicates drop id, force

	tempfile applications
	save `applications'
	restore
	
	* Some applications dont have results and start immediately with the new one
	gen new_app = inlist(as_stat,4,8,9,19,20,28,29,30)
		
	
	unique id if new_app
	
	egen no_info = max(new_app), by(id)
	
	* Applications where there is no info on how the first application ended
	* are dropped
	drop if no_info  == 1
	drop no_info new_app
	

	* 567k Completed, 4k Dublin, 60k dropout"
	gen status = .
	replace status = 1 if dec_asyl == 1
	replace status = 2 if dec_fluc == 1
	replace status = 3 if dec_subs == 1
	replace status = 5 if dec_reje == 1
	replace status = 6 if dublin == 1
	replace status = 7 if dropout == 1 
	
	keep id_num id t as_stat status zas_mb as_mb_bl as_stat
	
	egen last_t =  max(t), by(id)
	keep if last_t == t
	
		
	* Use hierarchy to decide what final decision was
	egen last_status = max(status), by(id)
	
	keep if last_status == status 
	
	* only keep entries by bamf
	gen bamf = inrange(zas_mb,90000,99999)
	
	unique id
	
	keep if bamf == 1
	
	sort id as_stat
	
	* take zugestellt rather than unanfechtbar
	
	gen zugestellt = inlist(as_stat,44,46)
	
	duplicates tag id, gen(dup)
	
	keep if dup == 0 | (dup == 1 & zugestellt == 1)
	
	keep id_num id as_stat as_mb_bl zas_mb t last_status
	
	bysort id: gen n = _n

	assert n == 1
	drop n
	
	*--------------------------------------------------------------------------------
	* Date of decision
	*--------------------------------------------------------------------------------


	gen dec_acce = inlist(last_status,1,2,3)
	gen dec_fluc = inlist(last_status,1,2)
	gen dec_subs = last_status==3
	gen dec_reje = last_status==5
	
	
	gen decided = inlist(last_status,1,2,3,4,5)
	gen aborted = inlist(last_status,6,7)
	
	replace last_status = 8 if missing(last_status)
	
	rename last_status dec_status 
	
	label define vlab_dec_status   1 "[1] Refugee following AsylG"2 "[2] Refugee following GFK" ///
								   3 "[3] Subsidiary" 5 "[5] Rejected" ///
								   4 "[4] Deportation-ban"  6 "[6] Dublin" 7 "[7] Cancelled" ///
								   8 "[8] Pending", modify
	
	label values dec_status vlab_dec_status
	
	* Time of decision
	gen t_dec = t if decided == 1

	* BAMF Office identifier
	clonevar  b_dec = zas_mb if decided == 1
	clonevar  b_dec_state = as_mb_bl if decided == 1
	
	label values b_dec vlab_zas_mb
	label values b_dec_state vlab_as_mb_bl
	
	tempfile decisions
	save `decisions'
	
	*--------------------------------------------------------------------------------
	* Abschiebungsverbot
	*--------------------------------------------------------------------------------
	
	use ${orig}/4_ANE_Aufenthalts_und_Niederlassungserlaubnis.dta, clear
	
	keep if ane_titel == 2028
	
	tostring ane_ed, gen(date)
	gen t_verbot = date(date,"YMD")
	gen verbot = 1
	
	bysort id (date): gen n = _n
	keep if n == 1
	keep id t_verbot verbot

	
	tempfile verbot
	save `verbot'

	
	*--------------------------------------------------------------------------------
	* Save Dataset
	*--------------------------------------------------------------------------------
	
	* Base dataset P
	use ${orig}/1_P_Personendaten, clear

	
	* Merge Asylum status
	merge 1:1 id using `applications', keep(3) nogen keepus(t_app b_app*)
	merge 1:1 id using `decisions', keep(1 3) nogen keepus(t_dec b_dec* dec* aborted)
	
	merge 1:1 id using `verbot', keep(1 3) nogen keepus(t_verbot verbot)
	
	* If within 2 quarter of decision, assign it as that decision
	gen dec_verb = dec_reje == 1 & abs(t_verbot - t_dec) < 180
	replace dec_status = 4 if dec_verb == 1
	replace dec_acce = 1 if dec_verb == 1

	
	format t_* %td
	
	
	tab dec_status
	
	save  ${data}/01_asyl_applications, replace
	
	* Sanity Checks
	 gen duration = t_dec - t_app
	 sum duration,d
	 
	count if duration == 0
	 
	log close