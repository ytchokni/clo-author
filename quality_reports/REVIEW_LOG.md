# Review Log

## Status
Current round: 4 (Pass 4) — COMPLETE
Rounds completed: [Pass 1: 1-5, Pass 2: 1-5, Pass 3: 0-4, Pass 4: 0-4]

### Sample Period Update (2026-03-26)
- Changed application sample from 2015--2018 to **2016--2018** (2015 dropped: cases were auto-approved without interviews)
- Changed attack data period from 2015--2019 to **2015--2021** (interpellations expanded)
- Treatment timing computed over full 2015--2021 window; offices attacked in 2015 enter as already treated
- All "2015--2018" → "2016--2018" in paper text, table notes, figure captions, appendix
- Added justification paragraph in Data section explaining why 2015 is excluded
- Descriptive stats (tbl_desc_appl.tex) set to [TBD] placeholders — awaiting FDZ data
- Arson attack count set to [TBD] placeholder
- Pipeline-generated tables/figures already correct (March 10 logs use 2016--2018)
- Robustness timeframe text reframed: now shows sensitivity to "including 2015" rather than "restricting to"
- FDZ_WORKPLAN.md code blocks updated

## Changes Made
<!-- Append after each round -->

### Round 1: Abstract + Introduction
- [FIXED] Issue 1: Redundant clause "since asylum policy is set federally" deleted from line 119
- [FIXED] Issue 2: Unhedged causal claim — "I find" → "I estimate" in results preview (line 149) and abstract (line 86)
- [FIXED] Issue 3: "the first evidence" → "new evidence" (line 139)
- [FIXED] Issue 4: Generic roadmap rewritten with paper-specific landmarks (line 164)
- [FIXED] Issue 5: Abstract hook "we know little" replaced with correctly scoped gap statement (line 77)
- [FIXED] Issue 6: "an ideal setting" → "a useful setting" (line 112)
- [FIXED] Issue 7: Redundant lit paragraph trimmed; "I fill that gap" → "This paper examines that question" (line 132)

### Round 2: Institutional Setting + Data
- [FIXED] Issue 1: "Ministry" → "Federal Office" for BAMF (line 279)
- [FIXED] Issue 2: Asylum share 0.8% → ~1%, subsidiary 19% → 18% to match table (line 281)
- [FIXED] Issue 3: Defined "AZR" abbreviation; fixed date format to "31 December 2023" (line 279)
- [FIXED] Issue 4: Deleted redundant clause about applicants residing in different counties (line 352)
- [FIXED] Issue 5: Removed "I find that", fixed misplaced "on average" modifier (line 326)

### Round 3: Empirical Strategy
- [FIXED] Issue 1: $t$ conflated with months-since-application; clarified as calendar month with $\tau$ for duration (line 360)
- [FIXED] Issue 2: Deleted unfulfilled promise of naturalization tests; replaced with honest survivorship bias caveat (line 425)
- [FIXED] Issue 3: "isolate effects" → "distinguish effects" (line 345)
- [FIXED] Issue 4: Added acknowledgment of baseline pre-trend pattern in exogeneity discussion (line 429)
- [FIXED] Issue 5: "does suffer from selectivity" → "suffers from survivorship bias" with specific explanation (line 425, combined with Issue 2)

### Round 4: Results + Robustness + Mechanisms
- [FIXED] Issue 1: Restructured opening results paragraph — front-loaded headline, fixed "or"→"and", "near"→"nearly" (line 435)
- [FIXED] Issue 2: "upper bound" → "illustrative calculation subject to substantial uncertainty" (line 557)
- [FIXED] Issue 3: "months 2--7" → "first three post-treatment bins (months 0--2, 3--5, and 6--8)" (line 515)
- [FIXED] Issue 4: "isolate" → "distinguish" in conclusion for consistency (line 553)
- [FIXED] Issue 5: Removed duplicate caveat from mechanisms paragraph (line 534)
- [FIXED] Issue 6 (TABLE): Added dep. var. definition and "(.) " explanation to DID table note (line 472)
- [FDZ] Issue 7 (TABLE): Verify DID table FE structure matches Equation (1) — may use office × nationality FE instead
- [FIXED] Issue 8 (FIGURE): "Dashed lines" → "Vertical bars" in event study caption (line 457)

