"""
Extract all regression results from Stata log files and save as CSV files.

This script parses Stata log files containing event study regression results
and exports them to CSV format for easier analysis and manipulation.
"""

from __future__ import annotations

import csv
import logging
import os
import pathlib
import re
import sys

import pandas as pd

# Make parsers importable when running this script directly (its filename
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
from _paths import LOGS_DIR, RESULTS_DIR, ensure_dirs, configure_logging  # noqa: E402

logger = logging.getLogger(__name__)


def parse_bootstrap_log(filepath):
    """Parse wild bootstrap log to extract p-values."""
    rows = []
    current_spec = ""
    current_var = ""
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('=== '):
                current_spec = line.strip('= ')
            elif 'Bootstrap:' in line or 'cgmwildboot:' in line:
                current_var = line.split(':', 1)[1].strip() if ':' in line else line
            elif 'p-value' in line and ('=' in line or ':' in line):
                try:
                    # Handle both "p-value = 0.05" and "p-value: 0.05" formats
                    if '=' in line:
                        p_val = float(line.split('=')[1].strip())
                    else:
                        p_val = float(line.split(':')[-1].strip())
                    rows.append({'specification': current_spec, 'test': current_var, 'p_value': p_val})
                except (ValueError, IndexError):
                    pass
    return rows


def parse_descriptive_log(filepath):
    """Parse descriptive treatment log for key statistics."""
    stats = {}
    with open(filepath, 'r') as f:
        content = f.read()
    for m in re.finditer(r'Step (\d+).*?:\s*([\d,]+)\s*person-months.*?([\d,]+)\s*persons', content):
        step = m.group(1)
        stats[f'step{step}_person_months'] = int(m.group(2).replace(',', ''))
        stats[f'step{step}_persons'] = int(m.group(3).replace(',', ''))
    m = re.search(r'Treated offices:\s*(\d+)', content)
    if m: stats['n_treated_offices'] = int(m.group(1))
    m = re.search(r'N accepted.*?:\s*(\d+)', content)
    if m: stats['n_accepted'] = int(m.group(1))
    m = re.search(r'N total applicants:\s*(\d+)', content)
    if m: stats['n_total_applicants'] = int(m.group(1))
    return stats


def export_simple_results_to_csv(results_dict, output_path, specification_name=""):
    """
    Export simple regression results (coef, se) to CSV.

    Args:
        results_dict: Dictionary with structure {spec_name: {time: (coef, se)}}
        output_path: Path to save CSV file
        specification_name: Optional name to describe the specification
    """
    rows = []

    for spec_name, time_data in results_dict.items():
        for time_period, (coef, se) in time_data.items():
            # Calculate t-statistic and p-value approximation
            if se > 0:
                t_stat = coef / se
                # Significance levels
                if abs(t_stat) > 2.576:
                    sig_level = "***"
                elif abs(t_stat) > 1.96:
                    sig_level = "**"
                elif abs(t_stat) > 1.645:
                    sig_level = "*"
                else:
                    sig_level = ""
            else:
                t_stat = None
                sig_level = ""

            rows.append({
                'specification': spec_name,
                'outcome': spec_name.split('_')[0] if '_' in spec_name else spec_name,
                'time_period': time_period,
                'coefficient': coef,
                'std_error': se,
                't_statistic': t_stat,
                'significance': sig_level,
                'specification_type': specification_name
            })

    # Sort by specification and time period
    rows.sort(key=lambda x: (x['specification'], x['time_period']))

    # Write to CSV
    if rows:
        df = pd.DataFrame(rows)
        df.to_csv(output_path, index=False, float_format='%.6f')
        logger.info("Exported %d coefficients to %s", len(rows), output_path)
        return df
    else:
        logger.warning("No data to export for %s", output_path)
        return None


