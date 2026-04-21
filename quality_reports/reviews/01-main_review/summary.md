# Paper Summary: Political Violence and Bureaucratic Discretion: Evidence from German Asylum Decisions

**Author:** Yogam Tchokni (DIW Berlin)

## Research Question
Does popular sentiment — as signaled by ingroup (majority) violence against a vulnerable minority — shape the exercise of bureaucratic discretion by asylum officers?

## Core Hypothesis / Thesis
Arson attacks against refugee accommodations within 25km of a BAMF branch office cause asylum officers at that office to lower approval rates, independent of federal policy change, through a bottom-up "compliance" channel; severe attacks (aggravated arson) partially offset this decline via a competing "empathy" channel.

## Methodology Overview
Event-study / staggered difference-in-differences comparing 48 BAMF branch offices exposed to a first nearby arson attack against not-yet-treated offices, using the 20% AZR administrative sample (~130,000 applicants, 2016–2018) linked to parliamentary-interpellation records of arson incidents (2015–2021). Identification exploits (a) geographic separation between applicants' residence counties and the 48 BAMF offices processing their claims and (b) quasi-random allocation of applicants via the Königsteiner Schlüssel.

## Key Definitions & Notation
- $Y_{irdt}$: binary = 1 if applicant $i$ from nationality $n$, residence county $r$, processed by office $d$, receives a positive decision in calendar month $t$; zero otherwise.
- $T_d$: calendar month of first arson attack within 25km of office $d$.
- $k = t - T_d$: event time, relative to treatment; reference period $k=-1$.
- $\tau \equiv t - t_0^i$: months since application.
- Event window: $k \in \{-5, \ldots, -2, 0, \ldots, 10\}$.
- Fixed effects: $\gamma_r$ (residence county), $\gamma_d$ (branch office), $\delta_{t,\tau,n}$ (calendar-month × duration × nationality).
- Treatment: first arson attack within 25km of office (baseline); robustness: same county, 10km.
- Aggravated arson indicator: incidents classified under §306a, §306b, or §308 StGB.
- "Any protection" = full refugee status (Geneva Convention), subsidiary protection, or deportation ban; "Full protection" = Geneva Convention only.

## Key Numerical Parameters
- 48 BAMF branch offices process all applications for ~400 German counties.
- Estimation sample: ~130,000 applicants, ~786,000 person-months, 2016–2018.
- 266 arson attacks on refugee accommodations (2015–2021 interpellation window) — but value is `[TBD]` in LaTeX.
- Baseline monthly approval rate (event-study mean): 5.2%.
- Baseline approval rate (collapsed DiD): 4.5%.
- Treatment effect: −1.5 to −2.0 pp in months 6–7 (29–38% decline relative to 5.2%); peak at month 6 (−2.0 pp, p<0.01); month 7 (−1.5 pp, p<0.10).
- Collapsed DiD overall effect: −0.9 pp (s.e. 0.004), relative to 4.5% baseline; majority-nationality subsample: −0.022 (s.e. 0.011); high-baseline-approval subsample: −0.016 (s.e. 0.006).
- 12-month maximum observation window for decisions.
- Appeal durations: 7.4 months (2016) to 12.4 months (2018) from filing.
- Sample drawn 31 December 2023; AZR records deleted after 10 years for deceased/left-country; naturalized citizens removed immediately.