### Round 5: Conclusion + Full-Paper Consistency
- [FIXED] Issue 1: Conclusion causal language — "I find that...reduce" → "I estimate that...are associated with a decline" (line 553)
- [FIXED] Issue 2: BOTE calculation — added "approximating linearly" caveat (line 557)
- [FIXED] Issue 3: "independent of" → "potentially independent of" in intro hook (line 109)
- [FIXED] Issue 4: Standardized "in-group" → "ingroup" at line 126
- [FIXED] Issue 5: Trimmed redundant gap restatement from value-added paragraph (line 139)

### Pass 2, Round 1: Abstract + Introduction
- [FIXED] Double "approximately" → second changed to "roughly" (line 83)
- [FIXED] "German Federal Office (BAMF)" → full name (line 149)
- [FIXED] MENA concentration — added floor-effect alternative (line 158)
- [FIXED] "confirming" → "suggesting" (line 152)
- [FIXED] Defined BAMF in abstract (line 86)

### Pass 2, Round 2: Setting + Data
- [FIXED] Year 2019 in table — clarified Year = decision year, added data source (line 289)
- [FIXED] Figure 1 caption: "dots" → "shaded counties"; noted 2020-2023 panel (line 262)
- [FIXED] "treatment shocks" → "salient events" in conceptual framework (line 174)
- [FIXED] Citation key emeriau2024victim → emeriau2023learning for interview timing footnote (line 319)
- [FIXED] Added full notes to county descriptive table (line 333)

### Pass 2, Round 3: Empirical Strategy
- [FIXED] Re-applied survivorship bias fix (Overleaf reverted Pass 1 edit) (line 428)
- [FIXED] Re-applied "isolate" → "distinguish" (Overleaf reverted) (line 348)
- [FIXED] Standardized FE ordering to "calendar month × duration × nationality" (line 430)
- [FIXED] Removed duplicate packages from preamble (line 3)

### Pass 2, Round 4: Results + Mechanisms
- [FIXED] Added economic significance: "17% decline relative to baseline" (line 464)
- [FIXED] Fixed list grammar: removed double "and" (line 481)
- [FIXED] Combined repetitive heterogeneity sentences (line 493)
- [FIXED] Limitations: replaced BAMF hiring repetition with cross-reference (line 541)
- [FDZ] Overall effect (0.9pp) not in DID table — need to add overall row

### Pass 2, Round 5: Conclusion + Polish
- [FIXED] Re-applied "confirming" → "suggesting" (Overleaf reverted) (line 149)
- [FIXED] Standardized arson terminology: "heavy arson" → "aggravated arson" in data section (line 311)
- [FIXED] "heavy arson" → "aggravated arson" in mechanisms section (line 534)
- [FIXED] Replaced `\begin{tablenotes}` with `\begin{minipage}` in appendix (lines 608, 626)
- [FIXED] "isolate" → "separate" in conclusion limitations (line 555)

### Pass 3, Round 0: Structural Audit
- [FIXED] Removed placeholder text "[to be defined]" — removed sentiment index rows from county descriptive table (variable not used in any analysis)
- [FIXED] Included `table1_main_results.tex` in paper as Table 2 (event study results), with full notes
- [FIXED] Protection share conversion now explained: "67% of positive decisions (39% of all applications)"
- [FIXED] "Geneva convention" → "Geneva Convention" (line 278)
- [FIXED] Double space "applications  in" fixed (line 278)
- [FIXED] Subject-verb: "largest group...are Syrians" → "largest group...is Syrian nationals"
- [FIXED] "Asylum for political refugees" → "Asylum for political refugees under Art. 16a of the Basic Law"
- [FIXED] Commented out "PRELIMINARY VERSION" banner (line 67)
- [FIXED] Caption placement: moved captions above table body for both descriptive tables
- [FIXED] "Heavy Arson" → "Aggravated Arson" in DiD summary table, split samples geo table, and appendix notes
- [FIXED] "Any Protection" → "Any Approval" in DiD summary table column header
- [FDZ] No Full Sample row in `table_did_summary.tex` — the overall 0.9pp estimate (line 471) is unverifiable. Need to add overall row from Stata.

