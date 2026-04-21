# Research Journal — Political Violence and Bureaucratic Discretion

### 2026-04-21 — Orchestrator (planning)
**Phase:** Execution (paper revision, post-FDZ)
**Target:** `paper/main.tex` + tables, integration of FDZ transfer 2026-04-14
**Score:** N/A (plan only)
**Verdict:** Integration plan approved by user with four scope decisions: PPML → appendix only; residence (12, 18) held for next visit; SES → appendix descriptive only; worktree `.worktrees/` gitignored.
**Report:** `quality_reports/plans/2026-04-21_fdz-integration-202604.md`

### 2026-04-21 — Writer (Section 4 descriptive refresh)
**Phase:** Execution
**Target:** `paper/main.tex` (Section 4 + abstract + conclusion + Fig. 2 caption) and `paper/tables/tbl_desc_appl.tex`
**Score:** 91/100 (writer-critic, see below)
**Verdict:** Rebuilt descriptive table as three-panel sample-construction ladder, trimmed nine legacy `\descXxx` macros to the five supported by `19_descriptive_treatment.log`, reconciled sample-size references across four paper locations from the stale "130,000" to the log-backed 148,405.
**Report:** `SESSION_REPORT.md` (2026-04-21 entry), `quality_reports/fdz_202604_extracted_values.md`

### 2026-04-21 — writer-critic (Phase 1 review)
**Phase:** Execution (HIGH severity)
**Target:** Writer output above
**Score:** 91/100
**Verdict:** PASS at commit (≥80) and PR (≥90) thresholds. Numeric fidelity clean; scope discipline tight. Flagged seven issues: year-variable semantics (Issue 1, resolved to calendar-year), Panel B overlap (Issue 2), abstract 153 words (Issue 3), natbib/hyperref/cleveref pre-existing (Issues 4/5/6), 750k extrapolation scope (Issue 7).
**Report:** `quality_reports/2026-04-21_writer-critic_descriptive-integration.md`

### 2026-04-21 — figure-table-reviewer (Phase 1 review)
**Phase:** Execution (HIGH severity)
**Target:** `paper/tables/tbl_desc_appl.tex` + main.tex L282–293
**Score:** 8/8 audit items PASS
**Verdict:** GO for compile. All 33 numeric cells match the source log. Two moderate fixes recommended: expand L290 notes with definitions of τ / event window / 25km; cut or cite the orphan Syrian-nationals sentence at L282.
**Report:** `quality_reports/2026-04-21_figure-table-review_tbl-desc-appl.md`

### 2026-04-21 — Writer (critic-fix pass)
**Phase:** Execution
**Target:** `paper/main.tex` Section 4 prose, L280 & L290 notes, L581 conclusion; `paper/tables/tbl_desc_appl.tex` Panel A row 3
**Score:** Pending writer-critic re-review (not dispatched — pending user's call)
**Verdict:** Addressed four data-incorporation issues flagged by critics: (1) relabelled "After decision-year restriction" as "After sample-period restriction (calendar years 2016–2018)" after verifying against `05_recode_panel.do:53` that `year = yofd(dofm(year_month))` is observation-month calendar year; (2) rewrote Section 4 prose to partition person-months (not persons) and explicitly note the not-yet-treated/treated overlap; (3) expanded table note to define τ, event window, 25km radius, and risk-set censoring rule; (4) clarified the conclusion's 750k back-of-envelope as "applicants satisfying the same sample restrictions" rather than the registry universe. Pre-existing preamble items (natbib, hyperref/cleveref, manual `\ref`) deferred to scheduled cleanup pass per plan.

### 2026-04-21 17:30 — coder (revision round 1)
**Phase:** Execution
**Target:** scripts/analysis/1_extract_results.py, 2_generate_plots.py, 3_generate_tables.py, parsers.py, _paths.py
**Score:** N/A (awaiting coder-critic re-review)
**Verdict:** Cleared all 6 Major + 7 Minor findings from 2026-04-21 coder-critic review. INV-12/13/15/18 pass static grep. INV-16 has one residual violation: `../logs/...` literal strings in `1_extract_results.py:245-246` and `3_generate_tables.py:727-728` (log-dir fallback logic not yet migrated to `_paths`). Path migration otherwise complete: outputs anchored to paper/figures/event_study/, paper/tables/, data/results/regression_results/. Ready for coder-critic round 2.
**Report:** quality_reports/plans/2026-04-21_coder-critic-fixes.md
**Report:** Same file (this journal) and SESSION_REPORT 2026-04-21 entry
