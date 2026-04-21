"""
Generate event study plots from extracted CSV regression results.

This script reads the CSV files and generates all event study plots for BOTH control group versions.
Uses a ggplot2-inspired aesthetic with CI bands and clean styling.
"""

import pathlib
import sys

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from _paths import RESULTS_DIR, FIGURES_DIR, ensure_dirs  # noqa: E402
import logging  # noqa: E402
logger = logging.getLogger(__name__)

# ── Color palette ────────────────────────────────────────────────────────────
COLORS = {
    'primary': '#2C3E50',
    'accent': '#E74C3C',
    'gray': '#7F8C8D',
    'light_gray': '#BDC3C7',
    'bg': '#FAFAFA',
    'grid': '#FFFFFF',
}
PALETTE = ['#2C3E50', '#E74C3C', '#3498DB', '#27AE60', '#F39C12', '#9B59B6']

# ── Global rcParams (ggplot2 aesthetic) ──────────────────────────────────────
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Helvetica', 'Arial', 'DejaVu Sans'],
    'font.size': 11,
    'axes.facecolor': COLORS['bg'],
    'axes.edgecolor': COLORS['light_gray'],
    'axes.labelcolor': COLORS['primary'],
    'axes.labelsize': 12,
    'axes.grid': True,
    'axes.axisbelow': True,
    'grid.color': COLORS['grid'],
    'grid.linewidth': 1.2,
    'xtick.color': COLORS['gray'],
    'ytick.color': COLORS['gray'],
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 9,
    'legend.frameon': True,
    'legend.facecolor': '#FFFFFF',
    'legend.edgecolor': COLORS['light_gray'],
    'figure.facecolor': '#FFFFFF',
    'lines.linewidth': 1.5,
    'lines.markersize': 5,
})


# ── Data loaders ─────────────────────────────────────────────────────────────

def load_results_from_csv(filepath):
    """Load regression results from CSV file."""
    df = pd.read_csv(filepath)
    results = {}
    specs = df['specification'].unique()
    for spec in specs:
        spec_data = df[df['specification'] == spec]
        results[spec] = {}
        for _, row in spec_data.iterrows():
            results[spec][row['time_period']] = (row['coefficient'], row['std_error'])
    return results


def load_interaction_results_from_csv(filepath):
    """Load interaction results from CSV file."""
    df = pd.read_csv(filepath)
    results = {}
    for _, row in df.iterrows():
        outcome, spec, effect_type = row['outcome'], row['specification'], row['effect_type']
        if outcome not in results:
            results[outcome] = {}
        if spec not in results[outcome]:
            results[outcome][spec] = {'base': {}, 'interaction': {}}
        results[outcome][spec][effect_type][row['time_period']] = (row['coefficient'], row['std_error'])

    # Add reference period (t=-1) with zero coefficient for interaction effects
    for outcome in results:
        for spec in results[outcome]:
            if 'interaction' in results[outcome][spec]:
                results[outcome][spec]['interaction'][-1] = (0.0, 0.0)

    return results


# ── Plot functions ───────────────────────────────────────────────────────────

