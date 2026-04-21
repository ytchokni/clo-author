# FDZ Transfer 2026-04-14 — Extracted Values

Working artifact anchoring every FDZ-derived number to its source log. Referenced by the descriptive-refresh commit and by subsequent integration passes.

---

## 19_descriptive_treatment.log

Source: `scripts/transfer_out/20260414_transfer_out/log/19_descriptive_treatment.log`

### Section A — Sample construction ladder

| Step | Person-months | Unique persons |
|------|---------------|----------------|
| Raw panel | 5,057,154 | 210,715 |
| After `time_since_app > max_dur` drop (τ ≤ 12 months) | 2,528,568 | 210,714 |
| After year restriction (2016–2018) | 2,077,182 | 207,438 |
| After event-window OR never-treated | 1,187,918 | 159,213 |
| Risk-set (`risk_acce == 1`) | 920,341 | 148,405 |

### Treatment assignment in risk-set sample

| Group | Person-months | Unique persons |
|-------|---------------|----------------|
| Never-treated (`nevertreat == 1`) | 449,957 | 55,758 |
| Not-yet-treated (`event_time < 0 & nevertreat == 0`) | 46,254 | 16,420 |
| Treated (`event_time > 0 & nevertreat == 0`) | 407,955 | 85,717 |

### Branch offices

- Treated within sample: **30** (62.5%)
- Never-treated within sample: **18** (37.5%)
- Total: **48**

### Section B — Top nationalities (applicant-level, yr_app-indexed)

Applicant-level merge: 162,317 persons (before risk-set filter).

Top-8 nationalities × 4 years × {n_person, dec_acce, dec_fluc, dec_acce3/6/12/24}: see log L244–335. Syria dominates (70k+ applicants 2015–2018 across included nationalities); other large groups are Iraq, Afghanistan, Iran, Eritrea. Groups included as distinct: 163 Türkei, 224 Eritrea, 232 Nigeria, 423 Afghanistan, 438 Irak, 439 Iran, 475 Syrien. Everything else collapsed to groups=0 ("other").

**Limitations of this log for descriptive table purposes:**
- Uses `yr_app` (application year), not decision year. The paper's narrative refers to decision year.
- Does not produce gender / age / Muslim-majority / under-18 / protection-type-share tabulations.
- Does not produce the arson count from the interpellation dataset.

---

## Not extracted in this pass (deferred to next session)

The following logs are present but values have not been transcribed into this file yet. They feed Steps 3–9 of the integration plan.

- **06_ols_specification.log** → event-study coefficients for `table1_main_results.tex`
- **07_news_specification.log** → news-intensity interactions (Appendix)
- **09_rob_distances.log** → 10/25/50 km distance-threshold robustness
- **10_rob_timeframe.log** → year-cutoff robustness
- **11_rob_max_duration.log** → 18m/24m window robustness + `dec_fluc` companion spec
- **12_residence_treatment.log** → **HELD** pending AGS crosswalk (next visit)
- **13_did_model.log** → split-sample DiD + new full-sample row
- **14_balancing.log** → balance tests with N + mean dep var
- **15_stacking.log** → Baker-style stacking DiD; Sun/Abraham skipped (`avar` missing)
- **17_wild_bootstrap.log** → FWL residualization + Rademacher wild bootstrap (1000 reps, seed 12345)
- **18_placebo_residence.log** → **HELD** pending AGS crosswalk
- **20_ppml_specification.log** → PPML robustness (appendix table only, per user decision)
- **21_descriptive_ses.log** → schooling / apprenticeship / university match rates (appendix)

---

## Known issues flagged in FDZ visit

Source: `scripts/transfer_out/20260414_transfer_out/notes.txt`

1. **AGS crosswalk missing** — residence-level county mapping was unavailable at the FDZ. Affects `12_residence_treatment` and `18_placebo_residence`; both held for next visit.
2. **`avar` package missing** — Sun/Abraham via `eventstudyinteract` requires `avar`; that package was not available. Baker et al. stacking ran fine.
3. **`00_attrition_2023.do`** — planned separate-account attrition test did not produce a log; re-run at next visit.
