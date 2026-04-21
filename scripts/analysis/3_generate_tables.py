from __future__ import annotations

import logging
import os
import pathlib
import re
import sys

import pandas as pd

# Make sibling modules importable when running this script directly (its filename
# starts with a digit, which blocks package-style imports).
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from parsers import (  # noqa: E402
    parse_stata_log,
    parse_esttab_log,
    parse_esttab_with_interactions,
    parse_did_model_log,
    parse_balancing_log,
    get_time_map,
)
from _paths import RESULTS_DIR, TABLES_DIR, ensure_dirs, configure_logging  # noqa: E402

logger = logging.getLogger(__name__)



def format_coef(coef, se, decimals=3, stata_stars=None):
    """Format coefficient with stars and SE in parentheses.

    If stata_stars is provided (from parsed log), use those instead of recomputing.
    """
    if stata_stars is not None:
        stars = stata_stars
    elif se > 0:
        t_stat = abs(coef / se)
        if t_stat > 2.576:
            stars = "***"
        elif t_stat > 1.96:
            stars = "**"
        elif t_stat > 1.645:
            stars = "*"
        else:
            stars = ""
    else:
        stars = ""

    coef_str = f"{coef:.{decimals}f}{stars}"
    se_str = f"({se:.{decimals}f})"

    return coef_str, se_str


def unpack_entry(entry):
    """Unpack a results entry, handling both (coef, se) and (coef, se, stars) formats."""
    if len(entry) == 3:
        return entry[0], entry[1], entry[2]
    return entry[0], entry[1], None


def generate_table1(data_main, output_path):
    """
    Table 1: Main Results in the old format.
    """
    specs = [('1', 'Full Sample'), ('2', 'Residence FE'), ('3', 'Diff. County')]
    pre_periods = [-5, -4, -3, -2]
    post_periods = list(range(0, 11))

    latex = []
    latex.append(r"\begin{tabular}{lccc}")
    latex.append(r"\toprule")
    latex.append(r"& \multicolumn{3}{c}{Outcome: Any Approval } \\")
    latex.append(r"\cmidrule(lr){2-4}")
    latex.append(r" & \multicolumn{1}{c}{Full Sample} & \multicolumn{1}{c}{Residence FE} & \multicolumn{1}{c}{Diff. County} \\")
    latex.append(r"\cmidrule(lr){2-2} \cmidrule(lr){3-3} \cmidrule(lr){4-4}")
    latex.append(r" & (1) & (2) & (3) \\")
    latex.append(r"\midrule")

    latex.append(r"\textit{Event study model} & & &  \vspace{1ex} \\")
    latex.append(r"\textit{Pre-treatment} & & & \\")

    def format_cell(entry):
        """Format a cell using Stata's stars (parsed from log) rather than recomputing."""
        if len(entry) == 3:
            coef, se, stata_stars = entry
        else:
            coef, se = entry
            stata_stars = ''
        star_map = {'***': "$^{***}$", '**': "$^{**}$", '*': "$^{*}$", '': ''}
        stars = star_map.get(stata_stars, '')
        return f"{coef:.3f}{stars} ({se:.3f})"

    for t in pre_periods:
        row = [f"$k={t}$"]
        for spec_num, _ in specs:
            col_name = f'acce_{spec_num}'
            if col_name in data_main and t in data_main.get(col_name, {}):
                row.append(format_cell(data_main[col_name][t]))
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")

    latex.append(r"$k=-1$ (ref.) & 0.000 & 0.000 & 0.000  \vspace{1ex} \\")
    latex.append(r"\\")
    latex.append(r"\textit{Post-treatment} & & & \\")

    for t in post_periods:
        row = [f"$k=+{t}$"]
        for spec_num, _ in specs:
            col_name = f'acce_{spec_num}'
            if col_name in data_main and t in data_main.get(col_name, {}):
                row.append(format_cell(data_main[col_name][t]))
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")

    latex.append(r"\midrule")
    latex.append(r"Mean Dep. Var. & 0.052 & 0.052 & 0.054 \\")
    latex.append(r"N (Person $\times$ Month) & 783,828 & 785,961 & 665,316 \\")
    latex.append(r"N (Persons) & 129,464 & 129,572 & 105,801 \\")
    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))

    print(f"Saved Table 1 to {output_path}")