def plot_event_study(data, col_name, output_path, time_range=(-5, 10)):
    """Plot a single event study series with CI band."""
    if col_name not in data or not data[col_name]:
        return

    series = data[col_name]
    times = sorted([t for t in series.keys() if time_range[0] <= t <= time_range[1]])
    if not times:
        return

    coefs = [series[t][0] for t in times]
    ses = [series[t][1] for t in times]
    ci_lo = [c - 1.96 * s for c, s in zip(coefs, ses)]
    ci_hi = [c + 1.96 * s for c, s in zip(coefs, ses)]

    fig, ax = plt.subplots(figsize=(10, 6))

    # Point estimates with error bars
    cis = [1.96 * s for s in ses]
    ax.errorbar(times, coefs, yerr=cis, fmt='o-', color=COLORS['primary'],
                ecolor=COLORS['light_gray'], capsize=3, elinewidth=1, markersize=5, zorder=3)
    # Reference lines
    ax.axhline(y=0, color=COLORS['gray'], linestyle='-', linewidth=0.8)
    ax.axvline(x=-0.5, color=COLORS['accent'], linestyle='--', linewidth=0.8)

    ax.set_xlabel('Months relative to first attack')
    ax.set_ylabel('Effect on approval probability')
    ax.set_xticks(np.arange(time_range[0], time_range[1] + 1, 1))
    ax.set_xlim(time_range[0] - 0.5, time_range[1] + 0.5)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def plot_robustness_comparison(data, col_names, labels, output_path, time_range=(-9, 11)):
    """Plot multiple series for robustness comparisons with colored lines."""
    fig, ax = plt.subplots(figsize=(10, 6))

    n_series = len(col_names)
    for idx, (col_name, label) in enumerate(zip(col_names, labels)):
        if col_name not in data or not data[col_name]:
            continue
        series = data[col_name]
        times = sorted([t for t in series.keys() if time_range[0] <= t <= time_range[1]])
        if not times:
            continue

        coefs = [series[t][0] for t in times]
        ses = [series[t][1] for t in times]
        cis = [1.96 * se for se in ses]
        color = PALETTE[idx % len(PALETTE)]
        offset = (idx - (n_series - 1) / 2) * 0.12
        x_pos = [t + offset for t in times]

        ax.errorbar(x_pos, coefs, yerr=cis, fmt='o-', color=color, ecolor=color,
                    capsize=2, elinewidth=0.8, markersize=4, linewidth=1.0,
                    label=label, alpha=0.85)

    ax.axhline(y=0, color=COLORS['gray'], linestyle='-', linewidth=0.8)
    ax.axvline(x=-0.5, color=COLORS['accent'], linestyle='--', linewidth=0.8)
    ax.set_xlabel('Months relative to first attack')
    ax.set_ylabel('Effect on approval probability')
    ax.set_xticks(np.arange(time_range[0], time_range[1] + 1, 1))
    ax.set_xlim(time_range[0] - 0.5, time_range[1] + 0.5)
    ax.legend(loc='best', fontsize=9)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def plot_interaction_effect(data_int, outcome, spec_name, output_path, time_range=(-5, 10)):
    """Plot interaction effects with CI band."""
    if outcome not in data_int or spec_name not in data_int[outcome]:
        return
    interaction_series = data_int[outcome][spec_name].get('interaction', {})
    if not interaction_series:
        return
    times = sorted([t for t in interaction_series.keys() if time_range[0] <= t <= time_range[1]])
    if not times:
        return

    coefs = [interaction_series[t][0] for t in times]
    ses = [interaction_series[t][1] for t in times]
    ci_lo = [c - 1.96 * s for c, s in zip(coefs, ses)]
    ci_hi = [c + 1.96 * s for c, s in zip(coefs, ses)]

    fig, ax = plt.subplots(figsize=(10, 6))

    cis = [1.96 * s for s in ses]
    ax.errorbar(times, coefs, yerr=cis, fmt='o-', color=COLORS['primary'],
                ecolor=COLORS['light_gray'], capsize=3, elinewidth=1, markersize=5, zorder=3)
    ax.axhline(y=0, color=COLORS['gray'], linestyle='-', linewidth=0.8)
    ax.axvline(x=-0.5, color=COLORS['accent'], linestyle='--', linewidth=0.8)

    ax.set_xlabel('Months relative to first attack')
    ax.set_ylabel('Interaction effect on approval probability')
    ax.set_xticks(np.arange(time_range[0], time_range[1] + 1, 1))
    ax.set_xlim(time_range[0] - 0.5, time_range[1] + 0.5)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def plot_split_sample_forest(did_csv, output_path):
    """Create a horizontal forest plot of yr_post across split samples."""
    df = pd.read_csv(did_csv)

    # Define groups in display order (top to bottom on y-axis, reversed for plotting)
    groups = [
        ("Arson Intensity", [
            ("block_1", "heavy_arso~0", "No Heavy Arson"),
            ("block_1", "heavy_arso~1", "Heavy Arson"),
        ]),
        ("Far-Right Vote Share", [
            ("block_1", "s_far13_0", "Below Median"),
            ("block_1", "s_far13_1", "Above Median"),
        ]),
        ("Applicant Gender", [
            ("block_2", "p_s_single~0", "Not Single Female"),
            ("block_2", "p_s_single~1", "Single Female"),
        ]),
        ("Acceptance Probability", [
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

    lookup = {}
    for _, row in df.iterrows():
        lookup[(row['block'], row['specification'])] = row

    # Build plot data
    labels = []
    coefs = []
    ci_lo = []
    ci_hi = []
    is_header = []
    group_idx = []  # track which group each row belongs to

    current_group = 0
    for group_label, specs in groups:
        labels.append(group_label)
        coefs.append(None)
        ci_lo.append(None)
        ci_hi.append(None)
        is_header.append(True)
        group_idx.append(current_group)

        for block, spec_name, display_label in specs:
            key = (block, spec_name)
            if key in lookup:
                row = lookup[key]
                se = row['std_error']
                if se == 0:
                    continue
                c = row['coefficient']
                labels.append(f"    {display_label}")  # 4-space indent
                coefs.append(c)
                ci_lo.append(c - 1.96 * se)
                ci_hi.append(c + 1.96 * se)
                is_header.append(False)
                group_idx.append(current_group)

        current_group += 1

    # Reverse for plotting (top of chart = first item)
    labels = labels[::-1]
    coefs = coefs[::-1]
    ci_lo = ci_lo[::-1]
    ci_hi = ci_hi[::-1]
    is_header = is_header[::-1]
    group_idx = group_idx[::-1]

    fig, ax = plt.subplots(figsize=(8, max(6, len(labels) * 0.35)))

    y_positions = list(range(len(labels)))

    # Alternating group shading
    unique_groups = sorted(set(group_idx))
    for g in unique_groups:
        positions_in_group = [y for y, gi in zip(y_positions, group_idx) if gi == g]
        if not positions_in_group:
            continue
        y_min = min(positions_in_group) - 0.4
        y_max = max(positions_in_group) + 0.4
        if g % 2 == 0:
            ax.axhspan(y_min, y_max, color='#F0F0F0', zorder=0)

    # Plot CI lines and markers (no errorbar caps)
    for i, (lbl, c, lo, hi, hdr) in enumerate(zip(labels, coefs, ci_lo, ci_hi, is_header)):
        if not hdr and c is not None:
            ax.plot([lo, hi], [i, i], color=COLORS['primary'], linewidth=1.5, zorder=2)
            ax.plot(c, i, 'o', color=COLORS['primary'], markersize=6, zorder=3)

    # Vertical dashed zero line
    ax.axvline(x=0, color=COLORS['accent'], linestyle='--', linewidth=0.8)

    # Y-axis labels
    ax.set_yticks(y_positions)
    ax.set_yticklabels(labels, fontsize=9)

    # Bold the group headers
    for i, hdr in enumerate(is_header):
        if hdr:
            ax.get_yticklabels()[i].set_fontweight('bold')

    ax.set_xlabel('Post-treatment effect (pp)', fontsize=11)

    # Remove left spine and y tick marks
    ax.spines['left'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
    ax.tick_params(axis='y', length=0)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"   Saved forest plot to {output_path}")


def plot_balance_panels(data, col_names, labels, output_path, time_range=(-5, 10)):
    """Plot balance test results as a panel grid (2 rows x 3 cols)."""
    n_vars = len(col_names)
    n_cols = 3
    n_rows = 2
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(14, 7), sharex=True)
    axes_flat = axes.flatten()

    for idx, (col_name, label) in enumerate(zip(col_names, labels)):
        ax = axes_flat[idx]
        color = PALETTE[idx % len(PALETTE)]

        if col_name not in data or not data[col_name]:
            ax.set_title(label, fontsize=10, color=COLORS['primary'])
            ax.text(0.5, 0.5, 'No data', transform=ax.transAxes, ha='center', va='center')
            continue

        series = data[col_name]
        times = sorted([t for t in series.keys() if time_range[0] <= t <= time_range[1]])
        if not times:
            ax.set_title(label, fontsize=10, color=COLORS['primary'])
            continue

        coefs = [series[t][0] for t in times]
        ses = [series[t][1] for t in times]
        ci_lo = [c - 1.96 * s for c, s in zip(coefs, ses)]
        ci_hi = [c + 1.96 * s for c, s in zip(coefs, ses)]

        cis = [1.96 * s for s in ses]
        ax.errorbar(times, coefs, yerr=cis, fmt='o-', color=color,
                    ecolor=color, capsize=2, elinewidth=0.8, markersize=3, alpha=0.7, zorder=3)
        ax.axhline(y=0, color=COLORS['gray'], linestyle='-', linewidth=0.8)
        ax.axvline(x=-0.5, color=COLORS['accent'], linestyle='--', linewidth=0.8)
        ax.set_title(label, fontsize=10, color=COLORS['primary'])
        ax.set_xticks(np.arange(time_range[0], time_range[1] + 1, 2))
        ax.set_xlim(time_range[0] - 0.5, time_range[1] + 0.5)

    # Hide unused subplots
    for idx in range(n_vars, n_rows * n_cols):
        axes_flat[idx].set_visible(False)

    # Shared axis labels
    fig.text(0.5, 0.02, 'Months relative to first attack', ha='center', fontsize=12,
             color=COLORS['primary'])
    fig.text(0.02, 0.5, 'Effect on approval probability', va='center', rotation='vertical',
             fontsize=12, color=COLORS['primary'])

    plt.tight_layout(rect=[0.04, 0.04, 1, 1])
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


# ── Version-specific plots ───────────────────────────────────────────────────

def generate_plots_for_version(version_name, main_csv, figures_dir):
    """Generate all plots for a specific control group version."""
    suffix = f"_{version_name}"

    print(f"\n{'='*80}")
    print(f"GENERATING PLOTS: {version_name.upper()} VERSION")
    print(f"{'='*80}\n")

    # Main specification plots
    print("1. Main specification plots...")
    data_main = load_results_from_csv(main_csv)
    spec_labels = {
        'acce_1': 'Full Sample', 'acce_2': 'Residence FE', 'acce_3': 'Regular Apps',
        'acce_4': 'Diff. County', 'acce_5': 'Non-MENA', 'acce_6': 'Low Acc. Prob.',
        'acce_7': 'Regular + Res. FE', 'fluc_1': 'Full Sample', 'fluc_2': 'Residence FE',
        'fluc_3': 'Regular Apps', 'fluc_4': 'Diff. County', 'fluc_5': 'Non-MENA',
        'fluc_6': 'Low Acc. Prob.', 'fluc_7': 'Regular + Res. FE'
    }
    for spec in spec_labels:
        if spec in data_main:
            spec_num = spec.split('_')[1]
            outcome = spec.split('_')[0]
            plot_event_study(data_main, spec,
                             f'{figures_dir}/fig_main_spec{spec_num}_{outcome}{suffix}.png',
                             time_range=(-5, 10))

    # Preferred specifications for main figures
    plot_event_study(data_main, 'acce_2',
                     f'{figures_dir}/fig_event_study_acce{suffix}.png',
                     time_range=(-5, 10))
    plot_event_study(data_main, 'fluc_2',
                     f'{figures_dir}/fig_event_study_full{suffix}.png',
                     time_range=(-5, 10))

    # Sample comparison plots
    plot_robustness_comparison(data_main,
                               ['acce_1', 'acce_3', 'acce_4', 'acce_5', 'acce_6'],
                               ['Full Sample', 'Regular Apps', 'Diff. County',
                                'Non-MENA', 'Low Acc. Prob.'],
                               f'{figures_dir}/fig_main_samples_acce{suffix}.png',
                               time_range=(-5, 10))
    plot_robustness_comparison(data_main,
                               ['fluc_1', 'fluc_3', 'fluc_4', 'fluc_5', 'fluc_6'],
                               ['Full Sample', 'Regular Apps', 'Diff. County',
                                'Non-MENA', 'Low Acc. Prob.'],
                               f'{figures_dir}/fig_main_samples_fluc{suffix}.png',
                               time_range=(-5, 10))
    print("   Done")


def main():
    """Main function - generates plots for BOTH control group versions."""
    ensure_dirs()
    results_dir = RESULTS_DIR
    figures_dir = FIGURES_DIR

    print("=" * 80)
    print("GENERATING ALL EVENT STUDY PLOTS")
    print("=" * 80)

    # Generate plots for both versions
    generate_plots_for_version("nevertreated",
                               f"{results_dir}/main_ols_results_nevertreated.csv",
                               figures_dir)
    generate_plots_for_version("notyet",
                               f"{results_dir}/main_ols_results_notyet.csv",
                               figures_dir)

    # ── Shared plots (interactions, robustness) ──────────────────────────────
    print(f"\n{'='*80}")
    print("GENERATING SHARED PLOTS (interactions, robustness)")
    print(f"{'='*80}\n")

    # 1. Interaction plots
    print("1. Interaction plots...")
    data_int = load_interaction_results_from_csv(f"{results_dir}/interaction_results.csv")
    for outcome in ['acce', 'fluc']:
        if outcome in data_int:
            for spec in data_int[outcome].keys():
                spec_clean = spec.replace('~', '_')
                plot_interaction_effect(data_int, outcome, spec,
                                       f'{figures_dir}/fig_interaction_{spec_clean}_{outcome}.png',
                                       time_range=(-5, 10))
    print("   Done")

    # 2. Distance robustness
    print("2. Distance robustness plots...")
    data_dist = load_results_from_csv(f"{results_dir}/robustness_distances.csv")
    plot_robustness_comparison(data_dist,
                               ['acce_10km', 'acce_25km', 'acce_50km'],
                               ['10km', '25km (main)', '50km'],
                               f'{figures_dir}/fig_rob_distances_acce.png',
                               time_range=(-9, 11))
    plot_robustness_comparison(data_dist,
                               ['fluc_10km', 'fluc_25km', 'fluc_50km'],
                               ['10km', '25km (main)', '50km'],
                               f'{figures_dir}/fig_rob_distances_fluc.png',
                               time_range=(-9, 11))
    print("   Done")

    # 3. Timeframe robustness
    print("3. Timeframe robustness plots...")
    data_time = load_results_from_csv(f"{results_dir}/robustness_timeframe.csv")
    plot_robustness_comparison(data_time,
                               ['acce_2018', 'acce_2017', 'acce_2016'],
                               ['2015-2018', '2015-2017', '2015-2016'],
                               f'{figures_dir}/fig_rob_timeframe_acce.png',
                               time_range=(-9, 11))
    plot_robustness_comparison(data_time,
                               ['fluc_2018', 'fluc_2017', 'fluc_2016'],
                               ['2015-2018', '2015-2017', '2015-2016'],
                               f'{figures_dir}/fig_rob_timeframe_fluc.png',
                               time_range=(-9, 11))
    print("   Done")

    # 4. Max duration robustness
    print("4. Max duration robustness plots...")
    data_dur = load_results_from_csv(f"{results_dir}/robustness_max_duration.csv")
    plot_robustness_comparison(data_dur,
                               ['acce_18', 'acce_24'],
                               ['18 months', '24 months'],
                               f'{figures_dir}/fig_rob_duration_acce.png',
                               time_range=(-9, 11))
    print("   Done")

    # 5. Residence treatment
    print("5. Residence treatment plots...")
    data_res = load_results_from_csv(f"{results_dir}/residence_treatment.csv")
    plot_event_study(data_res, 'acce_1',
                     f'{figures_dir}/fig_residence_treatment_acce.png',
                     time_range=(-5, 10))
    plot_event_study(data_res, 'fluc_1',
                     f'{figures_dir}/fig_residence_treatment_fluc.png',
                     time_range=(-5, 10))
    print("   Done")

    # 6. Balance test plots (panel grids)
    balance_csv = f"{results_dir}/balance_tests.csv"
    if os.path.exists(balance_csv):
        print("6. Balance test plots...")
        balance_df = pd.read_csv(balance_csv)
        # Convert to dict format
        balance_data = {}
        for var in balance_df['variable'].unique():
            var_df = balance_df[balance_df['variable'] == var]
            balance_data[var] = {}
            for _, row in var_df.iterrows():
                balance_data[var][int(row['time_period'])] = (row['coefficient'], row['std_error'])
            # Add reference period
            balance_data[var][-1] = (0.0, 0.0)

        # Applicant characteristics
        char_vars = ['c_single_m~e', 'c_afric', 'c_meast', 'c_europ', 'c_syria']
        char_labels = ['Single Male', 'African', 'Middle Eastern', 'European', 'Syrian']
        plot_balance_panels(balance_data, char_vars, char_labels,
                            f'{figures_dir}/fig_balance_characteristics.png',
                            time_range=(-5, 10))

        # Predicted approval rates
        pred_vars = ['c_acce_nt', 'c_acce_pr', 'c_fluc_nt', 'c_fluc_pr']
        pred_labels = ['Pred. Approval (NT)', 'Pred. Approval (Pre)',
                       'Pred. Full Prot. (NT)', 'Pred. Full Prot. (Pre)']
        plot_balance_panels(balance_data, pred_vars, pred_labels,
                            f'{figures_dir}/fig_balance_predicted.png',
                            time_range=(-5, 10))
        print("   Done")
    else:
        print(f"6. Skipping balance plots: {balance_csv} not found")

    # 7. DiD split sample forest plot
    did_csv = f"{results_dir}/did_summary.csv"
    if os.path.exists(did_csv):
        print("7. DiD split sample forest plot...")
        plot_split_sample_forest(did_csv, f'{figures_dir}/fig_did_split_samples.png')
        print("   Done")
    else:
        print(f"7. Skipping forest plot: {did_csv} not found")

    # 8. Stacking estimator event study
    stacking_csv = f"{results_dir}/stacking_results.csv"
    if os.path.exists(stacking_csv):
        print("8. Stacking estimator plots...")
        data_stack = load_results_from_csv(stacking_csv)
        for spec in data_stack:
            outcome = spec.split('_')[0]
            spec_clean = spec.replace('~', '_')
            plot_event_study(data_stack, spec,
                             f'{figures_dir}/fig_stacking_{spec_clean}.png',
                             time_range=(-5, 10))
        # Comparison plot: not-yet vs never-treated
        stack_acce = [s for s in data_stack if s.startswith('acce_')]
        stack_fluc = [s for s in data_stack if s.startswith('fluc_')]
        if stack_acce:
            plot_robustness_comparison(data_stack, stack_acce,
                                       [s.replace('acce_', '') for s in stack_acce],
                                       f'{figures_dir}/fig_stacking_comparison_acce.png',
                                       time_range=(-5, 10))
        if stack_fluc:
            plot_robustness_comparison(data_stack, stack_fluc,
                                       [s.replace('fluc_', '') for s in stack_fluc],
                                       f'{figures_dir}/fig_stacking_comparison_fluc.png',
                                       time_range=(-5, 10))
        print("   Done")
    else:
        print(f"8. Skipping stacking plots: {stacking_csv} not found")

    # 9. Placebo residence event study
    placebo_csv = f"{results_dir}/placebo_residence.csv"
    if os.path.exists(placebo_csv):
        print("9. Placebo residence plots...")
        data_plac = load_results_from_csv(placebo_csv)
        for spec in data_plac:
            spec_clean = spec.replace('~', '_')
            fig, ax = plt.subplots(figsize=(10, 6))
            series = data_plac[spec]
            times = sorted([t for t in series.keys() if -5 <= t <= 10])
            if times:
                coefs = [series[t][0] for t in times]
                ses = [series[t][1] for t in times]
                cis = [1.96 * s for s in ses]
                ax.errorbar(times, coefs, yerr=cis, fmt='o-', color=COLORS['primary'],
                            ecolor=COLORS['light_gray'], capsize=3, elinewidth=1, markersize=5, zorder=3)
                ax.axhline(y=0, color=COLORS['gray'], linestyle='-', linewidth=0.8)
                ax.axvline(x=-0.5, color=COLORS['accent'], linestyle='--', linewidth=0.8)
                ax.set_xlabel('Months relative to first attack')
                ax.set_ylabel('Effect on approval probability')
                ax.set_title('Placebo Test: Residence-Based Treatment\n(Expected: No Effect)',
                             fontsize=12, color=COLORS['primary'])
                ax.set_xticks(np.arange(-5, 11, 1))
                ax.set_xlim(-5.5, 10.5)
            plt.tight_layout()
            plt.savefig(f'{figures_dir}/fig_placebo_{spec_clean}.png', dpi=300, bbox_inches='tight')
            plt.close()
        print("   Done")
    else:
        print(f"9. Skipping placebo plots: {placebo_csv} not found")

    # 10. AfD controls comparison
    afd_csv = f"{results_dir}/afd_controls.csv"
    main_csv = f"{results_dir}/main_ols_results_nevertreated.csv"
    if os.path.exists(afd_csv):
        print("10. AfD controls plots...")
        data_afd = load_results_from_csv(afd_csv)
        # Individual event studies
        for spec in data_afd:
            spec_clean = spec.replace('~', '_')
            plot_event_study(data_afd, spec,
                             f'{figures_dir}/fig_afd_{spec_clean}.png',
                             time_range=(-5, 10))
        # Overlay with main results if available
        if os.path.exists(main_csv):
            data_main_overlay = load_results_from_csv(main_csv)
            # Acceptance: main vs AfD-controlled
            acce_afd_specs = [s for s in data_afd if s.startswith('acce_')]
            if 'acce_2' in data_main_overlay and acce_afd_specs:
                combined = {'acce_2_main': data_main_overlay.get('acce_2', {})}
                combined.update({s: data_afd[s] for s in acce_afd_specs})
                labels = ['Main (Res. FE)'] + [s.replace('acce_', 'AfD ') for s in acce_afd_specs]
                plot_robustness_comparison(combined, list(combined.keys()), labels,
                                           f'{figures_dir}/fig_afd_vs_main_acce.png',
                                           time_range=(-5, 10))
        print("   Done")
    else:
        print(f"10. Skipping AfD plots: {afd_csv} not found")

    print(f"\n{'='*80}")
    print("ALL PLOTS GENERATED SUCCESSFULLY!")
    print(f"{'='*80}\n")
    print(f"Plots saved to: {figures_dir}/")
    print("\nMain specification plots have two versions:")
    print("  - *_nevertreated.png (includes never treated units - PREFERRED)")
    print("  - *_notyet.png (excludes never treated units)")
    print()


if __name__ == "__main__":
    main()
