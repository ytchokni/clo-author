"""Data validation script for jmp-asylum project.

Checks:
1. Variable names from key .dta test files
2. Expected columns in transfer_in CSV files
3. Common Stata syntax issues in .do files

Usage:
    /Users/yogamtchokni/envs/sandbox/bin/python Code/tests/test_data_prep.py
"""

import os
import re
import sys

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DTA_DIR_PRIMARY   = os.path.join(PROJECT_ROOT, "Code", "azr-testdaten-2023", "data")
DTA_DIR_FALLBACK  = os.path.join(PROJECT_ROOT, "Code", "azr-testdaten-2023")
TRANSFER_IN_DIR   = os.path.join(PROJECT_ROOT, "Code", "transfer_in", "transfer_in_20260113")
DO_DIR            = os.path.join(PROJECT_ROOT, "Code", "logs", "next_transfer_out", "prog")

# ---------------------------------------------------------------------------
# Expected schemas
# ---------------------------------------------------------------------------

EXPECTED_DTA_VARS = {
    "19_AS_Asyl.dta": [
        "id", "as_stat", "as_er", "as_dub", "as_ed",
        "as_mb_bl", "zas_mb_kr", "zas_mb",
    ],
    "1_P_Personendaten.dta": [
        "id", "p_staat1", "p_geschl", "p_famst", "p_hkl", "p_gbl",
    ],
    "3_M_Meldestatus.dta": [
        "id", "m_stat", "m_ed", "m_mb_bl", "zm_mb_kr", "zm_mb",
    ],
}

