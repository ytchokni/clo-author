*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung geprüft. Es wurden keine Änderungen vorgenommen. //*



	*--------------------------------------------------------------------------------
	* Author: Yogam Tchokni
	* Date: Jan 2025
	* This file compiles socio demographics and additional info on acceptance rates
	*--------------------------------------------------------------------------------	
	cap log close
	log using "${log}/03_code_variables.log", replace

	use ${data}/01_asyl_applications.dta, clear
	
	merge m:1 id using  ${data}/numerical_ids, nogen keep(1 3)
	
	* Coding of covariates
	order id_num id p_staat1 p_geschl p_famst p_geb_gr  dec_* t_* b_*  
	
	*---------------------------------------------------------------------------
	* Merge residential information
	*---------------------------------------------------------------------------

	merge 1:m id using ${data}/02_cty_assignment, keep(3) nogen keepus(k_app* k_einreise* t_einreise n_move*)
	
	*---------------------------------------------------------------------------
**# Time variables
	*---------------------------------------------------------------------------
	
	* Year
	gen yr_app = year(t_app)
	gen yr_dec = year(t_dec)

	* Month
	gen mt_app = month(t_app)
	gen mt_dec = month(t_dec)
	
	gen ym_app = ym(yr_app, mt_app)
	gen ym_dec = ym(yr_dec, mt_dec)
	
	* Time until decision
	gen duration = t_dec - t_app
		


	*Create more coarse nationality	

	gen		lrg_nations = inlist(p_staat1,475,423,438,163,439,224,232,273,461,430)

	gen 	nation = floor(p_staat1/100)*100
	replace nation = p_staat1 if lrg_nations == 1
	
	label values nation vlab_p_staat1
	
	gen 	regions = floor(p_staat1/100)*100

	*---------------------------------------------------------------------------
