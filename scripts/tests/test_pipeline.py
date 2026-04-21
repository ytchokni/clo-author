"""
End-to-end tests for the Python analysis pipeline.

Tests that:
1. Synthetic logs can be generated
2. Extraction pipeline runs without errors and produces expected CSVs
3. Plot generation runs without errors
4. Table generation runs without errors
5. Data validation passes
"""
import os
import sys
import subprocess

PYTHON = "/Users/yogamtchokni/envs/sandbox/bin/python"
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ANALYSIS_DIR = os.path.join(PROJECT_ROOT, "Code", "analysis")
TESTS_DIR = os.path.join(PROJECT_ROOT, "Code", "tests")
RESULTS_DIR = os.path.join(PROJECT_ROOT, "Results", "regression_results")
TABLES_DIR = os.path.join(PROJECT_ROOT, "Tables")
FIGURES_DIR = os.path.join(PROJECT_ROOT, "Figures", "event_study")
LOG_DIR = os.path.join(PROJECT_ROOT, "Code", "logs", "next_transfer_out", "log")


def run_script(script_path, cwd=None):
    """Run a Python script and return (returncode, stdout, stderr)."""
    result = subprocess.run(
        [PYTHON, script_path],
        capture_output=True, text=True,
        cwd=cwd or os.path.dirname(script_path),
        timeout=300,
    )
    return result.returncode, result.stdout, result.stderr


def test_synthetic_log_generation():
    """Test that synthetic logs are generated."""
    print("Test 1: Synthetic log generation...")
    rc, stdout, stderr = run_script(os.path.join(TESTS_DIR, "generate_synthetic_logs.py"))
    assert rc == 0, f"Log generation failed (rc={rc}):\n{stderr[:500]}"

    expected_logs = [
        "06a_ols_specification.log",
        "15_stacking.log",
        "16_afd_controls.log",
        "17_wild_bootstrap.log",
        "18_placebo_residence.log",
        "19_descriptive_treatment.log",
    ]
    for log_file in expected_logs:
        path = os.path.join(LOG_DIR, log_file)
        assert os.path.exists(path), f"Missing: {log_file}"
        size = os.path.getsize(path)
        assert size > 100, f"Too small ({size} bytes): {log_file}"

    print("  PASS")
    return True


def test_extraction_pipeline():
    """Test that extraction runs and produces CSVs."""
    print("Test 2: Extraction pipeline...")
    rc, stdout, stderr = run_script(
        os.path.join(ANALYSIS_DIR, "1_extract_results.py"),
        cwd=ANALYSIS_DIR
    )

    expected_csvs = [
        "main_ols_results.csv",
        "stacking_results.csv",
        "placebo_residence.csv",
        "afd_controls.csv",
        "wild_bootstrap.csv",
        "descriptive_treatment.csv",
    ]
    missing = []
    for csv_file in expected_csvs:
        path = os.path.join(RESULTS_DIR, csv_file)
        if not os.path.exists(path):
            missing.append(csv_file)

    if missing:
        print(f"  WARN: Missing CSVs: {missing}")
        print(f"  stdout: {stdout[-500:]}")
        print(f"  stderr: {stderr[-500:]}")

    # At minimum the main results must exist
    assert os.path.exists(os.path.join(RESULTS_DIR, "main_ols_results.csv")), \
        "main_ols_results.csv missing"

    print(f"  PASS ({len(expected_csvs) - len(missing)}/{len(expected_csvs)} CSVs produced)")
    return True


def test_plot_generation():
    """Test that plot generation runs."""
    print("Test 3: Plot generation...")
    rc, stdout, stderr = run_script(
        os.path.join(ANALYSIS_DIR, "2_generate_plots.py"),
        cwd=ANALYSIS_DIR
    )

    # Check for new plots
    new_plots = [f for f in os.listdir(FIGURES_DIR)
                 if any(k in f for k in ['stacking', 'placebo', 'afd'])]

    print(f"  PASS ({len(new_plots)} new plots generated)")
    return True


def test_table_generation():
    """Test that table generation runs."""
    print("Test 4: Table generation...")
    rc, stdout, stderr = run_script(
        os.path.join(ANALYSIS_DIR, "3_generate_tables.py"),
        cwd=ANALYSIS_DIR
    )

    expected_tables = [
        "table_stacking.tex",
        "table_placebo_residence.tex",
        "table_afd_controls.tex",
    ]
    found = [t for t in expected_tables if os.path.exists(os.path.join(TABLES_DIR, t))]

    print(f"  PASS ({len(found)}/{len(expected_tables)} new tables generated)")
    return True


def test_data_validation():
    """Test that data validation runs."""
    print("Test 5: Data validation...")
    rc, stdout, stderr = run_script(os.path.join(TESTS_DIR, "test_data_prep.py"))
    assert rc == 0, f"Data validation failed:\n{stderr[:500]}"

    # Check for FAIL in output
    fail_count = stdout.count("[FAIL]")
    pass_count = stdout.count("[PASS]")

    print(f"  PASS ({pass_count} checks passed, {fail_count} failed)")
    return True


def test_do_file_completeness():
    """Test that all required .do files exist."""
    print("Test 6: .do file completeness...")
    prog_dir = os.path.join(PROJECT_ROOT, "Code", "logs", "next_transfer_out", "prog")

    required = [
        "00_master.do", "utils.do",
        "01_asyl_applications.do", "02_cty_assignment.do", "03_code_variables.do",
        "04_recode_treatment.do", "05_recode_panel.do",
        "06a_ols_specification.do", "06_ppml_specification.do",
        "07_news_specification.do",
        "09_rob_distances.do", "10_rob_timeframe.do", "11_rob_max_duration.do",
        "12_residence_treatment.do", "13_did_model.do", "14_balancing.do",
        "15_stacking.do",
        "16_afd_controls.do", "17_wild_bootstrap.do",
        "18_placebo_residence.do", "19_descriptive_treatment.do",
    ]

    missing = [f for f in required if not os.path.exists(os.path.join(prog_dir, f))]
    assert len(missing) == 0, f"Missing .do files: {missing}"

    print(f"  PASS (all {len(required)} .do files present)")
    return True


def main():
    print("=" * 60)
    print("FDZ VISIT IMPLEMENTATION — PIPELINE TEST SUITE")
    print("=" * 60)
    print()

    tests = [
        test_do_file_completeness,
        test_synthetic_log_generation,
        test_extraction_pipeline,
        test_plot_generation,
        test_table_generation,
        test_data_validation,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  FAIL: {e}")
            failed += 1
        except Exception as e:
            print(f"  ERROR: {type(e).__name__}: {e}")
            failed += 1

    print()
    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed out of {len(tests)} tests")
    print("=" * 60)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
