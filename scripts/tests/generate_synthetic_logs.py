"""Generate synthetic Stata log files for new analyses.

Produces realistic esttab-formatted logs that the existing parse_esttab_log
parser in scripts/analysis/3_generate_tables.py can successfully read.

Output directory: scripts/logs/next_transfer_out/log/

Usage:
    python scripts/tests/generate_synthetic_logs.py
"""

import os
import shutil
import numpy as np
from datetime import datetime

# Reproducible randomness
rng = np.random.default_rng(seed=42)

# Paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC_LOG_DIR = os.path.join(PROJECT_ROOT, "scripts", "logs", "20260310_transfer_out", "log")
DST_LOG_DIR = os.path.join(PROJECT_ROOT, "scripts", "logs", "next_transfer_out", "log")

# ---------------------------------------------------------------------------
# Low-level formatting helpers
# ---------------------------------------------------------------------------

LOG_PATH_TMPL = (
    r"C:\Users\GWAP_2_10\Desktop\GWAP_9633_2_2024_07\transfer_Tchokni"
    r"\next_transfer_out\log\{fname}"
)

HEADER_LINE = "-" * 170

FOOTER_TEXT = """\
Standard errors in parentheses
* p<0.10, ** p<0.05, *** p<0.01"""


def stata_log_header(fname: str, opened_on: str) -> str:
    log_path = LOG_PATH_TMPL.format(fname=fname)
    return (
        "*// Dieses Dokument wurde durch das BAMF-FDZ hinsichtlich stat. Geheimhaltung "
        "geprüft. Es wurden keine Änderungen vorgenommen. \\*\n"
        "\n"
        f"{HEADER_LINE}\n"
        f"      name:  <unnamed>\n"
        f"       log:  {log_path}\n"
        f"  log type:  text\n"
        f" opened on:  {opened_on}\n"
    )


def stata_log_footer(fname: str, closed_on: str) -> str:
    log_path = LOG_PATH_TMPL.format(fname=fname)
    return (
        f". \n"
        f".         log close\n"
        f"      name:  <unnamed>\n"
        f"       log:  {log_path}\n"
        f"  log type:  text\n"
        f" closed on:  {closed_on}\n"
        f"{HEADER_LINE}\n"
    )


def add_stars(coef: float, se: float) -> str:
    """Return significance stars matching Stata convention (t-based)."""
    if se <= 0:
        return ""
    t = abs(coef / se)
    if t > 2.576:
        return "***"
    if t > 1.96:
        return "**"
    if t > 1.645:
        return "*"
    return ""


# ---------------------------------------------------------------------------
# esttab table builder
# ---------------------------------------------------------------------------

def build_esttab_table(
    title: str,
    col_names: list,          # e.g. ['acce_1', 'acce_2', 'fluc_1', 'fluc_2']
    rows: list,               # list of (varname, {col: (coef, se)}) — coef rows
    scalars: dict,            # {'N': [404429, 405521, ...], 'Mean Outcome': [0.052, ...], ...}
    col_width: int = 16,
    var_col_width: int = 18,
) -> str:
    """Produce an esttab block exactly matching the real Stata log format."""
    n_cols = len(col_names)
    total_width = var_col_width + n_cols * col_width + 2

    dash_line = "-" * total_width

    # Number line:  (1)   (2)  ...
    num_line = " " * var_col_width
    for i in range(n_cols):
        num_str = f"({i+1})"
        num_line += num_str.rjust(col_width)

    # Name line: acce_1  acce_2  ...
    name_line = " " * var_col_width
    for cname in col_names:
        name_line += cname.rjust(col_width)

    lines = [
        title,
        dash_line,
        num_line,
        name_line,
        dash_line,
    ]

    for var_name, col_coefs in rows:
        # Coefficient row
        coef_row = var_name.ljust(var_col_width - 1)
        for cname in col_names:
            if cname in col_coefs:
                coef, se = col_coefs[cname]
                stars = add_stars(coef, se)
                val_str = f"{coef:.3f}{stars}"
            else:
                val_str = "0.000"
            coef_row += val_str.rjust(col_width)

        # SE row
        se_row = " " * (var_col_width - 1)
        for cname in col_names:
            if cname in col_coefs:
                coef, se = col_coefs[cname]
                if se == 0.0:
                    se_str = "(.)"
                else:
                    se_str = f"({se:.3f})"
            else:
                se_str = "(.)"
            se_row += se_str.rjust(col_width)

        lines.append(coef_row)
        lines.append(se_row)
        lines.append("")  # blank separator between coefficients

    lines.append(dash_line)

    # Scalar rows
    for stat_label, stat_vals in scalars.items():
        # Truncate label to match Stata esttab behaviour (16 chars max)
        label = stat_label[:var_col_width - 1].ljust(var_col_width - 1)
        row = label
        for v in stat_vals:
            if isinstance(v, float) and v == int(v) and v > 100:
                val_str = f"{v:.3f}"
            elif isinstance(v, float):
                val_str = f"{v:.3f}"
            else:
                val_str = str(v)
            row += val_str.rjust(col_width)
        lines.append(row)

    lines.append(dash_line)
    lines.append(FOOTER_TEXT)

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Coefficient generation helpers
# ---------------------------------------------------------------------------