### Pass 3, Round 1: Abstract + Introduction
- [FIXED] "revealing a channel" → "consistent with a bottom-up channel" (line 136)
- [FIXED] Value-added now stated relative to antecedents: "Unlike prior work that documents...outgroup-perpetrated violence...or random emotional shocks...I examine how ingroup violence..." (line 136)
- [FIXED] "reveal that effects are concentrated" → "indicate that effects are concentrated" (line 155)
- [FIXED] "MENA countries" → "majority nationalities (Syrian and Afghan)" to match table grouping (line 155)
- [FIXED] Added relative magnitude "21--38% decline relative to baseline" to results preview (line 146)
- [FIXED] Trimmed abstract from ~160 to ~130 words: cut "786,000 person-months", added comparison group, stated design concisely
- [FIXED] Abstract: "I find evidence consistent with" → direct statement "Approval rates decline by" (abstract is not place for hedging per Bellemare)

### Pass 3, Round 2: Setting + Data + Empirical Framework
- [FIXED] "isolate effects" → "distinguish effects" (line 345)
- [FIXED] "identify how political violence shapes" → "estimate the effect of nearby political violence on" (line 352)
- [FIXED] Aggravated arson define-before-use: added StGB reference and forward reference to Section 4 in conceptual framework (line 212)
- [FIXED] AfD election year now stated in text: "2017 federal election" (line 321)
- [FIXED] Trimmed AfD paragraph — removed unnecessary detail about party evolution
- [FIXED] County characteristics: removed "I find that", clarified attack frequency comparison, fixed flawed logic about larger cities (line 323)
- [FIXED] Equation label `eq:hazard` → `eq:eventstudy`; added explicit summation bounds $k \in \{-5,...,-2,0,...,10\}$

### Pass 3, Round 3: Results + Robustness + Mechanisms
- [FIXED] "cumulative reduction" → "peak monthly reduction" (line 442) — was misleading (these are individual month coefficients, not cumulated)
- [FIXED] Removed claim "1.1-1.4 pp for full refugee status" — not verifiable from Table 1 (only shows Any Approval). Now references figure only.
- [FIXED] Baseline mean corrected: DiD sample has mean 4.5%, not 5.2% → "20% decline" not "17%"
- [FIXED] Added mean dep. var. column to DiD summary table via pipeline
- [FIXED] Severity mechanism: added reference to Appendix Figure and noted individual coefficients are imprecise
- [FIXED] "A plausible reading" → "One possible interpretation" (line 552)
- [FIXED] "The effect is absent" → "No effect is detected" for low-baseline group (line 482)
- [FIXED] "The treatment effect is substantially larger" → "The estimated treatment effect is substantially larger" (line 513)
- [FIXED] Distance robustness: "Effects are similar...but less precisely estimated" → "Point estimates are broadly consistent...but the temporal pattern is less clear at smaller radii"
- [FDZ] Overall effect (0.9pp) still has no corresponding "Full Sample" row in DiD table — text cites it but reader cannot verify

### Pass 3, Round 4: Conclusion + Full-Paper Polish
- [FIXED] "acceptance rates" → "approval rates" in estimation strategy (line 402) and intro heterogeneity paragraph (line 155)
- [FIXED] "This paper examines" → "I examine" (line 129)
- [FIXED] "caseworkers" → "officers" throughout (lines 559, 575)
- [FIXED] Conclusion: "Middle East and North Africa" → "majority nationalities (Syrian and Afghan)" to match results section
- [FIXED] Hedge stacking: "suggest...consistent with" → single "consistent with" (line 136)
- [FIXED] Treated cluster count: softened broken promise "is reported alongside" → "determines the effective treated cluster count" (line 417)
- [FIXED] "Acceptance Probability" → "Approval Probability" in DiD table group header
- [FIXED] "non-trivial" → "substantial" in BOTE conclusion (line 577)

