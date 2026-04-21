*-----------------------------------------------------------------
* 13_did_model.do — DiD estimates: full sample, split samples, subgroups
* Forschungsvorhaben: GWAP_9633_2_2024_07
* Bearbeitet von: Yogam Tchokni
*
* Estimates collapsed (pre/post) DiD models for the full sample and
* split samples defined by newspaper readership, arson lethality,
* far-right vote share, nationality, gender, and family status.
* Outputs esttab tables for baseline DiD and all subgroup results.
*
* Changes from previous version (2026-03-10):
* - Fixed s_far17: was using far_213 instead of far_217
* - Added full-sample collapsed DiD estimates (full_acce, full_fluc)
* - Added esttab output for baseline DiD results (previously stored
*   but never exported)
* - Added esttab output for nationality-specific results (nati_*)
* - Fixed eststo name truncation: s_single_male → smale,
*   s_single_female → sfem
* - Fixed acce_sdev: was using mean() instead of sd() for
*   standardization denominator
*-----------------------------------------------------------------

cap log close
log using "${log}/13_did_model.log", replace

********************************************************************************

* Performs split sample analysis for

* Newspaper Readership
* Arson Lethality
* Far-right vote share
* Personal Characteristics like nationality, gender, family status

* Repeats analysis standardizing outcome variable

********************************************************************************

use "${data}/bkz_treatment_monthly_balanced.dta", clear

rename time t_treat
rename bkz b_app

tempfile treat_intensity
save `treat_intensity'

use 	"${data}/05_application_panel_arson_25km.dta", clear

merge m:1 b_app t_treat using  `treat_intensity', keepus(heavy_arson_25km n_nonregional_newspapers_25km total_readership_25km) nogen


rename (heavy_arson_25km n_nonregional_newspapers_25km total_readership_25km) ///
	   (heavy_arson n_natio n_readers)

foreach var in heavy_arson n_natio n_readers{
	replace `var' = 0 if missing(`var')
}

replace n_readers = n_readers / 10^6

gen ags = b_app_ags

merge m:1 ags using  ${data}\fed_elections.dta, nogen

bysort b_app : gen n_b = _n

sum far_213 if n_b == 1 & treated == 1 & inrange(t_treat,672,730) // only for treatments of interest
gen s_far13 = far_213 > r(p50)  & treated == 1

sum far_217 if n_b == 1 & treated == 1 & inrange(t_treat,672,730) // only for treatments of interest
* Bug #1 fix: was far_213, should be far_217
gen s_far17 = far_217 > r(p50)  & treated == 1


gen s_single_male = p_geschl == 1 & p_famst == 1
gen s_single_female = p_geschl == 2 & p_famst == 1


gen s_maj_nat = nation == 475 | nation == 438

if $test == 1 sample 1

drop if time_since_app >  $max_dur

gen risk_fluc = time <= dec_time | (time > dec_time & dec_fluc == 0)
gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)

* Keep observations within event window
gen in_window = inrange(event_time,$evt_min,$evt_max)

gen yr_post = inrange(event_time,0,11)

keep if (in_window == 1 | nevertreat == 1)

* Create event time dummies using program
create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)

global fe b_app#nation k_app time_since_app#time#nation //hz_ti_cy

eststo clear

keep if inrange(year,$min_year,$max_year)

merge m:1 id using  ${data}\03b_socio_economics.dta, nogen keep(1 3) keepus(nonm_ses_info school_app appren_app univ_app occu_app lang*)



global fe b_app#nation k_app 	  time_since_app#time#nation //hz_ti_cy
global fe2 b_app#nation k_app#time time_since_app#time#nation //hz_ti_cy


* NEW: Full-sample collapsed DiD estimate
eststo full_acce: qui reghdfe dec_acce yr_post ${controls} if risk_acce == 1, absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)
eststo full_fluc: qui reghdfe dec_fluc yr_post ${controls} if risk_fluc == 1, absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_fluc)

eststo base_dec_ols:  qui reghdfe dec_acce yr_post ${controls}  if risk_acce == 1  , absorb($fe) cluster(b_app)
eststo base_fluc_ols:  qui reghdfe dec_fluc yr_post ${controls} if risk_fluc == 1  , absorb($fe) cluster(b_app)

eststo k_fe_dec_ols:  qui reghdfe dec_acce yr_post ${controls}  if risk_acce == 1  , absorb($fe2) cluster(b_app)
eststo k_fe_fluc_ols:  qui reghdfe dec_fluc yr_post ${controls} if risk_fluc == 1  , absorb($fe2) cluster(b_app)


cap eststo base_dec_ppml:  qui reghdfe dec_acce yr_post ${controls}  if risk_acce == 1  , absorb($fe) cluster(b_app)
cap eststo base_fluc_ppml:  qui reghdfe dec_fluc yr_post ${controls} if risk_fluc == 1  , absorb($fe) cluster(b_app)


* Bug #3 fix: proper esttab including full_acce and full_fluc
esttab full_acce full_fluc base_dec_ols base_fluc_ols k_fe_dec_ols k_fe_fluc_ols, ///
	keep(*yr_post*) b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Baseline DiD Results") mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved" "tot_treat Treated Periods" "n_unique Persons") ///
	replace



**# Salience and Intensity  &  County Characteristics
foreach var in n_readers heavy_arson far_213 far_217 {
	eststo `var'_int: qui reghdfe dec_acce c.yr_post##c.`var' ${controls} if risk_acce == 1 , absorb($fe) cluster(b_app)
	qui save_summary_stats, outcome(dec_acce)
}