def export_interaction_results_to_csv(results_dict, output_path):
    """
    Export interaction regression results to CSV.

    Args:
        results_dict: Dictionary with structure {outcome: {spec: {'base': {}, 'interaction': {}}}}
        output_path: Path to save CSV file
    """
    rows = []

    for outcome, specs in results_dict.items():
        for spec_name, effects in specs.items():
            # Base effects
            for time_period, (coef, se) in effects.get('base', {}).items():
                if se > 0:
                    t_stat = coef / se
                    if abs(t_stat) > 2.576:
                        sig_level = "***"
                    elif abs(t_stat) > 1.96:
                        sig_level = "**"
                    elif abs(t_stat) > 1.645:
                        sig_level = "*"
                    else:
                        sig_level = ""
                else:
                    t_stat = None
                    sig_level = ""

                rows.append({
                    'outcome': outcome,
                    'specification': spec_name,
                    'effect_type': 'base',
                    'time_period': time_period,
                    'coefficient': coef,
                    'std_error': se,
                    't_statistic': t_stat,
                    'significance': sig_level
                })

            # Interaction effects
            for time_period, (coef, se) in effects.get('interaction', {}).items():
                if se > 0:
                    t_stat = coef / se
                    if abs(t_stat) > 2.576:
                        sig_level = "***"
                    elif abs(t_stat) > 1.96:
                        sig_level = "**"
                    elif abs(t_stat) > 1.645:
                        sig_level = "*"
                    else:
                        sig_level = ""
                else:
                    t_stat = None
                    sig_level = ""

                rows.append({
                    'outcome': outcome,
                    'specification': spec_name,
                    'effect_type': 'interaction',
                    'time_period': time_period,
                    'coefficient': coef,
                    'std_error': se,
                    't_statistic': t_stat,
                    'significance': sig_level
                })

    # Sort by outcome, specification, effect type, and time period
    rows.sort(key=lambda x: (x['outcome'], x['specification'], x['effect_type'], x['time_period']))

    # Write to CSV
    if rows:
        df = pd.DataFrame(rows)
        df.to_csv(output_path, index=False, float_format='%.6f')
        logger.info("Exported %d coefficients to %s", len(rows), output_path)
        return df
    else:
        logger.warning("No data to export for %s", output_path)
        return None


def create_wide_format_csv(results_dict, output_path):
    """
    Create a wide-format CSV where each specification is a column.

    Args:
        results_dict: Dictionary with structure {spec_name: {time: (coef, se)}}
        output_path: Path to save CSV file
    """
    if not results_dict:
        logger.warning("No data to export for %s", output_path)
        return None

    # Get all unique time periods
    time_periods = set()
    for time_data in results_dict.values():
        time_periods.update(time_data.keys())
    time_periods = sorted(time_periods)

    # Create rows
    rows = []
    for time_period in time_periods:
        row = {'time_period': time_period}

        for spec_name, time_data in results_dict.items():
            if time_period in time_data:
                coef, se = time_data[time_period]
                row[f'{spec_name}_coef'] = coef
                row[f'{spec_name}_se'] = se

                # Add significance
                if se > 0:
                    t_stat = abs(coef / se)
                    if t_stat > 2.576:
                        sig = "***"
                    elif t_stat > 1.96:
                        sig = "**"
                    elif t_stat > 1.645:
                        sig = "*"
                    else:
                        sig = ""
                else:
                    sig = ""
                row[f'{spec_name}_sig'] = sig
            else:
                row[f'{spec_name}_coef'] = None
                row[f'{spec_name}_se'] = None
                row[f'{spec_name}_sig'] = ""

        rows.append(row)

    # Write to CSV
    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False, float_format='%.6f')
    logger.info("Exported wide format to %s", output_path)
    return df