### Pass 3, Causal Language Revision
Strengthened main-result language per writing_tips.md ("Be confident," "No hedging in abstract," "Be precise about what your design identifies"). Mechanisms and threats sections unchanged.
- [FIXED] Value-added (136): "The results are consistent with...responding" → "I find that...respond" — direct DiD claim
- [FIXED] Results preview (146): "I find an estimated decline" → "I find that approval rates decline by" — removed redundant "estimated"
- [FIXED] Robustness preview (149): "suggesting that results reflect" → "indicating that results reflect" — different-county test directly supports this
- [FIXED] Heterogeneity (155): "consistent with arson attacks triggering" → "consistent with attacks triggering stronger" — minor wording; kept "consistent with" since floor-effect alternative stated
- [FIXED] Main results (442): "The peak monthly reduction...ranges from" → "Approval rates decline by...at their peak" — front-loaded active language
- [FIXED] Robustness intro (497): "I perform several robustness checks to validate" → "I assess the sensitivity of" — standard phrasing
- [FIXED] Conclusion opening (573): "I provide evidence consistent with...influencing" → "I find that...influences" — direct statement, caveats in limitations paragraph
- [FIXED] Conclusion result (573): "I estimate that...are associated with a decline" → "Arson attacks...lead to a decline" — causal language appropriate for DiD
- [FIXED] Conclusion policy (577): "The findings suggest that" → "The findings show that"
- [FIXED] BOTE caveat (577): "under the assumption that the estimated effect is causal and applies uniformly" → "under the assumption that the effect applies uniformly" — no longer disclaiming causality

## Deferred to FDZ
- Verify DID summary table FE structure: does the Stata code use office × nationality FE (more saturated than Equation 1)? If so, either align code with equation or document the difference in table notes.
- Add a "Full Sample" or "Overall" row to the DiD summary table so the 0.9pp estimate cited in text can be verified.

### Pass 4, Round 0: Structural Audit
- [FIXED] Pipeline bug: Table 1 Column 3 ("Diff. County") was empty because `generate_table1()` looked for `acce_4` instead of `acce_3`. Fixed spec mapping; Column 3 now shows coefficients confirming main results (-0.019*** at k=+6, -0.016* at k=+7)
- [FIXED] Removed empty k=+11 row from Table 1 — equation specifies window to k=+10; appendix tables show extended window
- [FIXED] Caption placement: moved caption above `\input` for tbl_desc_appl and table_did_summary
- [FIXED] Asylum share text: "approximately 1%" → "approximately 2%" (table shows mean = 0.02)
- [FIXED] "Low Acceptance" → "Low Approval" in table_split_samples_geo.tex column header
- [FDZ] No "Full Sample" row in DiD summary table — 0.9pp overall estimate still unverifiable (carried from Pass 3)
- [FDZ] Treated cluster count still not reported as a number (carried from Pass 3)
- [DEFERRED-R1] Abstract significance: months 8-9 not statistically significant — to address in Round 1
- [DEFERRED-R4] Baseline mean inconsistency: 5.2% (event-study) vs 4.5% (DiD) — needs explanation
- [NOTED] Europe row in DiD table has small N (883 person-months, 116 persons) — undiscussed
- [NOTED] Event window: equation says k=10, appendix split-sample tables show k=11 — acceptable since appendix

