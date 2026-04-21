"""Stata log parsers shared by the extraction and table-generation scripts.

Previously these lived in 3_generate_tables.py and were re-imported by
1_extract_results.py via importlib.util — a pipeline-order inversion
(script 1 depended on script 3). This module removes that coupling.
"""

from __future__ import annotations

import re

import pandas as pd


def assign_stars(t_stat: float) -> str:
    """Return significance stars for a t-statistic using 10/5/1% thresholds."""
    abs_t = abs(t_stat)
    if abs_t >= 2.576:
        return "***"
    if abs_t >= 1.96:
        return "**"
    if abs_t >= 1.645:
        return "*"
    return ""


def get_time_map(evt_min=-5, evt_ref=-1, evt_max=10):
    """Return mapping of Stata variable names to event-time periods.

    Stata create_event_dummies names dummies sequentially:
      pre_1 = evt_min, pre_2 = evt_min+1, ..., pre_N = evt_ref-1
      post_1 = evt_ref+1, post_2 = evt_ref+2, ..., post_M = evt_max
    """
    time_map = {}
    n_pre = evt_ref - evt_min
    for i in range(1, n_pre + 1):
        time_map[f'pre_{i}'] = evt_min + (i - 1)
    n_post = evt_max - evt_ref
    for i in range(1, n_post + 1):
        time_map[f'post_{i}'] = evt_ref + i
    return time_map


def parse_stata_log(filepath, use_nevertreated=True, evt_min=-5, evt_ref=-1, evt_max=10):
    """Parse Stata log file to extract event study coefficients and standard errors.

    Args:
        filepath: Path to the Stata log file
        use_nevertreated: If True, use results from the "never treated" section (default).
                          If False, use results from the "notyet treated" section.
        evt_min, evt_ref, evt_max: Event window parameters passed to get_time_map().
    """
    with open(filepath, 'r') as f:
        content = f.read()

    # If using nevertreated, find the section marker and only parse after it
    if use_nevertreated:
        marker = "Repeat and include never treated units"
        marker_pos = content.find(marker)
        if marker_pos != -1:
            content = content[marker_pos:]

    time_map = get_time_map(evt_min=evt_min, evt_ref=evt_ref, evt_max=evt_max)
    results = {}

    spec_pattern = r'Running specification (\d+) on (Any|Full) protection'
    blocks = re.split(r'Running specification \d+ on (?:Any|Full) protection', content)
    spec_matches = re.findall(spec_pattern, content)

    for i, (spec_num, outcome_type) in enumerate(spec_matches):
        if i + 1 >= len(blocks):
            continue

        block = blocks[i + 1]

        if outcome_type == 'Any':
            col_name = f'acce_{spec_num}'
        else:
            col_name = f'fluc_{spec_num}'

        if col_name in results:
            continue

        results[col_name] = {}

        for var_name, time_val in time_map.items():
            pattern = rf'^\s*{var_name}\s*\|\s+([-\d.]+)\s+([-\d.]+)\s+'
            match = re.search(pattern, block, re.MULTILINE)

            if match:
                coef = float(match.group(1))
                se = float(match.group(2))
                results[col_name][time_val] = (coef, se)

        results[col_name][-1] = (0.0, 0.0)

    return results