**# FE
	*---------------------------------------------------------------------------

		
	egen fe_cy_ym_dec =   group(ym_dec nation)
	egen fe_st_ym_dec =    group(ym_dec b_app_state)
	egen fe_re_ym_dec =    group(ym_dec k_app)
	egen fe_cy_re_ym_dec = group(ym_dec nation k_app)

	
	distinct fe*
	
	*---------------------------------------------------------------------------
	* Socio-demographics
	*---------------------------------------------------------------------------
	gen birthy = floor(p_geb_gr/100) if p_geb_gr > 0
	gen age_app = yr_app - birthy  
	gen under18 = age_app < 18
	
	* Replace negative values for factor variables
	replace zp_epstaat1 = 1000 if zp_epstaat1 < 0
	replace zp_staat2 = 1000 if zp_staat2 < 0
	replace p_famst = 1000 if p_famst < 0

	*--------------------------------------------------------------------------------
	* Additional variables
	*--------------------------------------------------------------------------------

	* High chance / Low chance last-year
	cap program drop rates
	
	program define rates
	syntax, [time(string) var(string)]

	preserve
	
	
	
	collapse (sum) `var' = dec_`var'  (count) n = dec_`var', by(nation ym_`time')
	
	drop if missing(ym_`time')
	xtset nation ym_`time'
	tsfill, full 
	
	replace `var' = 0 if missing(`var')
	
	bysort nation (ym_`time'): gen sum_`time'_`var'_l12M = `var'[_n-1] + `var'[_n-2]  + `var'[_n-3] + `var'[_n-4 ] + `var'[_n-5]  + `var'[_n-6]  +  ///
																	         `var'[_n-7] + `var'[_n-8]  + `var'[_n-9] + `var'[_n-10] + `var'[_n-11] + `var'[_n-12]
	bysort nation (ym_`time'): gen sum_`time'_`var'_l6M =  `var'[_n-1] + `var'[_n-2]  + `var'[_n-3] + `var'[_n-4]  + `var'[_n-5]  + `var'[_n-6]
	bysort nation (ym_`time'): gen sum_`time'_`var'_l1M =  `var'[_n-1]		
	
	bysort nation (ym_`time'): gen num_`time'_l12M = n[_n-1] + n[_n-2]  + n[_n-3] + n[_n-4]  + n[_n-5]  + n[_n-6]  + ///
																            n[_n-7] + n[_n-8]  + n[_n-9] + n[_n-10] + n[_n-11] + n[_n-12]
	bysort nation (ym_`time'): gen num_`time'_l6M  = n[_n-1] + n[_n-2]  + n[_n-3] + n[_n-4]  + n[_n-5]  + n[_n-6] 
	bysort nation (ym_`time'): gen num_`time'_l1M  = n[_n-1] 
	
	
	gen rate_`time'_`var'_l12M = sum_`time'_`var'_l6M  / num_`time'_l6M
	gen rate_`time'_`var'_l6M  = sum_`time'_`var'_l12M / num_`time'_l12M
	gen rate_`time'_`var'_l1M  = sum_`time'_`var'_l1M  / num_`time'_l1M
	
	drop sum*

	save ${data}/temp/rates.dta, replace
	restore
	
	qui merge m:1 ym_`time' nation using ${data}/temp/rates, keepus(*l6M *l12M *l1M ) nogen
	
	end
	
	
	foreach var in acce fluc reje subs verb{
		rates, time(dec) var(`var')
		rates, time(app) var(`var')
	}
	
	*--------------------------------------------------------------------------------
**# Merge AGS Info
	*--------------------------------------------------------------------------------
	
	* Get bula k_app
	gen bkz = k_app
	
	merge m:1 bkz using ${data}/bkz_bula, keep(1 3) nogen
	rename bkz_state k_app_state	

	* Get kreis level info
	
	foreach var in   b_app b_dec k_app  k_einreise {
	
	qui replace bkz = `var'

	qui merge m:1 bkz using ${data}/bkz_info.dta, keep(1 3) keepus(bkz_type service_ags ags) nogen
	
	label values service_ags vlab_ags

	qui rename bkz_type `var'_type
	qui rename service_ags  `var'_ags
	qui rename ags `var'_loc_ags
	
	di "Distribution of `var' by type and ags"
	tab `var'_type
	distinct `var' `var'_ags
	
	tab `var' if !missing(`var') & missing(`var'_ags)	
	}
	

	*--------------------------------------------------------------------------------
**# Find special procedures
	*--------------------------------------------------------------------------------		
	
	gen same_branch = b_dec == b_app
	gen same_county = b_app_ags == k_app_ags
		
	* Find Entscheidungszentren
	gen dec_center_app = inlist(b_app,99065,99172,90105,90303) // Bonn, Bonn Dublinzentrum Inactive, Berlin Dublinzentrum, Where are others? (Mannheim)
	gen dec_center_dec = inlist(b_dec,99065,99172,90105,90303) // Bonn, Bonn Dublinzentrum Inactive, Berlin Dublinzentrum, Where are others? (Mannheim)

	gen special_app = inlist(b_app,99172,90303,90301,90302,90004,90003,90106,90010,90606)  // Dublinzentrum, Asylstelle, Humanitäre aufnahme Rueckkerfoerderung,INPOL, Integration, Aiport
	gen special_dec = inlist(b_dec,99172,90303,90301,90302,90004,90003,90106,90010,90606)  // Dublinzentrum,  Asylstelle, Humanitäre aufnahme Rueckkerfoerderung,INPOL, Integration, Airport

	* Only 291 individuals in anker zentrum? Weird?
	gen anker_res = inlist(k_app,89900,99032,15204,26702)

	gen same_branch_state = b_app_state == b_dec_state & !mi(b_dec_state)
	
	gen same_reside_state = k_app_state == b_app_state
		
	gen nurnberg_app = inlist(b_app,90000,90003,90105,90106)
	gen nurnberg_dec = inlist(b_dec,90000,90003,90105,90106)

	gen airport_app  = b_app == 90606
	gen airport_dec  = b_dec == 90606
	
	* Applications for syrians during this time were immediately accepted
	gen syria_fast_track = p_staat1 == 475 & yr_app == 2015
	
	*Very short durations

	gen short_dur = duration < 30 
	
	* Only 52% of applications conform to this strict definition of regular app process
	gen regular_s = same_branch_state == 1 & same_reside_state == 1 & nurnberg_app == 0 & ///
				    nurnberg_dec == 0 &  dec_center_app == 0 & dec_center_dec == 0 & airport_app == 0 & airport_dec == 0  & ///
					anker_res == 0 & short_dur == 0
	
	
	* 80% of applications conform to this weaker definition of regular app process after 2010
	gen regular_w = same_reside_state == 1 & nurnberg_app == 0 & dec_center_app == 0 & special_app == 0 & airport_app == 0 & short_dur == 0 & syria_fast_track == 0
	
	
	*---------------------------------------------------------------------------
**#  Create subsamples
	*---------------------------------------------------------------------------
	
	* Mena / Non-Mena
	gen s_mena = inlist(p_staat1, 475,423,438,163,439,461,221,252,451,425,997,285,248,421,459,472, 998)

	gen s_main_cy =   inlist(p_staat1,475,438,423)

	foreach outc in acce fluc subs verb reje{
		gen high_`outc' = (rate_app_`outc'_l12M > 0.8 & num_app_l12M > 100  & !missing(num_app_l12M)) | ///
						  (rate_app_`outc'_l6M > 0.8 & num_app_l6M > 50  & !missing(num_app_l6M)) 
		gen low_`outc'  = rate_app_`outc'_l12M < 0.5 & num_app_l12M > 100  & !missing(num_app_l12M)| ///
						  (rate_app_`outc'_l6M < 0.5 & num_app_l6M > 50  & !missing(num_app_l6M)) 
	}
	
	
	


// 	*---------------------------------------------------------------------------
// 	* Merge distances
// 	*---------------------------------------------------------------------------
// 	cap program drop calc_dist
// 	program define calc_dist 
// 	gen county1 = `1'
// 	gen county2 = `2'
//	
// 	merge m:1 county1 county2 using  "${data}/county_distances.dta", nogen keepus(distance_km)
//	
// 	rename distance_km dist_`1'_`2'
//	
// 	drop county1 county2
// 	end
//	
// 	calc_dist k_app b_app
// 	calc_dist k_app b_dec
// 	calc_dist b_app b_dec

	*--------------------------------------------------------------------------------
	* Exclude individuals with faulty information
	*--------------------------------------------------------------------------------	
	
	* Drop cases where duration is zero
	drop if duration == 0
	
	
	* Drop some individuals with faulty info
	assert duration >= 0
	

	* Drop if missing place of "einreise"
	drop if missing(k_einreise)
	
	* Some missing ids
	drop if missing(id)
	
	
	* Keep only applications since 2015
	keep if yr_app >= 2014

	
	save ${data}/03_main_sample.dta, replace
	
	log close