EXPECTED_CSV_COLS = {
    "ags_treatment.csv": [
        "ags", "date", "arson_5km", "arson_10km", "arson_25km",
        "arson_50km", "arson_cty",
    ],
    "bkz_treatment.csv": [
        "date", "bkz", "arson_5km", "arson_10km", "arson_25km",
        "arson_50km", "arson_cty",
    ],
    "bkz_info.csv": [
        "bkz", "beh_desc", "beh_type", "ags", "bez", "gen", "lat", "lon",
    ],
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

PASS = "PASS"
FAIL = "FAIL"
WARN = "WARN"
SKIP = "SKIP"

_results = []  # list of (status, section, message)


def record(status, section, message):
    _results.append((status, section, message))
    marker = {"PASS": "[PASS]", "FAIL": "[FAIL]", "WARN": "[WARN]", "SKIP": "[SKIP]"}[status]
    print(f"  {marker} [{section}] {message}")


# ---------------------------------------------------------------------------
# Check 1: .dta variable names
# ---------------------------------------------------------------------------

def check_dta_variables():
    print("\n=== Check 1: .dta variable names ===")

    # Resolve data directory
    if os.path.isdir(DTA_DIR_PRIMARY):
        dta_dir = DTA_DIR_PRIMARY
    elif os.path.isdir(DTA_DIR_FALLBACK):
        dta_dir = DTA_DIR_FALLBACK
    else:
        record(SKIP, "dta", f"Data directory not found: {DTA_DIR_PRIMARY}")
        return

    print(f"  Data directory: {dta_dir}")

    # Try to import pyreadstat
    try:
        import pyreadstat
    except ImportError:
        record(SKIP, "dta", "pyreadstat not installed — skipping .dta checks")
        return

    for fname, expected_vars in EXPECTED_DTA_VARS.items():
        fpath = os.path.join(dta_dir, fname)
        if not os.path.exists(fpath):
            record(SKIP, "dta", f"{fname}: file not found at {fpath}")
            continue

        try:
            df, meta = pyreadstat.read_dta(fpath)
        except Exception as e:
            record(FAIL, "dta", f"{fname}: failed to read — {e}")
            continue

        actual_vars = list(df.columns)
        missing = [v for v in expected_vars if v not in actual_vars]
        extra   = [v for v in actual_vars if v not in expected_vars]

        if not missing:
            record(PASS, "dta",
                   f"{fname}: all {len(expected_vars)} expected variables present "
                   f"({len(actual_vars)} total vars, {len(df):,} rows)")
        else:
            record(FAIL, "dta",
                   f"{fname}: missing expected variables: {missing}")

        if extra:
            print(f"         Additional vars in file: {extra}")


# ---------------------------------------------------------------------------
# Check 2: transfer_in CSV columns
# ---------------------------------------------------------------------------

def check_transfer_in_csvs():
    print("\n=== Check 2: transfer_in CSV column headers ===")

    if not os.path.isdir(TRANSFER_IN_DIR):
        record(SKIP, "csv", f"Transfer-in directory not found: {TRANSFER_IN_DIR}")
        return

    print(f"  Directory: {TRANSFER_IN_DIR}")

    # Try pandas first, fall back to plain CSV parsing
    try:
        import pandas as pd
        def read_header(path):
            return list(pd.read_csv(path, nrows=0).columns)
    except ImportError:
        def read_header(path):
            with open(path, encoding="utf-8") as f:
                header_line = f.readline().rstrip("\n")
            return [c.strip() for c in header_line.split(",")]

    for fname, expected_cols in EXPECTED_CSV_COLS.items():
        fpath = os.path.join(TRANSFER_IN_DIR, fname)
        if not os.path.exists(fpath):
            record(SKIP, "csv", f"{fname}: file not found")
            continue

        try:
            actual_cols = read_header(fpath)
        except Exception as e:
            record(FAIL, "csv", f"{fname}: failed to read — {e}")
            continue

        missing = [c for c in expected_cols if c not in actual_cols]

        if not missing:
            record(PASS, "csv",
                   f"{fname}: all {len(expected_cols)} expected columns present "
                   f"({len(actual_cols)} total columns)")
        else:
            record(FAIL, "csv",
                   f"{fname}: missing expected columns: {missing}")


# ---------------------------------------------------------------------------
# Check 3: Stata .do file syntax issues
# ---------------------------------------------------------------------------

def check_do_files():
    print("\n=== Check 3: Stata .do file syntax checks ===")

    if not os.path.isdir(DO_DIR):
        record(SKIP, "do", f"Do-file directory not found: {DO_DIR}")
        return

    do_files = sorted(
        f for f in os.listdir(DO_DIR) if f.endswith(".do")
    )

    if not do_files:
        record(SKIP, "do", f"No .do files found in {DO_DIR}")
        return

    print(f"  Directory: {DO_DIR}")
    print(f"  Files to scan: {len(do_files)}")

    issues_found = False

    for fname in do_files:
        fpath = os.path.join(DO_DIR, fname)
        try:
            with open(fpath, encoding="utf-8", errors="replace") as f:
                content = f.read()
                lines = content.splitlines()
        except Exception as e:
            record(FAIL, "do", f"{fname}: cannot read — {e}")
            continue

        file_issues = []

        # --- Issue 1: log using without log close ---
        n_log_open  = len(re.findall(r'^\s*(?:cap(?:ture)?\s+)?log\s+using\b', content, re.MULTILINE))
        n_log_close = len(re.findall(r'^\s*log\s+close\b', content, re.MULTILINE))
        if n_log_open > 0 and n_log_close == 0:
            file_issues.append(
                f"log using without log close ({n_log_open} open, {n_log_close} close)"
            )
        elif n_log_open > n_log_close:
            file_issues.append(
                f"more log opens than closes ({n_log_open} open, {n_log_close} close)"
            )

        # --- Issue 2: areg with multiple absorb variables (the known bug) ---
        # Pattern: areg ... absorb(var1 var2 ...) — more than one token in absorb()
        for lineno, line in enumerate(lines, start=1):
            # Strip comments (naive: skip lines starting with *)
            stripped = line.strip()
            if stripped.startswith("*"):
                continue
            areg_match = re.search(r'\bareg\b', stripped)
            if areg_match:
                absorb_match = re.search(r'\babsorb\(\s*(.+?)\s*\)', stripped)
                if absorb_match:
                    absorb_vars = absorb_match.group(1).split()
                    if len(absorb_vars) > 1:
                        file_issues.append(
                            f"line {lineno}: areg with multiple absorb variables: "
                            f"absorb({absorb_match.group(1)}) — "
                            f"use reghdfe absorb() instead"
                        )

        if file_issues:
            issues_found = True
            for issue in file_issues:
                record(WARN, "do", f"{fname}: {issue}")
        else:
            record(PASS, "do", f"{fname}: no syntax issues detected")

    if not issues_found:
        print("  No syntax issues found across all .do files.")


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

def print_summary():
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)

    counts = {PASS: 0, FAIL: 0, WARN: 0, SKIP: 0}
    for status, section, msg in _results:
        counts[status] += 1

    for status in [PASS, FAIL, WARN, SKIP]:
        print(f"  {status}: {counts[status]}")

    if counts[FAIL] > 0:
        print("\nFailed checks:")
        for status, section, msg in _results:
            if status == FAIL:
                print(f"  [{section}] {msg}")

    print()
    return counts[FAIL]


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Data validation script — jmp-asylum")
    print(f"Project root: {PROJECT_ROOT}")

    check_dta_variables()
    check_transfer_in_csvs()
    check_do_files()

    n_fail = print_summary()
    sys.exit(0 if n_fail == 0 else 1)


if __name__ == "__main__":
    main()