foreach var in heavy_arson s_far13 s_far17 {
	eststo `var'_0: qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1  & (`var' == 0 | nevertreat == 1), absorb($fe) cluster(b_app)
	qui save_summary_stats, outcome(dec_acce)

	eststo `var'_1: qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1  & (`var' == 1 | nevertreat == 1), absorb($fe) cluster(b_app)
	qui save_summary_stats, outcome(dec_acce)
}

**# Person Characteristics
* Bug #5 fix: shorter eststo names to prevent truncation
foreach var in low_acce high_acce under18 {

	eststo p_`var'_0 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & `var' == 0 , absorb($fe) cluster(b_app)
	qui save_summary_stats, outcome(dec_acce)

	eststo p_`var'_1 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & `var' == 1 , absorb($fe) cluster(b_app)
	qui save_summary_stats, outcome(dec_acce)
}

* s_single_male → smale, s_single_female → sfem, s_maj_nat → majnat
eststo p_smale_0 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & s_single_male == 0 , absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)
eststo p_smale_1 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & s_single_male == 1 , absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)

eststo p_sfem_0 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & s_single_female == 0 , absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)
eststo p_sfem_1 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & s_single_female == 1 , absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)

eststo p_majnat_0 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & s_maj_nat == 0 , absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)
eststo p_majnat_1 :qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & s_maj_nat == 1 , absorb($fe) cluster(b_app)
qui save_summary_stats, outcome(dec_acce)


* Nationalities
gen continent = floor(p_staat1/100)*100


foreach c in 200 300 400 {
	cap  eststo cont_`c' : qui reghdfe dec_acce c.yr_post ${controls} if risk_acce == 1 & continent == `c' , absorb($fe) cluster(b_app)
	cap qui save_summary_stats, outcome(dec_acce)
}



esttab *_int,  ///
	keep(*yr_post*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

esttab heavy_arson_0 heavy_arson_1 s_far13_0 s_far13_1 s_far17_0 s_far17_1,  ///
	keep(*yr_post*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace


esttab p_*,  ///
	keep(*yr_post*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

esttab cont_*,  ///
	keep(*yr_post*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace


eststo clear

**# Standardized
* Repeat the same analysis but standardize outcome variable for easier comparison


egen acce_mean = mean(dec_acce) if risk_acce == 1 , by(nation time time_since_app p_geschl under18)
* Bug YELLOW-2 fix: was mean(), should be sd() to compute standard deviation
egen acce_sdev = sd(dec_acce) if risk_acce == 1 , by(nation time time_since_app p_geschl under18)

gen st_acce = (dec_acce - acce_mean) / acce_sdev

eststo st_base: qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 , absorb($fe) cluster(b_app)

**# Person Characteristics (standardized)
* Bug #5 fix: shorter eststo names to prevent truncation
foreach var in low_acce high_acce under18 {

	cap eststo p_`var'_0 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & `var' == 0 , absorb($fe) cluster(b_app)
	cap qui save_summary_stats, outcome(dec_acce)

	cap eststo p_`var'_1 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & `var' == 1 , absorb($fe) cluster(b_app)
	cap qui save_summary_stats, outcome(dec_acce)
}

cap eststo p_smale_0 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & s_single_male == 0 , absorb($fe) cluster(b_app)
cap qui save_summary_stats, outcome(dec_acce)
cap eststo p_smale_1 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & s_single_male == 1 , absorb($fe) cluster(b_app)
cap qui save_summary_stats, outcome(dec_acce)

cap eststo p_sfem_0 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & s_single_female == 0 , absorb($fe) cluster(b_app)
cap qui save_summary_stats, outcome(dec_acce)
cap eststo p_sfem_1 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & s_single_female == 1 , absorb($fe) cluster(b_app)
cap qui save_summary_stats, outcome(dec_acce)

cap eststo p_majnat_0 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & s_maj_nat == 0 , absorb($fe) cluster(b_app)
cap qui save_summary_stats, outcome(dec_acce)
cap eststo p_majnat_1 :qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & s_maj_nat == 1 , absorb($fe) cluster(b_app)
cap qui save_summary_stats, outcome(dec_acce)


foreach c in 200 300 400 {
	cap eststo cont_`c'1 : qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & continent == `c' , absorb($fe) cluster(b_app)
	cap qui save_summary_stats, outcome(dec_acce)

	cap eststo cont_`c'0 : qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & continent != `c' , absorb($fe) cluster(b_app)
	cap qui save_summary_stats, outcome(dec_acce)

}

levelsof nation, local(nations)

foreach n in  475  438  {
	cap eststo nati_`n'1 : qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & nation == `n' , absorb($fe) cluster(b_app)
	cap qui save_summary_stats, outcome(dec_acce)

	cap eststo nati_`n'0 : qui reghdfe st_acce c.yr_post ${controls} if risk_acce == 1 & nation != `n' , absorb($fe) cluster(b_app)
	cap qui save_summary_stats, outcome(dec_acce)
}


**# Same as above but with standardized outcomes

esttab st_base p_*,  ///
	keep(*yr_post*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace



esttab cont_*,  ///
	keep(*yr_post*) ///
	b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Event Study Results - All Specifications") ///
	mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved"  "tot_treat Treated Periods" "n_unique Persons") ///
	replace

* Bug #4 fix: Add esttab for nationality-specific results
esttab nati_*, keep(*yr_post*) b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///
	title("Nationality-Specific Results (Standardized)") mtitles ///
	scalars("mean_outcome Mean Outcome" "mean_outcome_id Mean Approved" "tot_treat Treated Periods" "n_unique Persons") ///
	replace

log close

