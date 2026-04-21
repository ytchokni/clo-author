# Table Audit: `tbl_desc_appl.tex` (Descriptive Statistics: Asylum Applications)

**Date:** 2026-04-21
**Reviewer:** review-tables-figures (execution phase, SEVERITY: HIGH)
**Artifacts audited:**
- `/Users/yogamtchokni/Projects/jmp-paper/.worktrees/fdz-integration-202604/paper/tables/tbl_desc_appl.tex`
- `/Users/yogamtchokni/Projects/jmp-paper/.worktrees/fdz-integration-202604/paper/main.tex` lines 282–293 (prose + float) and lines 54–58 (descriptive macros)
- `/Users/yogamtchokni/Projects/jmp-paper/scripts/transfer_out/20260414_transfer_out/log/19_descriptive_treatment.log`

## Summary Assessment
**Adequate, ready for compile with one moderate issue and two cosmetic issues.** Every numeric cell ties back to the source log. Booktabs compliance is clean. Panel structure follows the project standard. The main gap is note content density — the current note paragraph would benefit from clearer definitions of key objects (tau, event window, "risk set"), but nothing is factually wrong.

## Per-Item Verdict

| # | Item | Verdict |
|---|------|---------|
| 1 | Self-contained caption + notes | PASS (with moderate suggestion) |
| 2 | Numeric fidelity vs. log | PASS |
| 3 | Panel structure formatting | PASS |
| 4 | Panel C `\multicolumn` use | PASS |
| 5 | Completeness of sample-construction story | PASS (with moderate suggestion) |
| 6 | Cross-references (no orphans) | PASS |
| 7 | Booktabs compliance | PASS |
| 8 | Consistency with Figure 2 caption | PASS |

## Numeric fidelity — line-by-line cross-check

| Table row | Table value (PM / persons) | Log line | Log value | Match |
|-----------|---------------------------|----------|-----------|-------|
| Raw panel | 5,057,154 / 210,715 | L26, L29 | 5,057,154 / 210,715 | yes |
| After tau ≤ 12 | 2,528,568 / 210,714 | L38, L41 | 2,528,568 / 210,714 | yes |
| Decision years 2016–2018 | 2,077,182 / 207,438 | L50, L53 | 2,077,182 / 207,438 | yes |
| Event window [-5,+10] or nevertreated | 1,187,918 / 159,213 | L68, L71 | 1,187,918 / 159,213 | yes |
| Risk-set estimation sample | 920,341 / 148,405 | L79, L82 | 920,341 / 148,405 | yes |
| Never-treated | 449,957 / 55,758 | L93–94 | 449,957 / 55,758 | yes |
| Not-yet-treated | 46,254 / 16,420 | L99–100 | 46,254 / 16,420 | yes |
| Treated | 407,955 / 85,717 | L105–106 | 407,955 / 85,717 | yes |
| Ever-treated offices | 30 | L143 | 30 | yes |
| Never-treated offices | 18 | L144 | 18 | yes |
| Total offices | 48 | L146 | 48 | yes |

All 33 cells match. INV-11 satisfied.

## Issues Found

### Issue 1 — Note paragraph under-defines key technical terms (Moderate)
- **Location:** `main.tex` L290
- **Problem:** Reader sees "tau ≤ 12 months" in Panel A row 2 but the note never defines tau. Similarly, the event window "[-5,+10]" appears in the table without the note explaining units (event months from first nearby arson) or the definition of "nearby" (within 25 km — appears only in Panel B row 3, not in notes). "Risk set" is defined in the note, but the phrase "at-risk for first positive decision" in the table would benefit from the note making the censoring rule explicit up front rather than in parentheses.
- **Why it matters:** A self-contained table has to survive being opened to the float page without section 4 prose. A referee flipping to page X will see tau, [-5,+10], and "first nearby arson within 25 km" without keys.
- **Fix:** Add to the note block (suggested insert after the source sentence): "tau denotes months since application; the event window is measured in calendar months relative to the first arson attack within 25 km of the processing branch office (k=0 is the attack month). Risk-set censoring: an applicant's spell ends at the month of the first positive decision; otherwise at the 12th month since application."
- **Priority:** Medium