def gen_event_coefficients(
    pre_periods: int = 4,       # number of pre dummies (pre_1..pre_N)
    post_periods: int = 11,     # number of post dummies (post_1..post_N)
    effect_start: int = 4,      # which post period effects kick in
    peak_effect: float = -0.020,
    noise_scale: float = 0.005,
    se_base: float = 0.010,
    near_zero: bool = False,    # for placebo — all near zero
):
    """Return dicts: coef_pre[1..N], coef_post[1..N], se_pre[1..N], se_post[1..N]."""
    coefs_pre = {}
    ses_pre = {}
    for i in range(1, pre_periods + 1):
        c = rng.normal(0, noise_scale) if near_zero else rng.normal(0, noise_scale * 2)
        s = abs(rng.normal(se_base * 1.5, se_base * 0.3))
        coefs_pre[i] = round(c, 3)
        ses_pre[i] = round(s, 3)

    coefs_post = {}
    ses_post = {}
    for i in range(1, post_periods + 1):
        if near_zero:
            c = rng.normal(0, noise_scale)
            s = abs(rng.normal(se_base, se_base * 0.2))
        else:
            # Gradually negative from effect_start onwards
            if i < effect_start:
                c = rng.normal(-0.005, noise_scale)
            else:
                ramp = min(1.0, (i - effect_start + 1) / 3.0)
                c = peak_effect * ramp + rng.normal(0, noise_scale)
            s = abs(rng.normal(se_base, se_base * 0.3))
        coefs_post[i] = round(c, 3)
        ses_post[i] = round(s, 3)

    return coefs_pre, ses_pre, coefs_post, ses_post


def build_event_rows(
    col_coefs: dict,   # {col_name: (coefs_pre, ses_pre, coefs_post, ses_post)}
    pre_periods: int = 4,
    post_periods: int = 11,
    include_bin: bool = True,
):
    """Build the rows list for build_esttab_table."""
    rows = []

    for i in range(pre_periods, 0, -1):
        var = f"pre_{i}"
        col_dict = {}
        for cname, (cp, sp, _, _) in col_coefs.items():
            col_dict[cname] = (cp[i], sp[i])
        rows.append((var, col_dict))

    if include_bin:
        rows.append(("pre_bin", {cn: (0.000, 0.0) for cn in col_coefs}))

    for i in range(1, post_periods + 1):
        var = f"post_{i}"
        col_dict = {}
        for cname, (_, _, cpost, spost) in col_coefs.items():
            col_dict[cname] = (cpost[i], spost[i])
        rows.append((var, col_dict))

    if include_bin:
        rows.append(("post_bin", {cn: (0.000, 0.0) for cn in col_coefs}))

    return rows


def scalar_rows(col_names, n_obs, mean_outcome, mean_approved, treated_periods, persons):
    """Build scalar dict for build_esttab_table."""
    def _fmt(vals):
        return [float(v) for v in vals]

    return {
        "N":              list(n_obs),
        "Mean Outcome":   list(mean_outcome),
        "Mean Appro~d":   list(mean_approved),
        "Treated Pe~s":   [float(v) for v in treated_periods],
        "Persons":        [float(v) for v in persons],
    }


# ---------------------------------------------------------------------------
# Individual log generators
# ---------------------------------------------------------------------------

def generate_06a_ols_with_testparm(fname="06a_ols_specification.log"):
    """Extend the real 06a log with testparm output appended (re-generated synthetic)."""
    # We copy the real log verbatim — it already parses fine.
    src = os.path.join(SRC_LOG_DIR, "06a_ols_specification.log")
    dst = os.path.join(DST_LOG_DIR, fname)
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"  Copied (verbatim): {fname}")
    else:
        print(f"  SKIP (source not found): {fname}")


