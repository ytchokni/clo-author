*-----------------------------------------------------------------
* 00_attrition_2023.do — Attrition check: AZR cross-section 2023
* Forschungsvorhaben: GWAP_9633_2_2024_07
* Bearbeitet von: Yogam Tchokni
*
* Same purpose as 00_attrition_2021.do but uses the 2023 AZR snapshot.
* Uses the AZR's own BKZ-to-AGS crosswalk (bkz_ags_crosswalk_azr.csv)
* rather than the geocoded mapping, which had errors for Stadt/Landkreis
* pairs sharing the same AGS prefix.
*-----------------------------------------------------------------

cap log close
log using "${log}/00_attrition_2023.log", replace


* ============================================================================
* PART 1: Protection title holders by nationality × year
* ============================================================================

use ${orig}\1_P_Personendaten, clear

keep id p_staat1

clonevar nation = p_staat1

// Country codes:
// 224. Eritrea
// 475. Syrien
// 438. Irak
// 439. Iran
// 423. Afghanistan

replace nation = -999 if !inlist(p_staat1,224,475,438,439,423)

merge 1:m id using ${orig}\4_ANE_Aufenthalts_und_Niederlassungserlaubnis, keep(1 3) nogen

gen year = floor(ane_ed/10000)

// Protection titles:
// 2027. nach § 25 Abs. 2 AufenthG (GfK) gewaehrt
// 2036. nach § 25 Abs. 2 AufenthG (subsidiaerer Schutz) gewaehrt
// 2028. nach § 25 Abs. 3 AufenthG (Abschiebungsverbot)

keep if inlist(ane_titel,2027,2028,2036)

// Take first title per person
sort id ane_ed
keep id nation ane_titel year ane_ed zane_mb
duplicates drop id, force

gen number = _n

* Table 1: By nationality × title × year (national level)
preserve
collapse (count) n_persons = number if inrange(year,2015,2018), by(nation ane_titel year)
sort nation year ane_titel
order nation year ane_titel

* Drop cells with few values for anonymisation
drop if n_persons < 5

list
restore


* ============================================================================
* PART 2: Protection title holders by county × year
*         Using AZR's own BKZ→AGS crosswalk
* ============================================================================

* Extract numeric BKZ from zane_mb
gen bkz = real(regexs(1)) if regexm(string(zane_mb), "^([0-9]+)\.")

* Import AZR crosswalk (transferred as CSV, replaces geocoded bkz_info.dta
* which had Stadt/Landkreis mapping errors)
preserve
import delimited "${tran}/bkz_ags_crosswalk_azr.csv", clear varnames(1)
rename ags_azr ags
destring bkz ags, replace force
tempfile crosswalk
save `crosswalk'
restore
merge m:1 bkz using `crosswalk', keep(1 3) keepus(ags) nogen

* Report merge quality
count if missing(ags)
di "Observations without AGS assignment: " r(N)

gen number2 = _n

preserve
collapse (count) n_persons = number2 if inrange(year,2015,2018), by(ags year)

* Drop cells with few values for anonymisation
drop if n_persons < 5

* Table 2: By county × year
list
restore


* ============================================================================
* PART 3: Protection title holders by county × year × nationality
*         (for more granular comparison)
* ============================================================================

preserve
collapse (count) n_persons = number2 if inrange(year,2015,2018), by(ags nation year)

* Drop cells with few values for anonymisation
drop if n_persons < 5

* Table 3: By county × nationality × year
list
restore


log close