### Issue 2 — Last sentence of prose at L282 ("largest country-of-origin group...") is orphaned (Moderate)
- **Location:** `main.tex` L282, last clause
- **Problem:** The sentence "The largest country-of-origin group in the sample is Syrian nationals, followed by Iraqi and Afghan applicants." appears immediately above the table but is not supported by anything in Panel A, B, or C. The original table version presumably included a nationality panel (hence the removed `tbl:desc_app_nationalities` label). The log does provide nationality breakdowns at L244–276, but they are not in the current table.
- **Why it matters:** Claim-without-evidence for a reader who looks at the table to verify the sentence. This is a minor INV-11 risk (numbers-in-text must match visible evidence).
- **Fix:** Either (a) remove the sentence, (b) reword to cite appendix if a nationality appendix table is planned, or (c) add a Panel D with the top 3 nationalities. Cleanest for a "compile now" state is (a).
- **Priority:** Medium

### Issue 3 — Row 2 Panel A uses "$\tau \leq 12$ months" but prose uses "within twelve months of filing" (Cosmetic)
- **Location:** `main.tex` L282 (prose) vs. `tbl_desc_appl.tex` L8 (table)
- **Problem:** Small notation inconsistency — table introduces tau without prose doing so. Given tau is never referenced again in the paper, prose wording is fine, but the table symbol is gratuitous.
- **Fix:** Replace `$\tau \leq 12$ months` in the table with `Within 12 months of filing` OR define tau in the note (see Issue 1 fix).
- **Priority:** Low

### Issue 4 — Column headers could split "Person-months" and "Unique persons" more cleanly (Cosmetic)
- **Location:** `tbl_desc_appl.tex` L4
- **Problem:** The two numeric columns are right-aligned via `r r`, but header row has no `\cmidrule`. Not a booktabs violation, just visual. Also no "(1)/(2)" column numbers — acceptable for a descriptive table per content-standards.md.
- **Fix:** None required. If you want emphasis, add a `\cmidrule(lr){2-3}` below the header; otherwise leave as-is.
- **Priority:** Low (ignore)

## Panel C multicolumn check (Item 4)
- Syntax at L19–21 (`& \multicolumn{2}{c}{30}` etc.) is correct. Because `\toprule`, `\midrule`, and `\bottomrule` are issued outside the panel (covering all three columns), the rules render as full-width lines. The `\multicolumn` only affects the data cells, not the rules. No visual artifact. PASS.
- Justification for collapsing: Panel C is a unit count at the office level (not a person or person-month count), so the "Person-months | Unique persons" header does not apply. Collapsing to a single centered column is the correct choice.

## Cross-references (Item 6)
- `\label{tbl:desc_app}` defined at L287. Referenced at L282 (`Table \ref{tbl:desc_app}`) — only one reference, no orphans.
- Grep for `desc_app_nationalities` across `paper/`: no matches. The forward reference has been cleanly removed.
- Minor style note: L282 uses `Table \ref{...}` rather than `\cref{...}`. The project standard (working-paper-format.md, writer-critic check) prefers `\cref{}`. Not blocking for this table specifically since the pattern is pervasive in `main.tex`, but flag for a paper-wide pass.

## Figure 2 consistency (Item 8)
- `main.tex` L468 caption: "Sample: \descN{} applicants observed over \descPersonMonths{} person-months"
- Macros expand to "148,405 applicants observed over 920,341 person-months" — matches Panel A row "Estimation sample: at-risk for first positive decision" (920,341 / 148,405) exactly. PASS. Because both float captions pull from the `\descN` / `\descPersonMonths` macros at L54–55, future edits remain synchronized.

## Ready-for-Compile Verdict

**GO for compile.** All numeric content is log-verified, booktabs rules are correct, panel structure follows content-standards.md, Panel C multicolumn renders cleanly, cross-references are clean, and the event-study caption is consistent with the table. The two moderate issues (note-paragraph definitions; orphan nationality sentence at L282) are content improvements, not compilation blockers. Address both before wider circulation but not required for this compile.

## Recommended next edits (post-compile)
1. Expand L290 note paragraph with tau, event-window, and 25 km radius definitions (Issue 1).
2. Decide on the nationality sentence at L282 — cut it, or promote the log's L244–276 nationality table to an appendix (Issue 2).
3. Paper-wide: migrate `Table \ref{...}` / `Table~\ref{...}` to `\cref{...}` for cleveref compliance (outside this audit's scope).