### Pass 4, Round 1: Abstract + Introduction
- [FIXED] Abstract & intro: "1.1--2.0 pp in months 6--9" → "1.5--2.0 pp in months 6--7" (months 8-9 not individually significant)
- [FIXED] Intro results preview: added qualification "Effects of similar magnitude persist in months 8--9 but are not individually statistically significant"
- [FIXED] Results section: same fix — peak effects now stated as months 6-7, with months 8-9 qualified
- [FIXED] Conclusion: narrowed to "1.5--2.0 pp in months 6--7" with note that effects persist through month 9
- [FIXED] Removed filler "Critically" from robustness preview (line 149)
- [FIXED] "cannot be ruled out" → "remain plausible" (line 139)
- [FIXED] Relative magnitude updated: "21--38%" → "29--38%" (to match 1.5/5.2=29%, 2.0/5.2=38%)
- [DEFERRED] Hook could be stronger with concrete fact — current hook (Lipsky observation) is adequate but not anchored in a specific number
- [DEFERRED] Contributions not explicitly numbered — stylistic choice, current flow works

### Pass 4, Round 2: Setting + Data + Empirical Framework
- [FIXED] Removed 3 redundant BAMF re-definitions (lines 235, 276) — now "BAMF" after first full definition in intro
- [FIXED] "risk set" → "leave the sample" — replaced survival-analysis jargon with plain language (line 360)
- [FIXED] "isolates first-instance rulings" → "predominantly captures first-instance rulings" (line 362)
- [FIXED] Passive voice: "it is not possible to observe" → "interview dates...are not observed" (line 362)
- [FIXED] Double-hedging at line 194: removed second "may" in empathy paragraph
- [FIXED] Removed commented-out data descriptions (lines 264-270) — unused SOEP-IAB-BAMF, FragDenStaat, Nexis references
- [FIXED] Year 2019 decisions acknowledged in text: "an additional 11% of decisions fall in 2019"
- [FIXED] "Low Acceptance" → "Low Approval" in split_samples_geo table (from Round 0, confirmed)
- [DEFERRED] Section 4.3 (interview timing) could be moved to Section 3 or 5 — structural reorganization deferred
- [DEFERRED] Sample attrition (173K → 130K) could use step-by-step breakdown — data not available outside FDZ

### Pass 4, Round 3: Results + Robustness + Mechanisms
- [FIXED] Pipeline star computation: now uses Stata's stars from esttab output instead of recomputing from rounded z-tests. Fixed 2 inflated significance levels: k=+6 Col 3 (***→**), k=+7 Col 2 (**→*)
- [FIXED] Results text: "statistically significant declines of 1.5 to 2.0 pp" → specific significance levels stated (month 6 at 1%, month 7 at 10%)
- [FIXED] Baseline mean discrepancy explained: "4.5% in the collapsed sample (lower than the 5.2% event-study mean due to the longer observation window and different sample composition)"
- [FDZ] Stale robustness tables (table3_robustness_timeframe, table3_robustness_distance, table_robustness_combined) use January 2026 logs, not March 2026. Need regeneration from current data.
- [FDZ] DiD summary table still lacks Full Sample row — 0.9pp estimate unverifiable (carried forward)
- [FDZ] Majority SYR/AFG significance: table shows * but Stata log has ** — CSV-generated, needs FDZ verification
- [NOTED] Several tables (split samples, mechanisms, robustness combined) are Stata-generated and not in the Python pipeline

### Pass 4, Round 4: Conclusion + Full-Paper Polish
- [FIXED] BOTE calculation: now presents conservative 2-month estimate (3.5pp) and 4-month estimate (5.6pp) with explicit caveat that months 8-9 are not individually significant
- [FIXED] "The findings show" → "I find" and "The current evidence documents" → "The evidence I present documents" (first-person voice)
- [FIXED] Double hedge removed: "may...potentially independent" → "may...independent" (line 106)
- [FIXED] "acceptance" → "approval" throughout: line 123 (Brodeur cite), line 475 (2×), line 678 (appendix note), line 730 (appendix note), figure label line 365
- [FIXED] "months 6-10" → "months 6-9" in heterogeneity section (line 506)
- [FIXED] "Any Acceptance" → "Any Approval" in pipeline code (3 instances in 3_generate_tables.py)
- [DEFERRED] Europe subsample (N=883, 116 persons) with starred coefficient — undiscussed small sample, noted but not in author's control

## Intentional Choices
<!-- Things the reviewer flagged but the author defended -- do not re-flag -->

---