## Main Claims (with evidence location)
1. "Approval rates decline by 1.5–2.0 percentage points in months 6–7 following an arson attack within 25km of the processing office" — Section 6 (Results), Figure `fig:event_arson`, Table `tab:event_study`.
2. "The timing of effects is consistent with the institutional lag between asylum interviews and the recording of decisions" — Section 6.
3. "Results are robust across alternative distance thresholds (same county, 10km) though less precisely estimated with smaller treatment radii" — Section 6.1 (Robustness), Table `tab:robustness_distance`.
4. "Effects persist when excluding applicants who reside in the same county as their processing office" — Table `tab:event_study`, Column 3.
5. "Effects are concentrated among applicants from majority nationalities (Syrian and Afghan)" — Table `tab:main_results`, Figure `fig:split_samples`, Table `tab:split_demo`.
6. "The estimated effect is larger for attacks receiving substantial media coverage" — Figure `fig:news_event`, Section 6.3 (Mechanisms).
7. "Severe attacks (aggravated arson involving risk to life) show a partial offsetting effect at longer horizons" — Figure `fig:severity_event` (Appendix F).
8. "Pre-treatment coefficients in the preferred specification show no evidence against parallel trends" — Section 5.3 (Threats to Identification).
9. "Back-of-the-envelope: cumulative reduction ~3.5 pp (months 6–7) or ~5.6 pp (months 6–9) in approval probability for a treated applicant" — Section 7 (Conclusion).

## Section Map
- **Abstract** (chunk 0): Hook, question, method, 1.5–2 pp finding, mechanisms.
- **§1 Introduction** (chunks 0–1): Lipsky / street-level bureaucracy framing; ingroup vs outgroup violence gap in the literature; three identification advantages of the German setting.
- **§2 Conceptual Framework** (chunk 2): Compliance vs. empathy channels, testable predictions, heterogeneity along news coverage and severity.
- **§3 Institutional Setting** (chunks 2–3): EASY / Königsteiner allocation; 48 BAMF offices vs 400 counties; officer discretion at interview; protection-type differences.
- **§4 Data and Measurement** (chunks 3–4): AZR 20% sample; parliamentary-interpellation arson data (KPMD-PMK); arson offense classifications (§306, §306a/b/d, §308); process durations; AfD vote share as proxy.
- **§5 Empirical Strategy** (chunks 4–6): Identification (geographic separation); event-study specification Eq. (1); fixed effects; 12-month window; threats (allocation, attack timing endogeneity, spillover, institutional responses, legal representation, survivorship via naturalization, balance tests).
- **§6 Results** (chunks 6–8): Main event study, collapsed DiD, robustness (timeframe, distance, observation window), heterogeneity (MENA/Syria, gender, East Germany, AfD, news coverage), mechanisms (news salience, severity), limitations (officer data, interview dates, appeals, external validity, multiple testing).
- **§7 Conclusion** (chunks 8–9): Findings restated, policy implications, back-of-the-envelope, future research directions.
- **Appendix A–F** (chunks 9–10): Protection-type table; duration figures; balance tests; robustness tables (distance, timeframe, combined); heterogeneity tables (demographic, geographic); mechanism details (GDELT, severity figure).

## Notable Cross-References
- Introduction previews 1.5–2.0 pp and 29–38% decline → Section 6 (Table `tab:event_study`, Figure `fig:event_arson`).
- Abstract cites "~130,000 applicants (2016–2018)" → Section 4 (13,0000 applicants in event-study estimation sample), distinct from the larger (`\descN`=TBD) descriptive sample.
- Section 2 (severity prediction) → Appendix F / Figure `fig:severity_event` (not in main body, but mechanisms section still presents severity interaction).
- Section 5.3 (balance tests) → Appendix C / Table `tab:balance`, Figure `fig:balance`, Table `tab:balance_predicted`.
- Section 6 (robustness) → Appendix D / Tables `tab:robustness_distance`, `tab:robustness_timeframe`, `tab:robustness_combined`.
- Section 6.2 (heterogeneity) → Appendix E / Tables `tab:split_demo`, `tab:split_geo`.
- Intro preview: "Effects of similar magnitude persist in months 8–9 but are not individually statistically significant" — but BOTE uses months 6–9 to compute 5.6 pp cumulative.
- Many descriptive numerical claims in Section 4 and the abstract rely on placeholders `\descN`, `\descYearSixteenSeventeen`, `\descArsonCount`, etc., all currently `[TBD]` (FDZ data not yet arrived).
- Abstract references "approximately 130,000 applicants (2016–2018)" while §5/§6 refer to ~130,000 in the event-study estimation sample and a different "collapsed sample" (baseline 4.5% vs 5.2%).