def parse_esttab_log(filepath, use_nevertreated=True, evt_min=-5, evt_ref=-1, evt_max=10, return_stars=True):
    """Parse Stata log file with esttab output format.

    Args:
        filepath: Path to the Stata log file
        return_stars: If True, return (coef, se, stars) tuples. If False, return (coef, se).
        use_nevertreated: If True and file has nevertreated section, use that section.
                          If False and file has marker, only use content BEFORE the marker.
        evt_min, evt_ref, evt_max: Event window parameters passed to get_time_map().
    """
    with open(filepath, 'r') as f:
        content = f.read()

    # Handle section selection based on marker
    marker = "Repeat and include never treated units"
    marker_pos = content.find(marker)
    if marker_pos != -1:
        if use_nevertreated:
            # Use content after the marker
            content = content[marker_pos:]
        else:
            # Use content before the marker (notyet treated)
            content = content[:marker_pos]

    lines = content.split('\n')

    time_map = get_time_map(evt_min=evt_min, evt_ref=evt_ref, evt_max=evt_max)
    results = {}
    col_names = []
    header_idx = -1

    # Find the esttab output header first, then look for column names after it
    esttab_start = -1
    for i, line in enumerate(lines):
        if 'Event Study Results' in line:
            esttab_start = i
            break

    for i, line in enumerate(lines):
        if i <= esttab_start:
            continue
        if re.search(r'\b(acce_|fluc_)[\w~]+', line) and not line.strip().startswith('esttab'):
            # Extract column names, including from continuation line
            header_text = line
            if i + 1 < len(lines) and lines[i + 1].strip().startswith('>'):
                header_text += ' ' + lines[i + 1]
            # Column names may have tilde notation for truncation (e.g., acce_regul~w)
            col_names = re.findall(r'(acce_[\w~]+|fluc_[\w~]+)', header_text)
            if col_names:
                for name in col_names:
                    results[name] = {}
                header_idx = i
                break

    if not col_names:
        return results

    for i, line in enumerate(lines):
        for var_name, time_val in time_map.items():
            if re.match(rf'^{var_name}\s+', line):
                # Combine coefficient line with continuation line (starts with >)
                coef_text = line
                if i + 1 < len(lines) and lines[i + 1].strip().startswith('>'):
                    coef_text += ' ' + lines[i + 1]
                coef_star_matches = re.findall(r'(-?\d+\.\d+)(\*{0,3})', coef_text)

                # Find SE line (skip continuation lines that start with >)
                se_offset = 1
                while i + se_offset < len(lines) and lines[i + se_offset].strip().startswith('>'):
                    se_offset += 1

                if i + se_offset < len(lines):
                    # Combine SE line with its continuation
                    se_text = lines[i + se_offset]
                    if i + se_offset + 1 < len(lines) and lines[i + se_offset + 1].strip().startswith('>'):
                        se_text += ' ' + lines[i + se_offset + 1]
                    ses = re.findall(r'\((\d+\.\d+)\)', se_text)

                    for j, col_name in enumerate(col_names):
                        if j < len(coef_star_matches) and j < len(ses):
                            try:
                                coef = float(coef_star_matches[j][0])
                                stars = coef_star_matches[j][1]
                                se = float(ses[j])
                                if return_stars:
                                    results[col_name][time_val] = (coef, se, stars)
                                else:
                                    results[col_name][time_val] = (coef, se)
                            except (ValueError, IndexError):
                                continue
                break

    for col_name in col_names:
        if return_stars:
            results[col_name][-1] = (0.0, 0.0, '')
        else:
            results[col_name][-1] = (0.0, 0.0)

    return results


def parse_esttab_with_interactions(filepath, evt_min=-5, evt_ref=-1, evt_max=10):
    """Parse esttab output with base and interaction effects."""
    with open(filepath, 'r') as f:
        content = f.read()

    # Split into acce and fluc sections by looking for esttab output headers
    sections = re.split(r'Event Study Results - All Specifications', content)

    results = {'acce': {}, 'fluc': {}}
    time_map = get_time_map(evt_min=evt_min, evt_ref=evt_ref, evt_max=evt_max)

    for section_idx, section in enumerate(sections[1:]):
        lines = section.split('\n')

        # Find column names line (contains acce_ or fluc_)
        col_names = []
        col_line_idx = -1
        for i, line in enumerate(lines):
            if re.search(r'\bacce_[\w~]+', line):
                # Column names may have tilde notation for truncation (e.g., acce_regul~w)
                col_names = re.findall(r'(acce_[\w~]+)', line)
                col_line_idx = i
                outcome = 'acce'
                break
            elif re.search(r'\bfluc_[\w~]+', line):
                # Column names may have tilde notation for truncation (e.g., fluc_regul~w)
                col_names = re.findall(r'(fluc_[\w~]+)', line)
                col_line_idx = i
                outcome = 'fluc'
                break

        if not col_names:
            continue

        # Initialize results for each column
        for col in col_names:
            spec_name = col.replace(f'{outcome}_', '')
            if spec_name not in results[outcome]:
                results[outcome][spec_name] = {'base': {}, 'interaction': {}}

        # Parse from after the header
        for i, line in enumerate(lines[col_line_idx:], start=col_line_idx):
            # Base effects (pre_X or post_X at start of line)
            for var_name, time_val in time_map.items():
                if re.match(rf'^{var_name}\s+', line):
                    coefs = re.findall(r'(-?\d+\.\d+)\*{0,3}', line)
                    if i + 1 < len(lines):
                        ses = re.findall(r'\((\d+\.\d+)\)', lines[i + 1])
                        for j, col in enumerate(col_names):
                            spec_name = col.replace(f'{outcome}_', '')
                            if j < len(coefs) and j < len(ses):
                                try:
                                    results[outcome][spec_name]['base'][time_val] = (
                                        float(coefs[j]), float(ses[j])
                                    )
                                except (ValueError, IndexError):
                                    pass
                    break

            # Interaction effects (c.pre_X#c.~r or c.post_X#~r)
            int_match = re.match(r'^c\.(pre_\d+|post_\d+)#[c~.]+r?\s+', line)
            if int_match:
                var_name = int_match.group(1)
                if var_name in time_map:
                    time_val = time_map[var_name]
                    coefs = re.findall(r'(-?\d+\.\d+)\*{0,3}', line)
                    if i + 1 < len(lines):
                        ses = re.findall(r'\((\d+\.\d+)\)', lines[i + 1])
                        for j, col in enumerate(col_names):
                            spec_name = col.replace(f'{outcome}_', '')
                            if j < len(coefs) and j < len(ses):
                                try:
                                    results[outcome][spec_name]['interaction'][time_val] = (
                                        float(coefs[j]), float(ses[j])
                                    )
                                except (ValueError, IndexError):
                                    pass

    return results


def parse_did_model_log(filepath):
    """Parse 13_did_model.log to extract DiD summary results from esttab blocks.

    Returns:
        {block_key: {col_name: {'yr_post': (coef, se), 'N': float,
         'mean_outcome': float, 'mean_approved': float, 'persons': float}}}
    """
    with open(filepath, 'r') as f:
        content = f.read()

    # Split on the actual esttab output header (not the command line)
    # Find all "Event Study Results - All Specifications" that are NOT preceded by title(
    blocks_raw = []
    lines_all = content.split('\n')
    block_starts = []
    for i, line in enumerate(lines_all):
        if line.strip() == 'Event Study Results - All Specifications':
            block_starts.append(i)

    for idx, start in enumerate(block_starts):
        end = block_starts[idx + 1] if idx + 1 < len(block_starts) else len(lines_all)
        # Find "Standard errors in parentheses" as block end
        for j in range(start, end):
            if 'Standard errors in parentheses' in lines_all[j]:
                end = j
                break
        blocks_raw.append(lines_all[start:end])

    SENTINEL = '99999.999'
    results = {}

    for block_idx, block_lines in enumerate(blocks_raw):
        block_key = f"block_{block_idx}"

        # Find column names: search for lines containing '_' that are NOT
        # the header line itself and not dash lines
        col_names = []
        col_line_text = ''
        for i, line in enumerate(block_lines):
            # Skip header, dash lines, and number-only lines
            if '---' in line or 'Event Study' in line:
                continue
            # Check if this is a column number line like (1) (2)
            if re.match(r'^[\s()\d>]+$', line.strip()):
                continue
            # Column name lines contain underscores and actual names
            if '_' in line and not line.strip().startswith('yr_post') and not line.strip().startswith('c.yr'):
                col_line_text += ' ' + line
                # Check for continuation
                if i + 1 < len(block_lines) and block_lines[i + 1].strip().startswith('>'):
                    col_line_text += ' ' + block_lines[i + 1]
                break

        if not col_line_text:
            continue

        # Filter out > tokens and (N) patterns, extract column names
        col_line_clean = re.sub(r'\(\d+\)', '', col_line_text)
        col_line_clean = col_line_clean.replace('>', ' ')
        col_names = re.findall(r'([\w~]+_[\w~]+)', col_line_clean)
        # Filter out things that look like stat labels
        col_names = [c for c in col_names if not c.startswith('Mean_') and not c.startswith('Treated_')]

        if not col_names:
            continue

        results[block_key] = {}

        for col_name in col_names:
            results[block_key][col_name] = {}

        # Parse yr_post coefficient line and stats
        for i, line in enumerate(block_lines):
            # Replace FDZ censored (*) with sentinel BEFORE parsing
            line_clean = re.sub(r'\(\*\)', f'({SENTINEL})', line)

            if line_clean.strip().startswith('yr_post'):
                # Extract coefficients (may span continuation line)
                coef_text = line_clean
                if i + 1 < len(block_lines) and block_lines[i + 1].strip().startswith('>'):
                    coef_text += ' ' + re.sub(r'\(\*\)', f'({SENTINEL})', block_lines[i + 1])

                # Capture coefficients WITH their significance stars
                coef_matches = re.findall(r'(-?\d+\.\d+)(\*{0,3})', coef_text)

                # Find SE line
                se_offset = 1
                while i + se_offset < len(block_lines) and block_lines[i + se_offset].strip().startswith('>') and not re.search(r'\(\d', block_lines[i + se_offset]):
                    se_offset += 1
                # The SE might be on the same continuation or next line
                if i + se_offset < len(block_lines):
                    se_text = re.sub(r'\(\*\)', f'({SENTINEL})', block_lines[i + se_offset])
                    if i + se_offset + 1 < len(block_lines) and block_lines[i + se_offset + 1].strip().startswith('>'):
                        se_text += ' ' + re.sub(r'\(\*\)', f'({SENTINEL})', block_lines[i + se_offset + 1])

                    # Handle (.) as 0.0
                    se_text = re.sub(r'\(\.\)', '(0.000)', se_text)
                    ses = re.findall(r'\((\d+\.\d+)\)', se_text)

                    for j, col_name in enumerate(col_names):
                        if j < len(coef_matches) and j < len(ses):
                            coef_val = float(coef_matches[j][0])
                            stars = coef_matches[j][1]
                            se_val = float(ses[j])
                            # Filter sentinels
                            if abs(se_val - float(SENTINEL)) < 0.01:
                                continue
                            if abs(coef_val - float(SENTINEL)) < 0.01:
                                continue
                            results[block_key][col_name]['yr_post'] = (coef_val, se_val)
                            results[block_key][col_name]['significance'] = stars

            # Parse scalar statistics
            for stat_name, stat_key in [('N ', 'N'), ('Mean Outcome', 'mean_outcome'),
                                         ('Mean Appro~d', 'mean_approved'),
                                         ('Persons', 'persons')]:
                if line_clean.strip().startswith(stat_name.strip()):
                    stat_text = line_clean
                    if i + 1 < len(block_lines) and block_lines[i + 1].strip().startswith('>'):
                        stat_text += ' ' + re.sub(r'\(\*\)', f'({SENTINEL})', block_lines[i + 1])
                    stat_text = re.sub(r'\(\*\)', SENTINEL, stat_text)

                    vals = re.findall(r'(\d+\.\d+|\d{2,})', stat_text)
                    # Remove the stat label match if it looks like a number
                    # Filter: take only numeric values after the label
                    label_end = stat_text.find(stat_name.strip()) + len(stat_name.strip())
                    numeric_part = stat_text[label_end:]
                    numeric_part = re.sub(r'\(\*\)', SENTINEL, numeric_part)
                    vals = re.findall(r'(\d+(?:\.\d+)?)', numeric_part)

                    for j, col_name in enumerate(col_names):
                        if j < len(vals):
                            val = float(vals[j])
                            if abs(val - float(SENTINEL)) < 0.01:
                                continue
                            results[block_key][col_name][stat_key] = val

        # Clean up empty columns
        for col_name in list(results[block_key].keys()):
            if not results[block_key][col_name]:
                del results[block_key][col_name]

    return results


def parse_balancing_log(filepath, evt_min=-9, evt_ref=-1, evt_max=12):
    """Parse 14_balancing.log to extract balance test results.

    Returns:
        {col_name: {time_period: (coef, se)}} for both applicant characteristics
        and predicted approval rate blocks combined.
    """
    with open(filepath, 'r') as f:
        content = f.read()

    time_map = get_time_map(evt_min=evt_min, evt_ref=evt_ref, evt_max=evt_max)
    results = {}

    # Find all esttab output blocks by searching for "Event Study Results" headers
    lines = content.split('\n')
    block_starts = []
    for i, line in enumerate(lines):
        if line.strip() == 'Event Study Results - All Specifications':
            block_starts.append(i)

    for block_start in block_starts:
        # Find block end
        block_end = block_start
        for j in range(block_start + 1, min(block_start + 200, len(lines))):
            if 'Standard errors in parentheses' in lines[j]:
                block_end = j
                break

        block_lines = lines[block_start:block_end]

        # Find column names (must start with c_)
        col_names = []
        for i, line in enumerate(block_lines):
            names_found = re.findall(r'(c_[\w~]+)', line)
            if names_found:
                # Check continuation
                if i + 1 < len(block_lines) and block_lines[i + 1].strip().startswith('>'):
                    names_found += re.findall(r'(c_[\w~]+)', block_lines[i + 1])
                col_names = names_found
                break

        if not col_names:
            continue

        # Initialize results for these columns
        for col in col_names:
            if col not in results:
                results[col] = {}

        # Parse coefficients
        for i, line in enumerate(block_lines):
            for var_name, time_val in time_map.items():
                if re.match(rf'^{var_name}\s+', line):
                    # Extract coefficients
                    coef_text = line
                    if i + 1 < len(block_lines) and block_lines[i + 1].strip().startswith('>'):
                        coef_text += ' ' + block_lines[i + 1]
                    coefs = re.findall(r'(-?\d+\.\d+)\*{0,3}', coef_text)

                    # Find SE line (skip continuation lines)
                    se_offset = 1
                    while i + se_offset < len(block_lines) and block_lines[i + se_offset].strip().startswith('>'):
                        se_offset += 1

                    if i + se_offset < len(block_lines):
                        se_text = block_lines[i + se_offset]
                        if i + se_offset + 1 < len(block_lines) and block_lines[i + se_offset + 1].strip().startswith('>'):
                            se_text += ' ' + block_lines[i + se_offset + 1]
                        # Handle (.) as 0.0
                        se_text = re.sub(r'\(\.\)', '(0.000)', se_text)
                        ses = re.findall(r'\((\d+\.\d+)\)', se_text)

                        for j, col_name in enumerate(col_names):
                            if j < len(coefs) and j < len(ses):
                                try:
                                    coef = float(coefs[j])
                                    se = float(ses[j])
                                    results[col_name][time_val] = (coef, se)
                                except (ValueError, IndexError):
                                    continue
                    break

    return results