def generate_table2(data_int, output_path):
    """
    Table 2: Interactions
    Columns: MENA, Syria, Low Acceptance Prob
    Rows: Base and Interaction for t-4 to t-1, t+6 to t+11
    """
    # Note: column names are truncated in esttab output
    specs = [('s_mena', 'MENA'), ('s_syria', 'Syria'), ('low_a', 'Low Acc. Prob.')]
    pre_periods = [-5, -4, -3, -2]
    post_periods = [5, 6, 7, 8, 9, 10]

    latex = []
    latex.append(r"\begin{table}[htbp]")
    latex.append(r"\centering")
    latex.append(r"\caption{Event Study Results: Heterogeneous Effects}")
    latex.append(r"\label{tab:interactions}")
    latex.append(r"\begin{tabular}{l" + "cc" * len(specs) + "}")
    latex.append(r"\toprule")

    # Header
    header1 = " & " + " & ".join([f"\\multicolumn{{2}}{{c}}{{{name}}}" for _, name in specs])
    latex.append(header1 + r" \\")
    latex.append(r"\cmidrule(lr){2-3} \cmidrule(lr){4-5} \cmidrule(lr){6-7}")
    header2 = " & " + " & ".join(["Base & Inter." for _ in specs])
    latex.append(header2 + r" \\")
    latex.append(r"\midrule")

    # Pre-treatment
    latex.append(r"\multicolumn{7}{l}{\textit{Pre-treatment periods (Any Approval)}} \\")
    for t in pre_periods:
        row_label = f"$t{t}$"
        row = [row_label]
        for spec_name, _ in specs:
            if 'acce' in data_int and spec_name in data_int['acce']:
                base_data = data_int['acce'][spec_name].get('base', {})
                int_data = data_int['acce'][spec_name].get('interaction', {})

                if t in base_data:
                    coef, se = base_data[t]
                    c_str, _ = format_coef(coef, se)
                    row.append(c_str)
                else:
                    row.append("")

                if t in int_data:
                    coef, se = int_data[t]
                    c_str, _ = format_coef(coef, se)
                    row.append(c_str)
                else:
                    row.append("")
            else:
                row.append("")
                row.append("")

        latex.append(" & ".join(row) + r" \\")

        # SE row
        se_row = [""]
        for spec_name, _ in specs:
            if 'acce' in data_int and spec_name in data_int['acce']:
                base_data = data_int['acce'][spec_name].get('base', {})
                int_data = data_int['acce'][spec_name].get('interaction', {})

                if t in base_data:
                    _, se = base_data[t]
                    se_row.append(f"({se:.3f})")
                else:
                    se_row.append("")

                if t in int_data:
                    _, se = int_data[t]
                    se_row.append(f"({se:.3f})")
                else:
                    se_row.append("")
            else:
                se_row.append("")
                se_row.append("")

        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\midrule")

    # Post-treatment
    latex.append(r"\multicolumn{7}{l}{\textit{Post-treatment periods (Any Approval)}} \\")
    for t in post_periods:
        row_label = f"$t+{t+1}$"
        row = [row_label]
        for spec_name, _ in specs:
            if 'acce' in data_int and spec_name in data_int['acce']:
                base_data = data_int['acce'][spec_name].get('base', {})
                int_data = data_int['acce'][spec_name].get('interaction', {})

                if t in base_data:
                    coef, se = base_data[t]
                    c_str, _ = format_coef(coef, se)
                    row.append(c_str)
                else:
                    row.append("")

                if t in int_data:
                    coef, se = int_data[t]
                    c_str, _ = format_coef(coef, se)
                    row.append(c_str)
                else:
                    row.append("")
            else:
                row.append("")
                row.append("")

        latex.append(" & ".join(row) + r" \\")

        # SE row
        se_row = [""]
        for spec_name, _ in specs:
            if 'acce' in data_int and spec_name in data_int['acce']:
                base_data = data_int['acce'][spec_name].get('base', {})
                int_data = data_int['acce'][spec_name].get('interaction', {})

                if t in base_data:
                    _, se = base_data[t]
                    se_row.append(f"({se:.3f})")
                else:
                    se_row.append("")

                if t in int_data:
                    _, se = int_data[t]
                    se_row.append(f"({se:.3f})")
                else:
                    se_row.append("")
            else:
                se_row.append("")
                se_row.append("")

        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")
    latex.append(r"\begin{tablenotes}")
    latex.append(r"\small")
    latex.append(r"\item Notes: Base = base effect; Inter. = interaction effect.")
    latex.append(r"\item Standard errors clustered at the BAMF office level in parentheses.")
    latex.append(r"\item * p<0.10, ** p<0.05, *** p<0.01")
    latex.append(r"\end{tablenotes}")
    latex.append(r"\end{table}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))

    print(f"Saved Table 2 to {output_path}")


def generate_table3(data_time, data_dist, output_path):
    """
    Table 3: Robustness
    Columns: 2016, 2017, 2018, Same County, 10km, 25km
    Rows: t-4 to t-1, t+6 to t+11
    """
    time_specs = [('acce_2016', '2016'), ('acce_2017', '2017'), ('acce_2018', '2018')]
    dist_specs = [('acce_cty', 'Same Cty'), ('acce_10km', '10km'), ('acce_25km', '25km')]

    pre_periods = [-5, -4, -3, -2]
    post_periods = [5, 6, 7, 8, 9, 10]

    latex = []
    latex.append(r"\begin{table}[htbp]")
    latex.append(r"\centering")
    latex.append(r"\caption{Robustness: Timeframe and Distance Thresholds}")
    latex.append(r"\label{tab:robustness}")
    latex.append(r"\begin{tabular}{l" + "c" * 6 + "}")
    latex.append(r"\toprule")

    # Header
    latex.append(r" & \multicolumn{3}{c}{Timeframe} & \multicolumn{3}{c}{Distance} \\")
    latex.append(r"\cmidrule(lr){2-4} \cmidrule(lr){5-7}")
    header = " & " + " & ".join([name for _, name in time_specs + dist_specs])
    latex.append(header + r" \\")
    latex.append(r"\midrule")

    # Pre-treatment
    latex.append(r"\multicolumn{7}{l}{\textit{Pre-treatment periods}} \\")
    for t in pre_periods:
        row_label = f"$t{t}$"
        row = [row_label]

        for col, _ in time_specs:
            if col in data_time and t in data_time[col]:
                coef, se, stars = unpack_entry(data_time[col][t])
                c_str, _ = format_coef(coef, se, stata_stars=stars)
                row.append(c_str)
            else:
                row.append("")

        for col, _ in dist_specs:
            if col in data_dist and t in data_dist[col]:
                coef, se, stars = unpack_entry(data_dist[col][t])
                c_str, _ = format_coef(coef, se, stata_stars=stars)
                row.append(c_str)
            else:
                row.append("")

        latex.append(" & ".join(row) + r" \\")

        # SE row
        se_row = [""]
        for col, _ in time_specs:
            if col in data_time and t in data_time[col]:
                _, se, _ = unpack_entry(data_time[col][t])
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")

        for col, _ in dist_specs:
            if col in data_dist and t in data_dist[col]:
                _, se, _ = unpack_entry(data_dist[col][t])
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")

        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\midrule")

    # Post-treatment
    latex.append(r"\multicolumn{7}{l}{\textit{Post-treatment periods}} \\")
    for t in post_periods:
        row_label = f"$t+{t+1}$"
        row = [row_label]

        for col, _ in time_specs:
            if col in data_time and t in data_time[col]:
                coef, se, stars = unpack_entry(data_time[col][t])
                c_str, _ = format_coef(coef, se, stata_stars=stars)
                row.append(c_str)
            else:
                row.append("")

        for col, _ in dist_specs:
            if col in data_dist and t in data_dist[col]:
                coef, se, stars = unpack_entry(data_dist[col][t])
                c_str, _ = format_coef(coef, se, stata_stars=stars)
                row.append(c_str)
            else:
                row.append("")

        latex.append(" & ".join(row) + r" \\")

        # SE row
        se_row = [""]
        for col, _ in time_specs:
            if col in data_time and t in data_time[col]:
                _, se, _ = unpack_entry(data_time[col][t])
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")

        for col, _ in dist_specs:
            if col in data_dist and t in data_dist[col]:
                _, se, _ = unpack_entry(data_dist[col][t])
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")

        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")
    latex.append(r"\begin{tablenotes}")
    latex.append(r"\small")
    latex.append(r"\item Notes: Outcome is Any Approval. Standard errors in parentheses.")
    latex.append(r"\item * p<0.10, ** p<0.05, *** p<0.01")
    latex.append(r"\end{tablenotes}")
    latex.append(r"\end{table}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))

    print(f"Saved Table 3 to {output_path}")


def generate_balance_table(balance_csv, variables, col_labels, output_path):
    """Generate a LaTeX balance test table from CSV data.

    Args:
        balance_csv: Path to the balance_tests.csv file.
        variables: List of variable names in the CSV (e.g., ['c_single_m~e', ...]).
        col_labels: List of display labels (e.g., ['Single Male', ...]).
        output_path: Output .tex file path.
    """
    df = pd.read_csv(balance_csv)

    # Convert to dict format: {variable: {time_period: (coef, se)}}
    data = {}
    for var in variables:
        var_df = df[df['variable'] == var]
        data[var] = {}
        for _, row in var_df.iterrows():
            data[var][int(row['time_period'])] = (row['coefficient'], row['std_error'])

    pre_periods = [-5, -4, -3, -2]
    ref_period = -1
    post_periods = list(range(0, 12))  # all months 0-11

    n_cols = len(variables)
    latex = []
    latex.append(r"\begin{tabular}{l" + "c" * n_cols + "}")
    latex.append(r"\toprule")

    # Header row
    header = " & " + " & ".join([f"\\multicolumn{{1}}{{c}}{{{lbl}}}" for lbl in col_labels])
    latex.append(header + r" \\")
    latex.append(r"\cmidrule(lr){2-" + str(n_cols + 1) + "}")
    latex.append(r"\midrule")

    # Pre-treatment label
    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Pre-treatment}} \\")

    for t in pre_periods:
        # Coefficient row
        row = [f"$t{t}$"]
        for var in variables:
            if t in data.get(var, {}):
                coef, se = data[var][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")

        # SE row
        se_row = [""]
        for var in variables:
            if t in data.get(var, {}):
                _, se = data[var][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    # Reference period
    row = ["$t-1$ (ref.)"]
    for _ in variables:
        row.append("0.000")
    latex.append(" & ".join(row) + r" \\")
    se_row = [""]
    for _ in variables:
        se_row.append("(.)")
    latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\midrule")
    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Post-treatment}} \\")

    for t in post_periods:
        row = [f"$t+{t}$"]
        for var in variables:
            if t in data.get(var, {}):
                coef, se = data[var][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")

        se_row = [""]
        for var in variables:
            if t in data.get(var, {}):
                _, se = data[var][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))

    print(f"Saved balance table to {output_path}")