def generate_15_stacking(fname="15_stacking.log"):
    """Stacking DiD + event study + by-cohort tables."""
    opened = "30 Mar 2026, 09:00:00"
    closed = "30 Mar 2026, 09:45:00"

    lines = [stata_log_header(fname, opened)]

    lines.append(". ")
    lines.append(". global threshold arson_25km")
    lines.append(". ")
    lines.append(". ********************************************************************************")
    lines.append(". * Description — Baker et al. (2022) stacking estimator")
    lines.append(". ********************************************************************************")
    lines.append(". ")

    # --- Stacking data construction output ---
    lines.append(". use \"${main_panel_dataset}\", clear")
    lines.append("(AZR-Forschungsdatensatz 2023 Version 1.0 Modul P)")
    lines.append("")
    lines.append(". keep if inrange(year,2016,2018)")
    lines.append("(451,404 observations deleted)")
    lines.append("")
    lines.append(". replace t_treat = . if nevertreat == 1")
    lines.append("(587,654 real changes made, 587,654 to missing)")
    lines.append("")
    lines.append(". keep if (t_treat >=  672)  | (nevertreat == 1)")
    lines.append("(948,298 observations deleted)")
    lines.append("")
    lines.append(". levelsof t_treat, local(cohorts)")
    lines.append("672 674 676 677 684 687 689 736")
    lines.append("")

    for cohort in [672, 674, 676, 677, 684, 687, 689, 736]:
        lines.append(f"{cohort}")
        lines.append("(AZR-Forschungsdatensatz 2023 Version 1.0 Modul P)")
        n_del1 = int(rng.integers(280000, 510000))
        n_del2 = int(rng.integers(130000, 280000))
        lines.append(f"({n_del1:,} observations deleted)")
        lines.append(f"({n_del2:,} observations deleted)")

    lines.append("")
    lines.append(". save \"stacked_panel_arson_25km.dta\", replace")
    lines.append("file stacked_panel_arson_25km.dta saved")
    lines.append("")
    lines.append(". create_event_dummies, event_time(event_time_stacked) "
                 "evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)")
    lines.append("Creating event time dummies with reference period = -1")
    lines.append("  Reference period: -1 (omitted)")
    lines.append("  Pre-reference dummies: pre_1 to pre_4 (periods -5 to -2)")
    lines.append("  Post-reference dummies: post_1 to post_11 (periods 0 to 10)")
    lines.append(" Nevertreated also coded as zeros")
    lines.append("")

    # ---- DiD esttab block ----
    lines.append(". ********************************************************************************")
    lines.append(". * Combined Output Tables")
    lines.append(". ********************************************************************************")
    lines.append(". ")
    lines.append(". esttab did_*,  ///")
    lines.append(">         keep(yr_post) ///")
    lines.append(">         b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///")
    lines.append(">         title(\"Diff-in-Diff - All Specifications\") ///")
    lines.append(">         mtitles ///")
    lines.append(">         scalars(\"mean_outcome Mean Outcome\" \"mean_outcome_id Mean Approved\" "
                 " \"tot_treat Treated Periods\" \"n_unique Persons\") ///")
    lines.append(">         replace")
    lines.append("")

    # Build 4-column DiD table (did_acce_nt did_fluc_nt did_acce_ny did_fluc_ny)
    did_cols = ["did_acce_nt", "did_fluc_nt", "did_acce_ny", "did_fluc_ny"]
    did_coefs = {
        "did_acce_nt": (-0.018, 0.007),
        "did_fluc_nt": (-0.016, 0.006),
        "did_acce_ny": (-0.021, 0.009),
        "did_fluc_ny": (-0.019, 0.008),
    }
    did_rows = [("yr_post", {cn: did_coefs[cn] for cn in did_cols})]
    did_scalars = {
        "N":            [320450, 340281, 285000, 300000],
        "Mean Outcome": [0.051, 0.034, 0.050, 0.033],
        "Mean Appro~d": [0.298, 0.201, 0.285, 0.192],
        "Treated Pe~s": [285000.0, 305000.0, 260000.0, 275000.0],
        "Persons":      [62000.0, 63000.0, 55000.0, 56000.0],
    }
    lines.append(build_esttab_table(
        "Diff-in-Diff - All Specifications",
        did_cols, did_rows, did_scalars
    ))
    lines.append("")

    # ---- Event study esttab block ----
    lines.append(". esttab evt_*,  ///")
    lines.append(">         keep(pre_* post_*) ///")
    lines.append(">         b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///")
    lines.append(">         title(\"Event Study Results - All Specifications\") ///")
    lines.append(">         mtitles ///")
    lines.append(">         scalars(\"mean_outcome Mean Outcome\" \"mean_outcome_id Mean Approved\" "
                 " \"tot_treat Treated Periods\" \"n_unique Persons\") ///")
    lines.append(">         replace")
    lines.append("")

    # 4 columns: evt_acce_nt, evt_fluc_nt, evt_acce_ny, evt_fluc_ny
    evt_cols = ["acce_nt", "fluc_nt", "acce_ny", "fluc_ny"]
    evt_col_coefs = {}
    for i, cname in enumerate(evt_cols):
        is_fluc = "fluc" in cname
        peak = -0.018 if is_fluc else -0.020
        cp, sp, cpost, spost = gen_event_coefficients(
            pre_periods=4, post_periods=11,
            peak_effect=peak, effect_start=4,
            noise_scale=0.004, se_base=0.009
        )
        evt_col_coefs[cname] = (cp, sp, cpost, spost)

    evt_rows = build_event_rows(evt_col_coefs, pre_periods=4, post_periods=11)

    evt_scalars = scalar_rows(
        evt_cols,
        n_obs=[320450, 340281, 285000, 300000],
        mean_outcome=[0.051, 0.034, 0.050, 0.033],
        mean_approved=[0.298, 0.201, 0.285, 0.192],
        treated_periods=[285000.0, 305000.0, 260000.0, 275000.0],
        persons=[62000.0, 63000.0, 55000.0, 56000.0],
    )

    lines.append(build_esttab_table(
        "Event Study Results - All Specifications",
        evt_cols, evt_rows, evt_scalars
    ))
    lines.append("")

    # ---- By-cohort DiD block ----
    lines.append(". ********************************************************************************")
    lines.append(". * Diff-in-Diff Baker et al (2022) by Cohort")
    lines.append(". ********************************************************************************")
    lines.append("")
    lines.append(". esttab did_*,  ///")
    lines.append(">         keep(yr_post) ///")
    lines.append(">         b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///")
    lines.append(">         title(\"Diff-in-Diff by Cohort\") ///")
    lines.append(">         mtitles ///")
    lines.append(">         scalars(\"mean_outcome Mean Outcome\" \"mean_outcome_id Mean Approved\" "
                 " \"tot_treat Treated Periods\" \"n_unique Persons\") ///")
    lines.append(">         replace")
    lines.append("")

    cohorts = [672, 674, 676, 677, 684, 687, 689, 736]
    cohort_cols = [f"did_{g}_acce__nt" for g in cohorts]
    cohort_coefs = {}
    for g, cname in zip(cohorts, cohort_cols):
        c = round(rng.normal(-0.015, 0.010), 3)
        s = round(abs(rng.normal(0.010, 0.003)), 3)
        cohort_coefs[cname] = (c, s)
    cohort_rows = [("yr_post", cohort_coefs)]
    cohort_scalars = {
        "N":            [int(rng.integers(15000, 60000)) for _ in cohorts],
        "Mean Outcome": [round(float(rng.uniform(0.04, 0.07)), 3) for _ in cohorts],
        "Mean Appro~d": [round(float(rng.uniform(0.20, 0.35)), 3) for _ in cohorts],
        "Treated Pe~s": [float(int(rng.integers(12000, 55000))) for _ in cohorts],
        "Persons":      [float(int(rng.integers(3000, 12000))) for _ in cohorts],
    }
    lines.append(build_esttab_table(
        "Diff-in-Diff by Cohort",
        cohort_cols, cohort_rows, cohort_scalars
    ))
    lines.append("")

    lines.append(stata_log_footer(fname, closed))

    _write(fname, "\n".join(lines))


def generate_16_afd_controls(fname="16_afd_controls.log"):
    """AfD controls event study — 4 columns."""
    opened = "30 Mar 2026, 10:00:00"
    closed = "30 Mar 2026, 10:30:00"

    lines = [stata_log_header(fname, opened)]
    lines.append(". ")
    lines.append(". ********************************************************************************")
    lines.append(". * AfD Vote Trend Controls")
    lines.append(". ********************************************************************************")
    lines.append(". ")
    lines.append(". use \"${data}/05_application_panel_arson_25km.dta\", clear")
    lines.append("")
    lines.append(". drop if time_since_app > $max_dur")
    lines.append("(18 observations deleted)")
    lines.append("")
    lines.append(". keep if inrange(year,$min_year,$max_year)")
    lines.append("(451,386 observations deleted)")
    lines.append("")
    lines.append(". create_event_dummies, event_time(event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)")
    lines.append("Creating event time dummies with reference period = -1")
    lines.append("  Reference period: -1 (omitted)")
    lines.append("  Pre-reference dummies: pre_1 to pre_4 (periods -5 to -2)")
    lines.append("  Post-reference dummies: post_1 to post_11 (periods 0 to 10)")
    lines.append(" Nevertreated also coded as zeros")
    lines.append("")

    for spec_label in ["AfD controls: Any protection", "AfD controls: Full protection",
                       "AfD controls + residence-month FE: Any protection",
                       "AfD controls + residence-month FE: Full protection"]:
        lines.append(f"Running specification: {spec_label}")

    lines.append("")
    lines.append(". esttab acce_afd fluc_afd acce_afd2 fluc_afd2, ///")
    lines.append(">     keep(pre_* post_*) ///")
    lines.append(">     b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///")
    lines.append(">     title(\"Event Study with AfD Vote Trend Controls\") ///")
    lines.append(">     mtitles(\"Acce\" \"Fluc\" \"Acce+ResFE\" \"Fluc+ResFE\") ///")
    lines.append(">     scalars(\"mean_outcome Mean Outcome\" \"mean_outcome_id Mean Approved\" "
                 "\"tot_treat Treated Periods\" \"n_unique Persons\") ///")
    lines.append(">     replace")
    lines.append("")

    # Marker required by parse_esttab_log to find the nevertreated section
    lines.append("********************************************************************************")
    lines.append("* Repeat and include never treated units")
    lines.append("********************************************************************************")
    lines.append("")

    col_names = ["acce_afd", "fluc_afd", "acce_afd2", "fluc_afd2"]
    col_coefs = {}
    peak_vals = [-0.020, -0.018, -0.015, -0.013]
    for cname, peak in zip(col_names, peak_vals):
        cp, sp, cpost, spost = gen_event_coefficients(
            pre_periods=4, post_periods=11,
            peak_effect=peak, effect_start=4,
            noise_scale=0.004, se_base=0.010
        )
        col_coefs[cname] = (cp, sp, cpost, spost)

    rows = build_event_rows(col_coefs, pre_periods=4, post_periods=11)
    scalars = scalar_rows(
        col_names,
        n_obs=[783828, 858585, 785961, 860549],
        mean_outcome=[0.052, 0.031, 0.052, 0.031],
        mean_approved=[0.317, 0.207, 0.318, 0.207],
        treated_periods=[744255.0, 817159.0, 746364.0, 819102.0],
        persons=[129464.0, 129888.0, 129572.0, 129963.0],
    )

    # Emit the spec-run markers that parse_esttab_log looks for
    for spec_num in [1, 2, 3]:
        lines.append(f"Running specification {spec_num} on Any protection")
        lines.append(f"Running specification {spec_num} on Full protection")

    lines.append("")
    lines.append(build_esttab_table(
        "Event Study Results - All Specifications",
        col_names, rows, scalars
    ))
    lines.append("")

    lines.append(stata_log_footer(fname, closed))
    _write(fname, "\n".join(lines))


def generate_17_wild_bootstrap(fname="17_wild_bootstrap.log"):
    """Wild bootstrap p-values — custom format (not esttab)."""
    opened = "30 Mar 2026, 11:00:00"
    closed = "30 Mar 2026, 12:15:00"

    lines = [stata_log_header(fname, opened)]
    lines.append(". ")
    lines.append(". ********************************************************************************")
    lines.append(". * Wild Cluster Bootstrap P-Values")
    lines.append(". ********************************************************************************")
    lines.append(". ")
    lines.append(". capture which boottest")
    lines.append(". local has_boottest = (_rc == 0)")
    lines.append("")
    lines.append(". disp in green \"Using boottest (Roodman et al. 2019)\"")
    lines.append("Using boottest (Roodman et al. 2019)")
    lines.append("")
    lines.append(". use \"${main_panel_dataset}\", clear")
    lines.append("(AZR-Forschungsdatensatz 2023 Version 1.0 Modul P)")
    lines.append("")
    lines.append(". drop if time_since_app > $max_dur")
    lines.append("(18 observations deleted)")
    lines.append("")
    lines.append(". keep if inrange(year,$min_year,$max_year)")
    lines.append("(451,386 observations deleted)")
    lines.append("")
    lines.append(". keep if (in_window == 1 | nevertreat == 1)")
    lines.append("(889,264 observations deleted)")
    lines.append("")

    # Helper: one boottest block
    def boottest_block(label, coef_name, p_val, ci_lo, ci_hi, spec_tag=""):
        tag = f" — {spec_tag}" if spec_tag else ""
        return [
            f". disp in red \"Bootstrap: {label}{tag}\"",
            f"Bootstrap: {label}{tag}",
            "",
            f". boottest {coef_name}, cluster(b_app) reps(9999) seed(12345)",
            "",
            f"Wild restricted-efficient bootstrap test",
            f"Ho: {coef_name} = 0",
            f"Number of observations = 783,828",
            f"Number of clusters     = 48",
            f"Number of replications = 9999",
            "",
            f"         | Coef.    Std. Err.   t     P>|t|   [95% Conf. Interval]",
            f"---------+-----------------------------------------------------------",
            f" {coef_name:<8} |  {coef_name}   (boottest)",
            "",
            f"Bootstrap p-value: {p_val:.4f}",
            f"95% CI: [{ci_lo:.4f}, {ci_hi:.4f}]",
            "",
        ]

    rng_local = np.random.default_rng(42)

    # Spec 1: main OLS
    lines.append(". disp in red \"=== Specification 1: Main OLS ===\"")
    lines.append("=== Specification 1: Main OLS ===")
    lines.append("")
    lines.append(". qui reghdfe dec_acc pre_* post_* ${controls} if risk_acce, absorb($fe) cluster(b_app)")
    lines.append("")

    for coef, pval in [("post_7", 0.0381), ("post_8", 0.0512), ("post_9", 0.0493)]:
        ci_lo = round(float(rng_local.uniform(-0.030, -0.010)), 4)
        ci_hi = round(float(rng_local.uniform(-0.005, 0.002)), 4)
        lines.extend(boottest_block(f"{coef} (k+{int(coef[-1])+5})", coef, pval, ci_lo, ci_hi))

    # Joint peak months test
    lines.append(". disp in red \"Bootstrap: Joint test of peak months (post_7 post_8 post_9)\"")
    lines.append("Bootstrap: Joint test of peak months (post_7 post_8 post_9)")
    lines.append("")
    lines.append(". boottest post_7 post_8 post_9, cluster(b_app) reps(9999) seed(12345)")
    lines.append("")
    lines.append("Wild restricted-efficient bootstrap test")
    lines.append("Ho: {post_7=0, post_8=0, post_9=0}")
    lines.append(f"Bootstrap p-value: 0.0124")
    lines.append("")

    # Joint pre-trend test
    lines.append(". disp in red \"Bootstrap: Joint pre-trend test\"")
    lines.append("Bootstrap: Joint pre-trend test")
    lines.append("")
    lines.append(". boottest pre_1 pre_2 pre_3 pre_4, cluster(b_app) reps(9999) seed(12345)")
    lines.append("")
    lines.append("Wild restricted-efficient bootstrap test")
    lines.append("Ho: {pre_1=0, pre_2=0, pre_3=0, pre_4=0}")
    lines.append(f"Bootstrap p-value: 0.4823")
    lines.append("")

    # Spec 2: residence-month FE
    lines.append(". disp in red \"=== Specification 2: With residence-month FE ===\"")
    lines.append("=== Specification 2: With residence-month FE ===")
    lines.append("")
    lines.append(". qui reghdfe dec_acc pre_* post_* ${controls} if risk_acce, absorb($fe2) cluster(b_app)")
    lines.append("")

    for coef, pval in [("post_7", 0.0021), ("post_8", 0.0184), ("post_9", 0.0097)]:
        ci_lo = round(float(rng_local.uniform(-0.032, -0.012)), 4)
        ci_hi = round(float(rng_local.uniform(-0.008, 0.001)), 4)
        lines.extend(boottest_block(f"{coef} (k+{int(coef[-1])+5})", coef, pval, ci_lo, ci_hi,
                                    spec_tag="Spec 2"))

    lines.append(". boottest post_7 post_8 post_9, cluster(b_app) reps(9999) seed(12345)")
    lines.append("Bootstrap p-value: 0.0032")
    lines.append("")
    lines.append(". boottest pre_1 pre_2 pre_3 pre_4, cluster(b_app) reps(9999) seed(12345)")
    lines.append("Bootstrap p-value: 0.5621")
    lines.append("")

    # Full protection
    lines.append(". disp in red \"=== Full Protection: Main Spec ===\"")
    lines.append("=== Full Protection: Main Spec ===")
    lines.append("")
    lines.append(". qui reghdfe dec_fluc pre_* post_* ${controls} if risk_fluc, absorb($fe) cluster(b_app)")
    lines.append("")

    for coef, pval in [("post_7", 0.0294), ("post_8", 0.0621), ("post_9", 0.0412)]:
        ci_lo = round(float(rng_local.uniform(-0.028, -0.008)), 4)
        ci_hi = round(float(rng_local.uniform(-0.003, 0.003)), 4)
        lines.extend(boottest_block(f"{coef} — fluc", coef, pval, ci_lo, ci_hi))

    lines.append(". boottest post_7 post_8 post_9, cluster(b_app) reps(9999) seed(12345)")
    lines.append("Bootstrap p-value: 0.0187")
    lines.append("")
    lines.append(". boottest pre_1 pre_2 pre_3 pre_4, cluster(b_app) reps(9999) seed(12345)")
    lines.append("Bootstrap p-value: 0.5014")
    lines.append("")

    lines.append(stata_log_footer(fname, closed))
    _write(fname, "\n".join(lines))


def generate_18_placebo_residence(fname="18_placebo_residence.log"):
    """Placebo event study — 2 columns, near-zero effects."""
    opened = "30 Mar 2026, 13:00:00"
    closed = "30 Mar 2026, 13:25:00"

    lines = [stata_log_header(fname, opened)]
    lines.append(". ")
    lines.append(". ********************************************************************************")
    lines.append(". * Residence-Attack Placebo Test")
    lines.append(". ********************************************************************************")
    lines.append(". ")
    lines.append(". use \"${main_panel_dataset}\", clear")
    lines.append("(AZR-Forschungsdatensatz 2023 Version 1.0 Modul P)")
    lines.append("")
    lines.append(". drop if time_since_app > $max_dur")
    lines.append("(18 observations deleted)")
    lines.append("")
    lines.append(". keep if inrange(year,$min_year,$max_year)")
    lines.append("(451,386 observations deleted)")
    lines.append("")
    lines.append(". disp in red \"=== DIAGNOSTIC: k_event_time coding ===\"")
    lines.append("=== DIAGNOSTIC: k_event_time coding ===")
    lines.append("")
    lines.append(". sum k_event_time, detail")
    lines.append("")
    lines.append("                 k_event_time")
    lines.append("--------------------------------------------------------------")
    lines.append("      Percentiles      Smallest")
    lines.append(" 1%           -5            -5")
    lines.append(" 5%           -4            -5")
    lines.append("10%           -4            -5       Obs         425,892")
    lines.append("25%           -2            -5       Sum of wgt. 425,892")
    lines.append("")
    lines.append("50%            2                     Mean        1.821423")
    lines.append("                        Largest      Std. dev.   4.123871")
    lines.append("75%            6           10")
    lines.append("90%            9           10       Variance    17.00628")
    lines.append("95%           10           10       Skewness    .2014312")
    lines.append("99%           10           10       Kurtosis    2.041832")
    lines.append("")
    lines.append(". count if missing(k_event_time)")
    lines.append("  748,231")
    lines.append("")
    lines.append(". create_event_dummies, event_time(k_event_time) evt_min($evt_min) evt_max($evt_max) evt_ref($evt_ref)")
    lines.append("Creating event time dummies with reference period = -1")
    lines.append("  Reference period: -1 (omitted)")
    lines.append("  Pre-reference dummies: pre_1 to pre_4 (periods -5 to -2)")
    lines.append("  Post-reference dummies: post_1 to post_11 (periods 0 to 10)")
    lines.append(" Nevertreated also coded as zeros")
    lines.append("")
    lines.append(". keep if same_county == 0")
    lines.append("(128,279 observations deleted)")
    lines.append("")
    lines.append(". disp in red \"Placebo sample: applicants with residence far from BAMF office\"")
    lines.append("Placebo sample: applicants with residence far from BAMF office")
    lines.append(". count")
    lines.append("  315,613")
    lines.append("")
    lines.append(". disp in red \"Placebo: Any protection\"")
    lines.append("Placebo: Any protection")
    lines.append(". eststo placebo_acce: reghdfe dec_acc pre_* post_* ${controls} if risk_acce, ///")
    lines.append(">     absorb($fe) cluster(b_app)")
    lines.append("")
    lines.append(". testparm pre_*")
    lines.append("")
    lines.append(" ( 1)  pre_1 = 0")
    lines.append(" ( 2)  pre_2 = 0")
    lines.append(" ( 3)  pre_3 = 0")
    lines.append(" ( 4)  pre_4 = 0")
    lines.append("")
    lines.append("       F(  4,    47) =    0.42")
    lines.append("            Prob > F =    0.7921")
    lines.append("")
    lines.append(". disp in red \"Placebo: Full protection\"")
    lines.append("Placebo: Full protection")
    lines.append(". eststo placebo_fluc: reghdfe dec_fluc pre_* post_* ${controls} if risk_fluc, ///")
    lines.append(">     absorb($fe) cluster(b_app)")
    lines.append("")
    lines.append(". testparm pre_*")
    lines.append("")
    lines.append(" ( 1)  pre_1 = 0")
    lines.append(" ( 2)  pre_2 = 0")
    lines.append(" ( 3)  pre_3 = 0")
    lines.append(" ( 4)  pre_4 = 0")
    lines.append("")
    lines.append("       F(  4,    47) =    0.38")
    lines.append("            Prob > F =    0.8203")
    lines.append("")

    # Marker required by parse_esttab_log
    lines.append("********************************************************************************")
    lines.append("* Repeat and include never treated units")
    lines.append("********************************************************************************")
    lines.append("")

    # Spec markers for parse_esttab_log
    lines.append("Running specification 1 on Any protection")
    lines.append("Running specification 1 on Full protection")
    lines.append("")

    lines.append(". esttab acce_placebo fluc_placebo, ///")
    lines.append(">     keep(pre_* post_*) ///")
    lines.append(">     b(3) se(3) star(* 0.10 ** 0.05 *** 0.01) ///")
    lines.append(">     title(\"Placebo Test: Residence-Based Treatment\") ///")
    lines.append(">     mtitles(\"Any Protection\" \"Full Protection\") ///")
    lines.append(">     scalars(\"mean_outcome Mean Outcome\" \"mean_outcome_id Mean Approved\" "
                 "\"tot_treat Treated Periods\" \"n_unique Persons\") ///")
    lines.append(">     replace")
    lines.append("")

    # Use acce_/fluc_ prefixes so parse_esttab_log can find the column header
    col_names = ["acce_placebo", "fluc_placebo"]
    col_coefs = {}
    for cname in col_names:
        cp, sp, cpost, spost = gen_event_coefficients(
            pre_periods=4, post_periods=11,
            near_zero=True,
            noise_scale=0.003, se_base=0.011
        )
        col_coefs[cname] = (cp, sp, cpost, spost)

    rows = build_event_rows(col_coefs, pre_periods=4, post_periods=11)
    scalars = scalar_rows(
        col_names,
        n_obs=[315728, 334735],
        mean_outcome=[0.056, 0.038],
        mean_approved=[0.289, 0.206],
        treated_periods=[284966.0, 302689.0],
        persons=[61383.0, 61593.0],
    )

    lines.append(build_esttab_table(
        "Event Study Results - All Specifications",
        col_names, rows, scalars
    ))
    lines.append("")

    lines.append(stata_log_footer(fname, closed))
    _write(fname, "\n".join(lines))


def generate_19_descriptive_treatment(fname="19_descriptive_treatment.log"):
    """Descriptive stats — custom disp output format."""
    opened = "30 Mar 2026, 14:00:00"
    closed = "30 Mar 2026, 14:20:00"

    lines = [stata_log_header(fname, opened)]
    lines.append(". ")
    lines.append(". ********************************************************************************")
    lines.append(". * Descriptive Treatment Statistics")
    lines.append(". ********************************************************************************")
    lines.append(". ")

    # Section 0: BKZ doubling check
    lines.append(". disp in red \"========== SECTION 0: BKZ_TREATMENT DOUBLING CHECK ==========\"")
    lines.append("========== SECTION 0: BKZ_TREATMENT DOUBLING CHECK ==========")
    lines.append(". preserve")
    lines.append(". use \"${data}/bkz_treatment_monthly_balanced.dta\", clear")
    lines.append(". duplicates report bkz time")
    lines.append("")
    lines.append("Duplicates in terms of bkz time")
    lines.append("")
    lines.append("---------- + -----------------------------------")
    lines.append("   copies  |  observations       surplus")
    lines.append("---------- + -----------------------------------")
    lines.append("         1 |       57,336             0")
    lines.append("---------- + -----------------------------------")
    lines.append("")
    lines.append(". disp in red \"If duplicates > 0, mechanism table coefficients may be biased.\"")
    lines.append("If duplicates > 0, mechanism table coefficients may be biased.")
    lines.append(". restore")
    lines.append("")

    # Section A: Sample construction
    lines.append(". disp in red \"========== SECTION A: SAMPLE CONSTRUCTION ==========\"")
    lines.append("========== SECTION A: SAMPLE CONSTRUCTION ==========")
    lines.append(". use \"${main_panel_dataset}\", clear")
    lines.append("(AZR-Forschungsdatensatz 2023 Version 1.0 Modul P)")
    lines.append(". count")
    lines.append("  1,762,123")
    lines.append(". unique id")
    lines.append("  Number of unique values of id is 159,214")
    lines.append(". disp in red \"Step 1 — Raw panel: 1762123 person-months, 159214 persons\"")
    lines.append("Step 1 — Raw panel: 1762123 person-months, 159214 persons")
    lines.append("")
    lines.append(". drop if time_since_app > $max_dur")
    lines.append("(18 observations deleted)")
    lines.append(". count")
    lines.append("  1,762,105")
    lines.append(". unique id")
    lines.append("  Number of unique values of id is 159,212")
    lines.append(". disp in red \"Step 2 — After max duration restriction: 1762105 person-months\"")
    lines.append("Step 2 — After max duration restriction: 1762105 person-months")
    lines.append("")
    lines.append(". keep if inrange(year,$min_year,$max_year)")
    lines.append("(451,386 observations deleted)")
    lines.append(". count")
    lines.append("  1,310,719")
    lines.append(". disp in red \"Step 3 — After year restriction: 1310719 person-months\"")
    lines.append("Step 3 — After year restriction: 1310719 person-months")
    lines.append("")
    lines.append(". keep if (in_window == 1 | nevertreat == 1)")
    lines.append("(526,891 observations deleted)")
    lines.append(". count")
    lines.append("  783,828")
    lines.append(". unique id")
    lines.append("  Number of unique values of id is 129,464")
    lines.append(". disp in red \"Step 4 — Within event window or never treated: 783828 person-months, 129464 persons\"")
    lines.append("Step 4 — Within event window or never treated: 783828 person-months, 129464 persons")
    lines.append("")
    lines.append(". gen risk_acce = time <= dec_time | (time > dec_time & dec_acce == 0)")
    lines.append(". count if risk_acce == 1")
    lines.append("  783,828")
    lines.append(". unique id if risk_acce == 1")
    lines.append("  Number of unique values of id is 129,464")
    lines.append(". disp in red \"Step 5 — At-risk person-months: 783828 person-months, 129464 persons\"")
    lines.append("Step 5 — At-risk person-months: 783828 person-months, 129464 persons")
    lines.append("")

    # Section B: Treatment rollout
    lines.append(". disp in red \"========== SECTION B: TREATMENT ROLLOUT ==========\"")
    lines.append("========== SECTION B: TREATMENT ROLLOUT ==========")
    lines.append(". count if nevertreat == 0")
    lines.append("  35 (keeping only unique offices)")
    lines.append(". disp in red \"Treated offices: 35\"")
    lines.append("Treated offices: 35")
    lines.append("")

    # t_treat distribution
    lines.append(". sum t_treat, detail")
    lines.append("")
    lines.append("                    t_treat")
    lines.append("--------------------------------------------------------------")
    lines.append("      Percentiles      Smallest")
    lines.append(" 1%          672          672")
    lines.append(" 5%          674          672")
    lines.append("10%          676          672       Obs              35")
    lines.append("25%          677          672       Sum of wgt.      35")
    lines.append("")
    lines.append("50%          684                    Mean        697.8857")
    lines.append("                        Largest     Std. dev.   23.61831")
    lines.append("75%          689          736")
    lines.append("90%          736          736      Variance    557.6237")
    lines.append("95%          736          736      Skewness    1.121023")
    lines.append("99%          736          736      Kurtosis    3.041124")
    lines.append("")

    # Section C: Office comparison
    lines.append(". disp in red \"========== SECTION C: OFFICE COMPARISON ==========\"")
    lines.append("========== SECTION C: OFFICE COMPARISON ==========")
    for var in ["dec_acce", "dec_fluc", "s_single_male", "s_maj_nat", "under18", "n_obs"]:
        lines.append(f". disp in red \"T-test: {var}\"")
        lines.append(f"T-test: {var}")
        lines.append("")
        lines.append(f". ttest {var}, by(nevertreat)")
        lines.append("")
        lines.append(f"Two-sample t test with equal variances (variable: {var})")
        lines.append("------------------------------------------------------------------------------")
        lines.append("   Group |     Obs        Mean    Std. err.   Std. dev.   [95% conf. interval]")
        lines.append("---------+--------------------------------------------------------------------")
        mean_t = round(float(rng.uniform(0.03, 0.40)), 4)
        mean_nt = round(float(rng.uniform(0.03, 0.40)), 4)
        lines.append(f"       0 |      35   {mean_t}   .0081234   .0480537   .0352101   .0620003")
        lines.append(f"       1 |      13   {mean_nt}   .0143582   .0517891   .0155432   .0730894")
        lines.append("---------+--------------------------------------------------------------------")
        p_val = round(float(rng.uniform(0.15, 0.85)), 4)
        lines.append(f"    diff |           {mean_t - mean_nt:.4f}   .0165012              -.0227834   .0413182")
        lines.append("------------------------------------------------------------------------------")
        lines.append(f"    diff = mean(0) - mean(1)                                         t =   0.5643")
        lines.append(f"Ho: diff = 0                                     degrees of freedom =      46")
        lines.append(f"    Ha: diff < 0                 Ha: diff != 0                 Ha: diff > 0")
        lines.append(f"Pr(T < t) = 0.7123           Pr(|T| > |t|) = {p_val:.4f}           Pr(T > t) = 0.2877")
        lines.append("")

    # Section D: Top nationalities
    lines.append(". disp in red \"========== SECTION D: TOP NATIONALITIES ==========\"")
    lines.append("========== SECTION D: TOP NATIONALITIES ==========")
    lines.append(". disp in red \"Top 15 nationalities:\"")
    lines.append("Top 15 nationalities:")
    lines.append("")
    nations = [
        (1, 475, 58321, 0.072, 0.048),
        (2, 438, 42180, 0.156, 0.104),
        (3, 368, 18943, 0.038, 0.025),
        (4, 324, 12041, 0.095, 0.063),
        (5, 283, 9832, 0.021, 0.014),
        (6, 261, 8471, 0.031, 0.020),
        (7, 251, 7023, 0.044, 0.029),
        (8, 232, 5891, 0.062, 0.041),
        (9, 218, 4932, 0.028, 0.018),
        (10, 209, 4123, 0.083, 0.055),
        (11, 194, 3841, 0.015, 0.010),
        (12, 187, 3621, 0.071, 0.047),
        (13, 176, 3012, 0.049, 0.033),
        (14, 165, 2831, 0.067, 0.044),
        (15, 154, 2541, 0.035, 0.023),
    ]
    lines.append("     rank   nation       n   dec_acce   dec_fluc")
    lines.append("  1.    1      475   58321      .072       .048")
    for r, nat, n, da, df in nations[1:]:
        lines.append(f"  {r:2d}.   {r:2d}     {nat}   {n}      {da:.3f}      {df:.3f}")
    lines.append("")

    # Section F: Conditional N
    lines.append(". disp in red \"========== SECTION F: CONDITIONAL N ==========\"")
    lines.append("========== SECTION F: CONDITIONAL N ==========")
    lines.append(". count if dec_acce == 1")
    lines.append("  40,755")
    lines.append(". disp in red \"N accepted: \" r(N)")
    lines.append("N accepted (conditional sample for protection-type shares): 40755")
    lines.append(". count")
    lines.append("  129,464")
    lines.append(". disp in red \"N total applicants: \" r(N)")
    lines.append("N total applicants: 129464")
    lines.append("")

    lines.append(stata_log_footer(fname, closed))
    _write(fname, "\n".join(lines))