## Pass 3 Final Summary (2026-03-25)

### Changes Made (organized by section)

**Abstract**
- Trimmed from ~160 to ~130 words; cut person-months detail; added comparison group; stated design concisely
- Replaced hedged "I find evidence consistent with" → direct "Approval rates decline by"
- Defined BAMF acronym

**Introduction**
- Value-added now explicitly contrasts with antecedents (Shayo & Levy, Brodeur & Makarin, Eren & Mocan)
- "revealing a channel" → "consistent with a bottom-up channel"
- "reveal that effects are concentrated" → "indicate that effects are concentrated"
- "MENA countries" → "majority nationalities (Syrian and Afghan)" (aligned with table)
- Added relative magnitude (21-38% decline) to results preview
- "This paper examines" → "I examine"

**Data**
- Removed placeholder "[to be defined]" by removing unused sentiment index from table
- Protection share conversion explained (67% of positive decisions = 39% of all)
- "Geneva convention" → "Geneva Convention"
- Subject-verb agreement fixed; double space fixed
- AfD election year (2017) stated in text; paragraph trimmed
- Clarified attack frequency comparison across residence/branch counties

**Empirical Framework**
- "isolate effects" → "distinguish effects"; "identify how" → "estimate the effect of"
- Aggravated arson defined before use (forward reference to Section 4)
- Equation label `eq:hazard` → `eq:eventstudy`; explicit summation bounds added
- Softened broken promise about treated cluster count

**Results**
- "cumulative reduction" → "peak monthly reduction" (corrected misleading language)
- Baseline mean corrected: DiD sample = 4.5% (not 5.2%); "17% decline" → "20% decline"
- Included `table1_main_results.tex` as Table 2 with full notes
- Added mean dep. var. column to DiD summary table
- Severity mechanism: added reference to Appendix Figure; noted imprecision
- "The effect is absent" → "No effect is detected"
- Distance robustness description clarified (temporal pattern shift noted)

**Conclusion**
- "Middle East and North Africa" → "majority nationalities (Syrian and Afghan)"
- "non-trivial" → "substantial"
- "caseworkers" → "officers" throughout

**Tables (pipeline)**
- "Heavy Arson" → "Aggravated Arson" in DiD summary, split samples geo, appendix notes
- "Any Protection" → "Any Approval" in DiD column header
- "Acceptance Probability" → "Approval Probability" in DiD group header
- Caption placement: moved above table for both descriptive tables
- Commented out "PRELIMINARY VERSION" banner

### Remaining Issues (ordered by importance)

1. **[FDZ — Identification]** No heterogeneity-robust staggered DiD estimator (Callaway-Sant'Anna / Sun-Abraham). This is the #1 referee requirement. Tracked in FDZ_WORKPLAN Priority 1.
2. **[FDZ — Missing evidence]** No "Full Sample" row in DiD summary table. The 0.9pp overall estimate is unverifiable. Added to FDZ_WORKPLAN as Priority 10.
3. **[FDZ — Missing evidence]** Treated cluster count not reported. Added to FDZ_WORKPLAN Priority 6.5.
4. **[Text]** SUTVA/national media tension partially addressed but the explicit contradiction (using national media as mechanism AND assuming no comparison group contamination) is not confronted head-on.
5. **[Text]** Abstract claims "1.1-2.0 pp in months 6-9" but only months 6-7 are statistically significant; months 8-9 are not. Not flagged in abstract.
6. **[Table]** Descriptive table N=173,126 for conditional protection shares is misleading (should show conditional N or add header row).
7. **[Table]** Europe row in DiD table has N=883 person-months / 116 persons — undiscussed small-sample estimate.
8. **[Text]** News coverage interaction: no individual coefficient is statistically significant; this is not explicitly stated.

### FDZ Work Items (new items from this review)
- Add "Full Sample" row to DiD summary table (Priority 10 in workplan) — **NEW**
- All other FDZ items were already tracked in the workplan

---

## Pass 4 Final Summary (2026-03-25)

### Changes Made (organized by section)

**Pipeline (3_generate_tables.py)**
- Fixed Column 3 bug: `generate_table1()` looked for `acce_4` (wrong spec number); changed to `acce_3`. Column 3 now shows full event-study coefficients for the "different county" specification
- Fixed significance stars: pipeline now uses Stata's exact stars from esttab output instead of recomputing from rounded z-tests. Fixed 2 inflated significance levels (k=+6 Col 3: ***→**, k=+7 Col 2: **→*)
- Removed empty k=+11 row from Table 1 (equation window is k=+10)
- Added `return_stars` parameter for backward compatibility with `1_extract_results.py`
- Standardized "Any Acceptance" → "Any Approval" in pipeline code

**Abstract**
- Narrowed headline: "1.1--2.0 pp in months 6--9" → "1.5--2.0 pp in months 6--7"

**Introduction**
- Results preview: narrowed to months 6-7, added qualification for months 8-9
- Relative magnitude: "21--38%" → "29--38%" (matches 1.5/5.2 and 2.0/5.2)
- Removed filler "Critically" from robustness preview
- "cannot be ruled out" → "remain plausible"
- Double hedge: "may...potentially independent" → "may...independent"
- "asylum acceptance rates" → "asylum approval rates" (Brodeur cite)

**Data**
- Removed 3 redundant BAMF re-definitions
- "risk set" → "leave the sample" (plain language)
- Year 2019 decisions acknowledged in text
- "approximately 1%" → "approximately 2%" for asylum share (matches table)
- Removed commented-out data descriptions (SOEP-IAB-BAMF, FragDenStaat, Nexis)
- Figure label "Observed Acceptance" → "Observed Approval"

**Empirical Framework**
- "isolates first-instance rulings" → "predominantly captures first-instance rulings"
- Passive voice fix: "it is not possible to observe" → "interview dates...are not observed"
- Double-hedging fixed in empathy paragraph

**Results**
- Peak effects now stated precisely: "2.0 pp in month 6 (significant at 1%), 1.5 pp in month 7 (significant at 10%)"
- Baseline mean discrepancy explained: "4.5% in the collapsed sample (lower than the 5.2% event-study mean due to the longer observation window and different sample composition)"
- "months 6-10" → "months 6-9" in heterogeneity section
- "acceptance probability" → "approval probability" (2 instances)

**Conclusion**
- BOTE calculation: now presents conservative 2-month estimate (3.5pp) alongside 4-month estimate (5.6pp) with explicit caveat
- "The findings show" → "I find" (first-person voice)
- "The current evidence documents" → "The evidence I present documents"

**Tables**
- Caption placement: moved above `\input` for tbl_desc_appl and table_did_summary
- "Low Acceptance" → "Low Approval" in split_samples_geo table header
- "Low Acceptance" → "Low Approval" in appendix table note
- "asylum acceptance" → "asylum approval" in robustness table note

### Remaining Issues (ordered by importance)

1. **[FDZ — Identification]** No heterogeneity-robust staggered DiD estimator. Priority 1 in FDZ_WORKPLAN.
2. **[FDZ — Missing evidence]** No "Full Sample" row in DiD summary table. 0.9pp overall estimate unverifiable. Priority 10.
3. **[FDZ — Missing evidence]** Treated cluster count not reported as a number. Priority 6.5/12.
4. **[FDZ — Stale tables]** Three robustness tables use January 2026 logs. Priority 18.
5. **[FDZ — Stars]** DiD summary table has 2 significance mismatches vs Stata log. Priority 19.
6. **[Text]** SUTVA/national media tension not confronted head-on.
7. **[Table]** Europe row in DiD table has very small N (883 person-months, 116 persons).
8. **[Table]** Descriptive table N=173,126 for conditional protection shares is misleading. Priority 17.

### FDZ Work Items (new from Pass 4)
- Regenerate stale robustness tables from March 2026 data (Priority 18)
- Fix DiD summary table significance stars (Priority 19)
- Table 1 Column 3 bug — RESOLVED (pipeline fix, no FDZ action needed)