def generate_did_summary_table(did_csv, output_path):
    """Generate a LaTeX DiD summary table from CSV data.

    Shows yr_post coefficient across split samples with group headers.
    """
    df = pd.read_csv(did_csv)

    # Define groups: (group_label, [(block, spec_name, display_label), ...])
    groups = [
        ("Arson Intensity", [
            ("block_1", "heavy_arso~0", "No Aggravated Arson"),
            ("block_1", "heavy_arso~1", "Aggravated Arson"),
        ]),
        ("Far-Right Vote Share", [
            ("block_1", "s_far13_0", "Below Median"),
            ("block_1", "s_far13_1", "Above Median"),
        ]),
        ("Applicant Gender", [
            ("block_2", "p_s_single~0", "Not Single Female"),
            ("block_2", "p_s_single~1", "Single Female"),
        ]),
        ("Approval Probability", [
            ("block_2", "p_low_acce_0", "Higher Prob."),
            ("block_2", "p_low_acce_1", "Lower Prob."),
        ]),
        ("Nationality", [
            ("block_2", "p_s_maj_na~0", "Non-Majority"),
            ("block_2", "p_s_maj_na~1", "Majority SYR/AFG"),
        ]),
        ("Continent", [
            ("block_3", "cont_200", "Africa"),
            ("block_3", "cont_300", "Europe"),
            ("block_3", "cont_400", "Asia"),
        ]),
    ]

    # Build lookup from CSV keyed by (block, specification)
    lookup = {}
    for _, row in df.iterrows():
        lookup[(row['block'], row['specification'])] = row

    latex = []
    latex.append(r"\begin{tabular}{llccccc}")
    latex.append(r"\toprule")
    latex.append(r" & & \multicolumn{2}{c}{Dep. Var.: Any Approval} & & & \\")
    latex.append(r"\cmidrule(lr){3-4}")
    latex.append(r" & & Post Effect & (SE) & N & Persons & Mean \\")
    latex.append(r"\midrule")

    for group_label, specs in groups:
        latex.append(r"\multicolumn{7}{l}{\textit{" + group_label + r"}} \\")
        for block, spec_name, display_label in specs:
            key = (block, spec_name)
            if key in lookup:
                row = lookup[key]
                coef = row['coefficient']
                se = row['std_error']
                n_val = row['N']
                persons = row['persons']

                # Format coefficient with stars from Stata output
                sig = row.get('significance', '')
                if pd.isna(sig):
                    sig = ''
                if se > 0:
                    c_str = f"{coef:.3f}{sig}"
                    se_str = f"({se:.3f})"
                else:
                    c_str = f"{coef:.3f}"
                    se_str = "(.)"

                # Format N and Persons with thousands separator
                n_str = f"{int(n_val):,}"
                p_str = f"{int(persons):,}" if not pd.isna(persons) else ""
                mean_val = row.get('mean_outcome', float('nan'))
                mean_str = f"{mean_val:.3f}" if not pd.isna(mean_val) else ""

                latex.append(f"  & {display_label} & {c_str} & {se_str} & {n_str} & {p_str} & {mean_str} \\\\")
            else:
                latex.append(f"  & {display_label} & & & & & \\\\")

        latex.append(r"\\[-0.5ex]")

    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))

    print(f"Saved DiD summary table to {output_path}")


