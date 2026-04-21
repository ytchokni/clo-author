"""Project-root-anchored paths for the analysis pipeline.

All I/O locations are computed from the file location of this module,
so scripts remain CWD-independent (INV-16). Output destinations match
the layout documented in CLAUDE.md (INV-18).
"""

from __future__ import annotations

import pathlib

PROJECT_ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parents[2]

# Intermediate CSV checkpoints (handoff between scripts 1 -> 2, 1 -> 3)
RESULTS_DIR: pathlib.Path = PROJECT_ROOT / "data" / "results" / "regression_results"

# Stata log inputs
LOGS_DIR: pathlib.Path = PROJECT_ROOT / "scripts" / "logs"

# Final paper artefacts
FIGURES_DIR: pathlib.Path = PROJECT_ROOT / "paper" / "figures" / "event_study"
TABLES_DIR: pathlib.Path = PROJECT_ROOT / "paper" / "tables"


def ensure_dirs() -> None:
    """Create all output directories if they do not already exist."""
    for d in (RESULTS_DIR, FIGURES_DIR, TABLES_DIR):
        d.mkdir(parents=True, exist_ok=True)


def configure_logging(verbose: bool = False) -> None:
    """Stderr-based logging with a compact format. Called by each script's main."""
    import logging
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )
