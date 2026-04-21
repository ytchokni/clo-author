# FDZ Visit Guide
**Paper**: Political Violence and Bureaucratic Discretion
**Last visit**: 2026-03-10
**Next visit**: TBD
**Programs prepared**: 2026-03-31

---

## At the FDZ

### Step 1: Setup
1. Copy `prog/` and `data/` from transfer to project directory
2. Open `00_master.do` → update line 63: replace `YYYYMMDD` with today's date
3. Check packages: `which reghdfe`, `which boottest`, `which unique`, `which eventstudyinteract`

### Step 2: Run
1. Set `global test = 1` → `do prog/00_master.do` → scan for `r(` errors
2. If clean: set `global test = 0` → `do prog/00_master.do` (full run, ~30–60 min)
3. After master: `do prog/00_attrition_2023.do` (separate, not in master)

### Step 3: Check logs
- [ ] **06a**: All 6 columns have coefficients? Column 3 not blank?
- [ ] **13**: "Baseline DiD Results" block present? `p_smale`/`p_sfem` distinct? "Nationality-Specific Results" block present?
- [ ] **15**: reghdfe ran without errors? Stacking coefficient ≈ main TWFE (-0.009)?
- [ ] **17**: FWL coefficients match full model? Peak bootstrap p < 0.10? Pre-trend joint p > 0.10?
- [ ] **18**: NO significant post-treatment effects? k_event_time diagnostic ok?
- [ ] **19**: Section 0 duplicates == 0? Sample sizes match paper? T-test p > 0.10? All cells ≥ 3 persons?
- [ ] **00_attrition_2023**: Table produced? No extreme outliers?

### Step 4: Transfer out
1. Create `transfer/YYYYMMDD_Tchokni_transfer_out/`
2. Copy all `.log` + `.do` files into it
3. Check: no cell < 3 persons in any tabulation
4. Request Ergebnisprüfung

### If something fails
- **01–05**: STOP, fix on-site (everything depends on the panel)
- **06a–19**: SKIP, continue (independent programs)
- **boottest missing**: exits with error message — request installation before visit
- **eventstudyinteract missing**: Sun/Abraham section skips silently

---

## Transfer-In

**New data** (upload via ALWIS 1 week before):
- `bkz_ags_crosswalk_azr.csv` + `Beschreibung.txt`

**Package request** (email FDZ 2 weeks before):
- `boottest` (not pre-installed; everything else is)

**Programs** (17 new/modified .do files in `Code/transfer_in/next_visit/prog/`):

| Program | Change |
|---------|--------|
| `00_master.do` | Added programs 15–19, updated log path |
| `utils.do` | `save_summary_stats` accepts `event_var()` |
| `11_rob_max_duration.do` | Added `dec_fluc` estimation block |
| `13_did_model.do` | 5 bug fixes + full-sample DiD row + nationality esttab |
| `14_balancing.do` | Added N + mean dep var, fixed sample reference |
| `15_stacking.do` | `areg` → `reghdfe`, `${data}/` save path, Sun/Abraham option |
| `17_wild_bootstrap.do` | **NEW**: Wild bootstrap via Frisch-Waugh residualization |
| `18_placebo_residence.do` | **NEW**: Residence-attack placebo |
| `19_descriptive_treatment.do` | **NEW**: Descriptive stats (6 sections) |
| `00_attrition_2023.do` | **NEW**: Selective attrition test (2023 snapshot) |
| `00_attrition_2021.do` | **NEW**: Attrition test (2021 snapshot, separate account) |

**Not transferred** (unchanged or trivial, already on FDZ machine):
`01`–`04`, `05`, `06a`, `06_ppml`, `07`, `09`, `10`, `12`

---

## Execution Order

`do prog/00_master.do` runs everything except `00_attrition_*.do`.