def generate_stacking_table(stacking_csv, output_path):
    """Generate a LaTeX table for the stacking estimator results."""
    df = pd.read_csv(stacking_csv)

    # Build data dict: {spec: {time: (coef, se)}}
    data = {}
    for spec in df['specification'].unique():
        spec_df = df[df['specification'] == spec]
        data[spec] = {}
        for _, row in spec_df.iterrows():
            data[spec][row['time_period']] = (row['coefficient'], row['std_error'])

    # Show acce and fluc columns for both not-yet and never-treated
    col_specs = [
        ('acce_nt', 'Acce (NT)'), ('fluc_nt', 'Fluc (NT)'),
        ('acce_ny', 'Acce (NY)'), ('fluc_ny', 'Fluc (NY)'),
    ]
    # Filter to columns that exist
    col_specs = [(c, l) for c, l in col_specs if c in data]
    n_cols = len(col_specs)

    pre_periods = [-5, -4, -3, -2]
    post_periods = list(range(0, 11))

    latex = []
    latex.append(r"\begin{tabular}{l" + "c" * n_cols + "}")
    latex.append(r"\toprule")
    header = " & " + " & ".join([f"\\multicolumn{{1}}{{c}}{{{lbl}}}" for _, lbl in col_specs])
    latex.append(header + r" \\")
    latex.append(r"\cmidrule(lr){2-" + str(n_cols + 1) + "}")
    latex.append(r"\midrule")

    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Pre-treatment}} \\")
    for t in pre_periods:
        row = [f"$k={t}$"]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                coef, se = data[col][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")
        se_row = [""]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                _, se = data[col][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    row = ["$k=-1$ (ref.)"]
    for _ in col_specs:
        row.append("0.000")
    latex.append(" & ".join(row) + r" \\")
    latex.append(r"\midrule")
    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Post-treatment}} \\")

    for t in post_periods:
        row = [f"$k=+{t}$"]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                coef, se = data[col][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")
        se_row = [""]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                _, se = data[col][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))
    print(f"Saved stacking table to {output_path}")


def generate_placebo_table(placebo_csv, output_path):
    """Generate a LaTeX table for the placebo residence test."""
    df = pd.read_csv(placebo_csv)

    data = {}
    for spec in df['specification'].unique():
        spec_df = df[df['specification'] == spec]
        data[spec] = {}
        for _, row in spec_df.iterrows():
            data[spec][row['time_period']] = (row['coefficient'], row['std_error'])

    col_specs = [(c, c.replace('_', ' ').title()) for c in sorted(data.keys())]
    n_cols = len(col_specs)

    pre_periods = [-5, -4, -3, -2]
    post_periods = list(range(0, 11))

    latex = []
    latex.append(r"\begin{tabular}{l" + "c" * n_cols + "}")
    latex.append(r"\toprule")
    header = " & " + " & ".join([f"\\multicolumn{{1}}{{c}}{{{lbl}}}" for _, lbl in col_specs])
    latex.append(header + r" \\")
    latex.append(r"\cmidrule(lr){2-" + str(n_cols + 1) + "}")
    latex.append(r"\midrule")

    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Pre-treatment}} \\")
    for t in pre_periods:
        row = [f"$k={t}$"]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                coef, se = data[col][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")
        se_row = [""]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                _, se = data[col][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    row = ["$k=-1$ (ref.)"]
    for _ in col_specs:
        row.append("0.000")
    latex.append(" & ".join(row) + r" \\")
    latex.append(r"\midrule")
    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Post-treatment}} \\")

    for t in post_periods:
        row = [f"$k=+{t}$"]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                coef, se = data[col][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")
        se_row = [""]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                _, se = data[col][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))
    print(f"Saved placebo table to {output_path}")


def generate_afd_table(afd_csv, output_path):
    """Generate a LaTeX table for the AfD controls results."""
    df = pd.read_csv(afd_csv)

    data = {}
    for spec in df['specification'].unique():
        spec_df = df[df['specification'] == spec]
        data[spec] = {}
        for _, row in spec_df.iterrows():
            data[spec][row['time_period']] = (row['coefficient'], row['std_error'])

    col_specs = [
        ('acce_afd', 'Acce'), ('fluc_afd', 'Fluc'),
        ('acce_afd2', 'Acce+ResFE'), ('fluc_afd2', 'Fluc+ResFE'),
    ]
    col_specs = [(c, l) for c, l in col_specs if c in data]
    n_cols = len(col_specs)

    pre_periods = [-5, -4, -3, -2]
    post_periods = list(range(0, 11))

    latex = []
    latex.append(r"\begin{tabular}{l" + "c" * n_cols + "}")
    latex.append(r"\toprule")
    latex.append(r" & \multicolumn{" + str(n_cols) + r"}{c}{With AfD Vote Trend Controls} \\")
    latex.append(r"\cmidrule(lr){2-" + str(n_cols + 1) + "}")
    header = " & " + " & ".join([f"\\multicolumn{{1}}{{c}}{{{lbl}}}" for _, lbl in col_specs])
    latex.append(header + r" \\")
    latex.append(r"\midrule")

    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Pre-treatment}} \\")
    for t in pre_periods:
        row = [f"$k={t}$"]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                coef, se = data[col][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")
        se_row = [""]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                _, se = data[col][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    row = ["$k=-1$ (ref.)"]
    for _ in col_specs:
        row.append("0.000")
    latex.append(" & ".join(row) + r" \\")
    latex.append(r"\midrule")
    latex.append(r"\multicolumn{" + str(n_cols + 1) + r"}{l}{\textit{Post-treatment}} \\")

    for t in post_periods:
        row = [f"$k=+{t}$"]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                coef, se = data[col][t]
                c_str, _ = format_coef(coef, se)
                row.append(c_str)
            else:
                row.append("")
        latex.append(" & ".join(row) + r" \\")
        se_row = [""]
        for col, _ in col_specs:
            if t in data.get(col, {}):
                _, se = data[col][t]
                se_row.append(f"({se:.3f})")
            else:
                se_row.append("")
        latex.append(" & ".join(se_row) + r" \\[0.5ex]")

    latex.append(r"\bottomrule")
    latex.append(r"\end{tabular}")

    with open(output_path, 'w') as f:
        f.write('\n'.join(latex))
    print(f"Saved AfD controls table to {output_path}")


def main():
    # Prefer new log directory if it exists and has logs
    logs_dir_new = "../logs/next_transfer_out/log"
    logs_dir_old = "../logs/20260310_transfer_out/log"
    if os.path.exists(logs_dir_new) and any(f.endswith('.log') for f in os.listdir(logs_dir_new)):
        logs_dir = logs_dir_new
    else:
        logs_dir = logs_dir_old
    tables_dir = "../../Tables"

    # Create tables directory if it doesn't exist
    os.makedirs(tables_dir, exist_ok=True)

    # Parse data
    print("Parsing log files...")
    # Use parse_esttab_log for main spec since nevertreated section uses quiet mode
    data_main = parse_esttab_log(f"{logs_dir}/06a_ols_specification.log", use_nevertreated=True)
    print(f"Main spec columns: {list(data_main.keys())}")

    data_time = parse_esttab_log(f"{logs_dir}/10_rob_timeframe.log")
    print(f"Timeframe columns: {list(data_time.keys())}")

    data_dist = parse_esttab_log(f"{logs_dir}/09_rob_distances.log")
    print(f"Distance columns: {list(data_dist.keys())}")

    interactions_path = f"{logs_dir}/08_interactions.log"
    if os.path.exists(interactions_path):
        data_int = parse_esttab_with_interactions(interactions_path)
        print(f"Interaction outcomes: {list(data_int.keys())}")
        if 'acce' in data_int:
            print(f"Interaction specs: {list(data_int['acce'].keys())}")
    else:
        data_int = {'acce': {}, 'fluc': {}}
        print(f"Skipping interactions: {interactions_path} not found")

    # Generate tables
    print("\nGenerating LaTeX tables...")

    generate_table1(data_main, f"{tables_dir}/table1_main_results.tex")
    if os.path.exists(interactions_path):
        generate_table2(data_int, f"{tables_dir}/table2_interactions.tex")
    else:
        print("Skipping Table 2 (interactions): log file not found")
    generate_table3(data_time, data_dist, f"{tables_dir}/table3_robustness.tex")

    # Balance test tables from CSV
    results_dir = "../../Results/regression_results"
    balance_csv = f"{results_dir}/balance_tests.csv"
    if os.path.exists(balance_csv):
        print("\nGenerating balance test tables from CSV...")

        # Applicant characteristics
        char_vars = ['c_single_m~e', 'c_afric', 'c_meast', 'c_europ', 'c_syria']
        char_labels = ['Single Male', 'African', 'Middle Eastern', 'European', 'Syrian']
        generate_balance_table(balance_csv, char_vars, char_labels,
                               f"{tables_dir}/table_balance_tests.tex")

        # Predicted approval rates
        pred_vars = ['c_acce_nt', 'c_acce_pr', 'c_fluc_nt', 'c_fluc_pr']
        pred_labels = ['Predicted Approval (NT)', 'Predicted Approval (Pre)',
                       'Predicted Full Prot. (NT)', 'Predicted Full Prot. (Pre)']
        generate_balance_table(balance_csv, pred_vars, pred_labels,
                               f"{tables_dir}/table_balance_predicted.tex")
    else:
        print(f"\nSkipping balance tables: {balance_csv} not found")

    # DiD summary table from CSV
    did_csv = f"{results_dir}/did_summary.csv"
    if os.path.exists(did_csv):
        print("\nGenerating DiD summary table from CSV...")
        generate_did_summary_table(did_csv, f"{tables_dir}/table_did_summary.tex")
    else:
        print(f"\nSkipping DiD summary table: {did_csv} not found")

    # Stacking results table
    stacking_csv = f"{results_dir}/stacking_results.csv"
    if os.path.exists(stacking_csv):
        print("\nGenerating stacking estimator table...")
        generate_stacking_table(stacking_csv, f"{tables_dir}/table_stacking.tex")
    else:
        print(f"\nSkipping stacking table: {stacking_csv} not found")

    # Placebo test table
    placebo_csv = f"{results_dir}/placebo_residence.csv"
    if os.path.exists(placebo_csv):
        print("\nGenerating placebo residence table...")
        generate_placebo_table(placebo_csv, f"{tables_dir}/table_placebo_residence.tex")
    else:
        print(f"\nSkipping placebo table: {placebo_csv} not found")

    # AfD controls table
    afd_csv = f"{results_dir}/afd_controls.csv"
    if os.path.exists(afd_csv):
        print("\nGenerating AfD controls table...")
        generate_afd_table(afd_csv, f"{tables_dir}/table_afd_controls.tex")
    else:
        print(f"\nSkipping AfD controls table: {afd_csv} not found")

    print("\nDone!")


if __name__ == "__main__":
    main()