def main():
    """Main function to extract all regression results."""

    # Define paths — prefer new log directory if it exists and has logs
    logs_dir_new = "../logs/next_transfer_out/log"
    logs_dir_old = "../logs/20260310_transfer_out/log"
    if os.path.exists(logs_dir_new) and any(f.endswith('.log') for f in os.listdir(logs_dir_new)):
        logs_dir = logs_dir_new
    else:
        logs_dir = logs_dir_old
    ensure_dirs()
    output_dir = RESULTS_DIR

    logger.info("Extracting all regression results to CSV")

    # Dictionary to store all results
    all_results = {}

    # 1. Main specification (OLS) - Both versions
    logger.info("1. Parsing main OLS specification...")
    try:
        # Version 1: Not yet treated (excludes never treated units)
        data_main_notyet = parse_esttab_log(return_stars=False, filepath=f"{logs_dir}/06a_ols_specification.log", use_nevertreated=False)
        if data_main_notyet:
            all_results['main_ols_notyet'] = data_main_notyet
            export_simple_results_to_csv(
                data_main_notyet,
                f"{output_dir}/main_ols_results_notyet.csv",
                "Main OLS - Not Yet Treated"
            )
            create_wide_format_csv(
                data_main_notyet,
                f"{output_dir}/main_ols_results_notyet_wide.csv"
            )
        logger.info("   Not yet treated version: %s", list(data_main_notyet.keys()))

        # Version 2: Including never treated units (main preferred specification)
        data_main_nevertreated = parse_esttab_log(return_stars=False, filepath=f"{logs_dir}/06a_ols_specification.log", use_nevertreated=True)
        if data_main_nevertreated:
            all_results['main_ols_nevertreated'] = data_main_nevertreated
            export_simple_results_to_csv(
                data_main_nevertreated,
                f"{output_dir}/main_ols_results_nevertreated.csv",
                "Main OLS - With Never Treated"
            )
            create_wide_format_csv(
                data_main_nevertreated,
                f"{output_dir}/main_ols_results_nevertreated_wide.csv"
            )
            # Also save as default "main" version (backwards compatible)
            export_simple_results_to_csv(
                data_main_nevertreated,
                f"{output_dir}/main_ols_results.csv",
                "Main OLS Specification"
            )
            create_wide_format_csv(
                data_main_nevertreated,
                f"{output_dir}/main_ols_results_wide.csv"
            )
        logger.info("   Never treated version: %s", list(data_main_nevertreated.keys()))
    except (FileNotFoundError, OSError, ValueError):
        logger.exception("Error parsing main OLS log")
        raise

    # 2. Interactions
    logger.info("2. Parsing interaction specifications...")
    interactions_path = f"{logs_dir}/08_interactions.log"
    if os.path.exists(interactions_path):
        try:
            data_int = parse_esttab_with_interactions(interactions_path)
            if data_int:
                all_results['interactions'] = data_int
                export_interaction_results_to_csv(
                    data_int,
                    f"{output_dir}/interaction_results.csv"
                )
                if 'acce' in data_int:
                    logger.info("   Found acceptance specifications: %s", list(data_int['acce'].keys()))
                if 'fluc' in data_int:
                    logger.info("   Found full protection specifications: %s", list(data_int['fluc'].keys()))
        except (FileNotFoundError, OSError, ValueError):
            logger.warning("Skipping interactions due to parse error", exc_info=True)
    else:
        logger.warning("   Skipping: %s not found", interactions_path)

    # 3. Robustness: Distance thresholds
    logger.info("3. Parsing distance robustness checks...")
    try:
        data_dist = parse_esttab_log(return_stars=False, filepath=f"{logs_dir}/09_rob_distances.log", evt_min=-9, evt_max=12)
        if data_dist:
            all_results['distances'] = data_dist
            export_simple_results_to_csv(
                data_dist,
                f"{output_dir}/robustness_distances.csv",
                "Distance Thresholds"
            )
            create_wide_format_csv(
                data_dist,
                f"{output_dir}/robustness_distances_wide.csv"
            )
        logger.info("   Found specifications: %s", list(data_dist.keys()))
    except (FileNotFoundError, OSError, ValueError):
        logger.warning("Skipping distance robustness: parse error", exc_info=True)

    # 4. Robustness: Timeframe
    logger.info("4. Parsing timeframe robustness checks...")
    try:
        data_time = parse_esttab_log(return_stars=False, filepath=f"{logs_dir}/10_rob_timeframe.log", evt_min=-9, evt_max=12)
        if data_time:
            all_results['timeframe'] = data_time
            export_simple_results_to_csv(
                data_time,
                f"{output_dir}/robustness_timeframe.csv",
                "Timeframe Variations"
            )
            create_wide_format_csv(
                data_time,
                f"{output_dir}/robustness_timeframe_wide.csv"
            )
        logger.info("   Found specifications: %s", list(data_time.keys()))
    except (FileNotFoundError, OSError, ValueError):
        logger.warning("Skipping timeframe robustness: parse error", exc_info=True)

    # 5. Robustness: Maximum duration
    logger.info("5. Parsing max duration robustness checks...")
    try:
        data_dur = parse_esttab_log(return_stars=False, filepath=f"{logs_dir}/11_rob_max_duration.log", evt_min=-9, evt_max=12)
        if data_dur:
            all_results['max_duration'] = data_dur
            export_simple_results_to_csv(
                data_dur,
                f"{output_dir}/robustness_max_duration.csv",
                "Maximum Duration"
            )
            create_wide_format_csv(
                data_dur,
                f"{output_dir}/robustness_max_duration_wide.csv"
            )
        logger.info("   Found specifications: %s", list(data_dur.keys()))
    except (FileNotFoundError, OSError, ValueError):
        logger.warning("Skipping max duration robustness: parse error", exc_info=True)

    # 6. Residence treatment
    logger.info("6. Parsing residence treatment specification...")
    try:
        data_res = parse_esttab_log(return_stars=False, filepath=f"{logs_dir}/12_residence_treatment.log", evt_min=-9, evt_max=12)
        if data_res:
            all_results['residence_treatment'] = data_res
            export_simple_results_to_csv(
                data_res,
                f"{output_dir}/residence_treatment.csv",
                "Residence Treatment"
            )
            create_wide_format_csv(
                data_res,
                f"{output_dir}/residence_treatment_wide.csv"
            )
        logger.info("   Found specifications: %s", list(data_res.keys()))
    except (FileNotFoundError, OSError, ValueError):
        logger.warning("Skipping residence treatment: parse error", exc_info=True)

    # 7. News specification (if exists)
    logger.info("7. Parsing news specification...")
    try:
        data_news = parse_esttab_log(return_stars=False, filepath=f"{logs_dir}/07_news_specification.log")
        if data_news:
            all_results['news'] = data_news
            export_simple_results_to_csv(
                data_news,
                f"{output_dir}/news_specification.csv",
                "News Specification"
            )
            create_wide_format_csv(
                data_news,
                f"{output_dir}/news_specification_wide.csv"
            )
        logger.info("   Found specifications: %s", list(data_news.keys()))
    except (FileNotFoundError, OSError, ValueError):
        logger.warning("Skipping news specification: parse error", exc_info=True)

    # 8. DiD model summary
    logger.info("8. Parsing DiD model results...")
    try:
        did_path = f"{logs_dir}/13_did_model.log"
        if os.path.exists(did_path):
            did_data = parse_did_model_log(did_path)
            if did_data:
                did_rows = []
                for block_key, cols in did_data.items():
                    for col_name, stats in cols.items():
                        if 'yr_post' in stats:
                            coef, se = stats['yr_post']
                            t_stat = coef / se if se > 0 else None
                            # Use stars parsed directly from Stata log
                            sig = stats.get('significance', '')
                            did_rows.append({
                                'block': block_key,
                                'specification': col_name,
                                'coefficient': coef,
                                'std_error': se,
                                't_statistic': t_stat,
                                'significance': sig,
                                'N': stats.get('N', None),
                                'mean_outcome': stats.get('mean_outcome', None),
                                'mean_approved': stats.get('mean_approved', None),
                                'persons': stats.get('persons', None),
                            })
                if did_rows:
                    df_did = pd.DataFrame(did_rows)
                    df_did.to_csv(f"{output_dir}/did_summary.csv", index=False, float_format='%.6f')
                    logger.info("   Exported %d DiD specifications to did_summary.csv", len(did_rows))
                else:
                    logger.warning("   No DiD results found")
            else:
                logger.warning("   No DiD blocks parsed")
        else:
            logger.warning("   Skipping: %s not found", did_path)
    except (FileNotFoundError, OSError, ValueError, KeyError):
        logger.warning("Skipping DiD model: parse error", exc_info=True)

    # 9. Balance tests
    logger.info("9. Parsing balance test results...")
    try:
        bal_path = f"{logs_dir}/14_balancing.log"
        if os.path.exists(bal_path):
            bal_data = parse_balancing_log(bal_path)
            if bal_data:
                bal_rows = []
                for col_name, time_data in bal_data.items():
                    for time_period, (coef, se) in time_data.items():
                        if se > 0:
                            t_stat = coef / se
                            if abs(t_stat) > 2.576:
                                sig = "***"
                            elif abs(t_stat) > 1.96:
                                sig = "**"
                            elif abs(t_stat) > 1.645:
                                sig = "*"
                            else:
                                sig = ""
                        else:
                            t_stat = None
                            sig = ""
                        bal_rows.append({
                            'variable': col_name,
                            'time_period': time_period,
                            'coefficient': coef,
                            'std_error': se,
                            't_statistic': t_stat,
                            'significance': sig,
                        })
                if bal_rows:
                    bal_rows.sort(key=lambda x: (x['variable'], x['time_period']))
                    df_bal = pd.DataFrame(bal_rows)
                    df_bal.to_csv(f"{output_dir}/balance_tests.csv", index=False, float_format='%.6f')
                    logger.info("   Exported %d balance test coefficients to balance_tests.csv", len(bal_rows))
                else:
                    logger.warning("   No balance test results found")
            else:
                logger.warning("   No balance test blocks parsed")
        else:
            logger.warning("   Skipping: %s not found", bal_path)
    except (FileNotFoundError, OSError, ValueError, KeyError):
        logger.warning("Skipping balance tests: parse error", exc_info=True)

    # 10. Stacking estimator
    logger.info("10. Parsing stacking estimator...")
    stack_path = f"{logs_dir}/15_stacking.log"
    if os.path.exists(stack_path):
        try:
            data_stack = parse_esttab_log(return_stars=False, filepath=stack_path)
            if data_stack:
                all_results['stacking'] = data_stack
                export_simple_results_to_csv(data_stack, f"{output_dir}/stacking_results.csv", "Stacking Estimator")
                create_wide_format_csv(data_stack, f"{output_dir}/stacking_results_wide.csv")
            logger.info("   Found specifications: %s", list(data_stack.keys()) if data_stack else [])
        except (FileNotFoundError, OSError, ValueError):
            logger.warning("Skipping stacking: parse error", exc_info=True)
    else:
        logger.warning("   Skipping: %s not found", stack_path)

    # 11. Wild bootstrap
    logger.info("11. Parsing wild bootstrap p-values...")
    boot_path = f"{logs_dir}/17_wild_bootstrap.log"
    if os.path.exists(boot_path):
        try:
            boot_rows = parse_bootstrap_log(boot_path)
            if boot_rows:
                df_boot = pd.DataFrame(boot_rows)
                df_boot.to_csv(f"{output_dir}/wild_bootstrap.csv", index=False, float_format='%.6f')
                logger.info("   Exported %d bootstrap p-values to wild_bootstrap.csv", len(boot_rows))
            else:
                logger.warning("   No bootstrap results found")
        except (FileNotFoundError, OSError, ValueError):
            logger.warning("Skipping wild bootstrap: parse error", exc_info=True)
    else:
        logger.warning("   Skipping: %s not found", boot_path)

    # 12. Placebo residence
    logger.info("12. Parsing placebo residence test...")
    plac_path = f"{logs_dir}/18_placebo_residence.log"
    if os.path.exists(plac_path):
        try:
            data_plac = parse_esttab_log(return_stars=False, filepath=plac_path)
            if data_plac:
                all_results['placebo_residence'] = data_plac
                export_simple_results_to_csv(data_plac, f"{output_dir}/placebo_residence.csv", "Placebo Residence")
                create_wide_format_csv(data_plac, f"{output_dir}/placebo_residence_wide.csv")
            logger.info("   Found specifications: %s", list(data_plac.keys()) if data_plac else [])
        except (FileNotFoundError, OSError, ValueError):
            logger.warning("Skipping placebo residence: parse error", exc_info=True)
    else:
        logger.warning("   Skipping: %s not found", plac_path)

    # 13. AfD controls
    logger.info("13. Parsing AfD controls...")
    afd_path = f"{logs_dir}/16_afd_controls.log"
    if os.path.exists(afd_path):
        try:
            data_afd = parse_esttab_log(return_stars=False, filepath=afd_path)
            if data_afd:
                all_results['afd_controls'] = data_afd
                export_simple_results_to_csv(data_afd, f"{output_dir}/afd_controls.csv", "AfD Controls")
                create_wide_format_csv(data_afd, f"{output_dir}/afd_controls_wide.csv")
            logger.info("   Found specifications: %s", list(data_afd.keys()) if data_afd else [])
        except (FileNotFoundError, OSError, ValueError):
            logger.warning("Skipping AfD controls: parse error", exc_info=True)
    else:
        logger.warning("   Skipping: %s not found", afd_path)

    # 14. Descriptive treatment
    logger.info("14. Parsing descriptive treatment statistics...")
    desc_path = f"{logs_dir}/19_descriptive_treatment.log"
    if os.path.exists(desc_path):
        try:
            desc_stats = parse_descriptive_log(desc_path)
            if desc_stats:
                df_desc = pd.DataFrame([desc_stats])
                df_desc.to_csv(f"{output_dir}/descriptive_treatment.csv", index=False)
                logger.info("   Exported %d statistics to descriptive_treatment.csv", len(desc_stats))
            else:
                logger.warning("   No descriptive statistics found")
        except (FileNotFoundError, OSError, ValueError):
            logger.warning("Skipping descriptive treatment: parse error", exc_info=True)
    else:
        logger.warning("   Skipping: %s not found", desc_path)

    # 15. Create a master CSV combining key results
    logger.info("15. Creating master results file...")
    try:
        master_rows = []

        for analysis_type, results in all_results.items():
            if analysis_type == 'interactions':
                # Handle interaction results separately
                for outcome, specs in results.items():
                    for spec_name, effects in specs.items():
                        for effect_type in ['base', 'interaction']:
                            for time_period, (coef, se) in effects.get(effect_type, {}).items():
                                master_rows.append({
                                    'analysis': analysis_type,
                                    'outcome': outcome,
                                    'specification': spec_name,
                                    'effect_type': effect_type,
                                    'time_period': time_period,
                                    'coefficient': coef,
                                    'std_error': se
                                })
            else:
                # Handle simple results
                for spec_name, time_data in results.items():
                    outcome = spec_name.split('_')[0] if '_' in spec_name else 'unknown'
                    for time_period, (coef, se) in time_data.items():
                        master_rows.append({
                            'analysis': analysis_type,
                            'outcome': outcome,
                            'specification': spec_name,
                            'effect_type': 'main',
                            'time_period': time_period,
                            'coefficient': coef,
                            'std_error': se
                        })

        if master_rows:
            df_master = pd.DataFrame(master_rows)
            df_master.to_csv(f"{output_dir}/all_results_master.csv", index=False, float_format='%.6f')
            logger.info("   Exported %d total coefficients to master file", len(master_rows))
    except (ValueError, KeyError):
        logger.exception("Error creating master file")

    logger.info("Extraction complete. Results saved to: %s", output_dir)


if __name__ == "__main__":
    configure_logging()
    main()