| # | Program | What it does | Status | If fails |
|---|---------|-------------|--------|----------|
| — | `utils.do` | Helper programs + bkz mappings | Unchanged | Blocks all |
| 01 | `01_asyl_applications.do` | Asylum applications from raw AZR | Unchanged | Blocks 02–05 |
| 02 | `02_cty_assignment.do` | Residence counties | Unchanged | Blocks 03 |
| 03 | `03_code_variables.do` | Socio-demographics, subsamples | Unchanged | Blocks 05 |
| 04 | `04_recode_treatment.do` | Balanced treatment panels | Unchanged | Blocks 05 |
| 05 | `05_recode_panel.do` | Person × month panel | Modified | Blocks 06a–19 |
| 06a | `06a_ols_specification.do` | Main event study (OLS) | Modified | Skip |
| 07 | `07_news_specification.do` | News/intensity interactions | Modified | Skip |
| 09 | `09_rob_distances.do` | Distance robustness | Unchanged | Skip |
| 10 | `10_rob_timeframe.do` | Timeframe robustness | Modified | Skip |
| 11 | `11_rob_max_duration.do` | Duration robustness + **dec_fluc** | Modified | Skip |
| 12 | `12_residence_treatment.do` | Residence event study | Unchanged | Skip |
| 13 | `13_did_model.do` | DiD splits — **5 fixes + full-sample row** | Modified | Skip |
| 14 | `14_balancing.do` | Balance tests — **N + mean dep var** | Modified | Skip |
| 15 | `15_stacking.do` | **NEW**: Stacking DiD + Sun/Abraham | New | Skip |
| 17 | `17_wild_bootstrap.do` | **NEW**: Wild bootstrap (FWL) | New | Skip |
| 18 | `18_placebo_residence.do` | **NEW**: Residence placebo | New | Skip |
| 19 | `19_descriptive_treatment.do` | **NEW**: Descriptive stats | New | Skip |
| 06 | `06_ppml_specification.do` | PPML alternative | Modified | Skip |
| — | `00_attrition_2023.do` | **NEW**: Attrition test | Separate | Manual |

---

## New Results and Where They Go

| Log | What's new | Paper location |
|-----|-----------|----------------|
| `15_stacking.log` | Baker et al. stacking DiD + optional Sun/Abraham IW | Appendix table, Section 5 paragraph |
| `17_wild_bootstrap.log` | Bootstrap p-values for peak months + joint pre-trend test (Frisch-Waugh) | Table 1 footnote |
| `18_placebo_residence.log` | Residence-attack placebo — should show NO effect | Section 5 or Appendix |
| `19_descriptive_treatment.log` | Sample construction, office comparison, top nationalities, monthly rates, conditional N, group composition | Section 3, Section 4, Appendix |
| `00_attrition_2023.log` | County × year × nationality counts for differential attrition test | Section 3 or Appendix |
| `06a_ols_specification.log` | Re-run on current data for consistency | — |
| `13_did_model.log` | Full-sample DiD row, fixed standardization, nationality results | Tables 2–3 |

---

## Transfer-Out Checklist

```
Must-transfer:
  15_stacking.log
  17_wild_bootstrap.log
  18_placebo_residence.log
  19_descriptive_treatment.log
  13_did_model.log
  00_attrition_2023.log
  00_attrition_2021.log          (separate account)

Should-transfer:
  06a_ols_specification.log
  14_balancing.log
  11_rob_max_duration.log
  09_rob_distances.log
  10_rob_timeframe.log
  07_news_specification.log
  12_residence_treatment.log
  06_ppml_specification.log
```

Tables/figures generated locally from logs — no .tex/.png transfer needed.

---

## After the Visit

Copy logs to `Code/logs/YYYYMMDD_transfer_out/log/`, then:
```bash
cd Code/analysis
python 1_extract_results.py    # CSVs
python 2_generate_plots.py     # figures
python 3_generate_tables.py    # LaTeX tables
```

Update paper text:
- Treated office count + sample construction (from `19_descriptive_treatment.log`)
- Bootstrap p-values footnote (from `17_wild_bootstrap.log`)
- Stacking paragraph (from `15_stacking.log`)
- Placebo result (from `18_placebo_residence.log`)

---

## Disclosure Control

Per Richtlinien 3.5e:
- All cell values ≥ 3 **persons** (Personenanzahl, not observations)
- Person counts must accompany all statistics
- `19_descriptive_treatment.do` reports `n_persons` alongside all outputs and flags cells < 3
- Regression tables pass automatically (no cell counts)
- Before transfer: scan logs for any count < 3 in `tab`/`list` output