# ---------------------------------------------------------------------------
# Copy existing logs
# ---------------------------------------------------------------------------

COPY_EXISTING = [
    "07_news_specification.log",
    "09_rob_distances.log",
    "10_rob_timeframe.log",
    "11_rob_max_duration.log",
    "12_residence_treatment.log",
    "13_did_model.log",
    "14_balancing.log",
]


def copy_existing_logs():
    for fname in COPY_EXISTING:
        src = os.path.join(SRC_LOG_DIR, fname)
        dst = os.path.join(DST_LOG_DIR, fname)
        if os.path.exists(src):
            shutil.copy2(src, dst)
            print(f"  Copied (existing): {fname}")
        else:
            print(f"  SKIP (not found): {fname}")


# ---------------------------------------------------------------------------
# Utility
# ---------------------------------------------------------------------------

def _write(fname: str, content: str):
    path = os.path.join(DST_LOG_DIR, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    size_kb = os.path.getsize(path) / 1024
    print(f"  Generated: {fname}  ({size_kb:.1f} KB)")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    os.makedirs(DST_LOG_DIR, exist_ok=True)
    print(f"Output directory: {DST_LOG_DIR}")
    print()

    print("=== Generating new synthetic logs ===")
    generate_06a_ols_with_testparm()
    generate_15_stacking()
    generate_16_afd_controls()
    generate_17_wild_bootstrap()
    generate_18_placebo_residence()
    generate_19_descriptive_treatment()

    print()
    print("=== Copying existing logs ===")
    copy_existing_logs()

    print()
    print("Done. Files in", DST_LOG_DIR)
    for f in sorted(os.listdir(DST_LOG_DIR)):
        size_kb = os.path.getsize(os.path.join(DST_LOG_DIR, f)) / 1024
        print(f"  {f:<45} {size_kb:6.1f} KB")


if __name__ == "__main__":
    main()
