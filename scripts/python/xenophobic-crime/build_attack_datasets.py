"""
Build attack datasets from OpenAI batch classification cache.

Reads classify_cache.json, filters to xenophobic/both incidents, geocodes
locations, and produces:
  - incidents_classified_xen.csv  (one row per xenophobic/both incident)
  - panel_muni_annual.csv         (municipality × year aggregation)
  - panel_cty_annual.csv          (county × year aggregation)

Usage:
    poetry run python "Literature/papers/Xenophobic crime/build_attack_datasets.py"
"""

import json
import sys
from pathlib import Path

import pandas as pd

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[2]

CLASSIFY_CACHE = SCRIPT_DIR / "classify_cache.json"
INCIDENTS_CSV = SCRIPT_DIR / "incidents.csv"
INCIDENTS_XEN_CSV = SCRIPT_DIR / "incidents_classified_xen.csv"

OUTPUT_DIR = PROJECT_ROOT / "Data_and_Code/01_dta/output/xen_crime"
PANEL_MUNI = OUTPUT_DIR / "panel_muni_annual.csv"
PANEL_CTY = OUTPUT_DIR / "panel_cty_annual.csv"

# Import geocoding pipeline from extract_attacks.py (same directory)
sys.path.insert(0, str(SCRIPT_DIR))
from extract_attacks import (  # noqa: E402
    assign_coordinates,
    geocode_locations,
    spatial_join_municipalities,
)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
TOP_N_NATIO = 5
EXCLUDE_NATIO = {"foreigner", "unknown"}
VALID_BIAS = {"xenophobic", "antisemitic", "both", "neither"}


# ---------------------------------------------------------------------------
# Step 1: Parse cache → flat incident rows
# ---------------------------------------------------------------------------

def parse_cache(cache: dict, incidents: pd.DataFrame) -> pd.DataFrame:
    """Explode classify_cache.json into one row per classified incident."""
    # Cache keys are strings; incidents["id"] is int64
    id_to_date = dict(zip(incidents["id"].astype(str), incidents["date"]))

    rows = []
    for custom_id, events in cache.items():
        date = id_to_date.get(custom_id)
        for event in events:
            if not isinstance(event, dict):
                continue
            if event.get("entry_type") != "incident":
                continue
            row = {"id": custom_id, "date": date}
            row.update(event)
            rows.append(row)

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"])
    df["year"] = df["date"].dt.year
    df["victim_nationalities"] = df["victim_nationalities"].apply(
        lambda v: ";".join(v) if isinstance(v, list) else (v or "")
    )
    print(f"  Parsed {len(df)} incident events from {len(cache)} cached source rows")
    return df


# ---------------------------------------------------------------------------
# Step 1b: Impute n_attacked
# ---------------------------------------------------------------------------

CASUALTY_COLS = ["n_killed", "n_life_threatening", "n_severe_injury", "n_wounded"]


def impute_n_attacked(df: pd.DataFrame) -> pd.DataFrame:
    """
    For rows where n_attacked == -1, replace with max(2, sum of casualty counts).
    Casualty columns use 2 for their own -1 values (minimum plural) when summing.
    """
    df = df.copy()
    casualties = df[CASUALTY_COLS].apply(
        lambda col: pd.to_numeric(col, errors="coerce").replace(-1, 2).clip(lower=0)
    )
    casualty_sum = casualties.sum(axis=1).clip(lower=2)
    n_att = pd.to_numeric(df["n_attacked"], errors="coerce")
    df["n_attacked"] = n_att.where(n_att >= 0, casualty_sum)
    return df


# ---------------------------------------------------------------------------
# Step 2: Geocode → lat/lon → AGS codes
# ---------------------------------------------------------------------------

def geocode(df: pd.DataFrame) -> pd.DataFrame:
    """Add lat/lon and AGS codes via Nominatim cache + spatial join."""
    df = df.copy()
    df["location"] = df["location"].fillna("")
    print("\nStep 2a: Geocoding locations...")
    geocode_cache = geocode_locations(df)

    print("Step 2b: Assigning coordinates...")
    df = assign_coordinates(df, geocode_cache)

    print("Step 2c: Spatial join to municipalities...")
    df = spatial_join_municipalities(df)

    n_geo = df["lat"].notna().sum()
    n_ags = df["ags_8"].notna().sum()
    print(f"  Coordinates: {n_geo}/{len(df)}  |  AGS match: {n_ags}/{len(df)} ({n_ags/len(df)*100:.1f}%)")
    return df


# ---------------------------------------------------------------------------
# Step 3: Nationality shares
# ---------------------------------------------------------------------------

def get_top_nationalities(df: pd.DataFrame) -> list[str]:
    """Return the top-N actual ISO nationality codes (excluding placeholder values)."""
    exploded = (
        df["victim_nationalities"]
        .str.split(";")
        .explode()
        .str.strip()
    )
    exploded = exploded[
        exploded.notna()
        & (exploded != "")
        & ~exploded.isin(EXCLUDE_NATIO)
    ]
    return exploded.value_counts().head(TOP_N_NATIO).index.tolist()


def add_nationality_shares(
    panel: pd.DataFrame,
    df: pd.DataFrame,
    group_keys: list[str],
    top_natio: list[str],
) -> pd.DataFrame:
    """Add share_<natio> columns: fraction of incidents in each group with that nationality."""
    for natio in top_natio:
        has_natio = df["victim_nationalities"].str.split(";").apply(
            lambda lst: natio in [x.strip() for x in (lst or [])]
        )
        share = (
            df.assign(_has=has_natio)
            .groupby(group_keys)["_has"]
            .mean()
            .rename(f"share_{natio}")
            .reset_index()
        )
        panel = panel.merge(share, on=group_keys, how="left")
    return panel


# ---------------------------------------------------------------------------
# Step 4-5: Build panels
# ---------------------------------------------------------------------------

def build_panel(
    df: pd.DataFrame,
    group_keys: list[str],
    top_natio: list[str],
) -> pd.DataFrame:
    geo_col = group_keys[0]  # ags_8 or ags_5
    valid = df[df[geo_col].notna()].copy()

    def safe_sum(col):
        # -1 means "implied but count unknown" → treat as 2 (minimum plural)
        s = pd.to_numeric(col, errors="coerce").replace(-1, 2)
        return s.clip(lower=0).sum()

    def at_least_one(col):
        """True if value > 0 or == -1 (implied but unknown count ≥ 1)."""
        s = pd.to_numeric(col, errors="coerce")
        return (s > 0) | (s == -1)

    # Severity-threshold flags per incident (cumulative upward)
    kill        = at_least_one(valid["n_killed"])
    lt_plus     = kill | at_least_one(valid["n_life_threatening"])
    severe_plus = lt_plus | at_least_one(valid["n_severe_injury"])
    wd_plus     = severe_plus | at_least_one(valid["n_wounded"])

    valid = valid.copy()
    valid["_kill"]        = kill
    valid["_lt_plus"]     = lt_plus
    valid["_severe_plus"] = severe_plus
    valid["_wd_plus"]     = wd_plus

    panel = (
        valid.groupby(group_keys)
        .agg(
            # Incident counts
            n_inc_any=("id", "count"),
            n_inc_violent=("is_violent", lambda s: s.eq(True).sum()),
            n_inc_success=("success", lambda s: s.eq(True).sum()),
            n_inc_fail=("success", lambda s: s.eq(False).sum()),
            n_inc_kill=("_kill", "sum"),
            n_inc_lt_plus=("_lt_plus", "sum"),
            n_inc_severe_plus=("_severe_plus", "sum"),
            n_inc_wd_plus=("_wd_plus", "sum"),
            # Casualty totals
            n_killed=("n_killed", safe_sum),
            n_life_threatening=("n_life_threatening", safe_sum),
            n_severe_injury=("n_severe_injury", safe_sum),
            n_wounded=("n_wounded", safe_sum),
            n_attacked=("n_attacked", safe_sum),
        )
        .reset_index()
    )

    # Nationality shares computed from xenophobic/both incidents only
    panel = add_nationality_shares(panel, valid, group_keys, top_natio)
    return panel


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 60)
    print("Build Attack Datasets")
    print("=" * 60)

    incidents = pd.read_csv(INCIDENTS_CSV, encoding="utf-8")
    cache = json.loads(CLASSIFY_CACHE.read_text(encoding="utf-8"))

    n_source = len(incidents)
    n_cached = len(cache)
    n_missing = n_source - n_cached
    print(f"\nSource rows:  {n_source}")
    print(f"Cached rows:  {n_cached}  ({n_missing} missing — token-limit failures)")
    if n_missing:
        missing_ids = set(incidents["id"].astype(str)) - set(cache.keys())
        print(f"  Missing IDs: {sorted(missing_ids, key=int)}")

    print("\nStep 1: Parsing cache...")
    df = parse_cache(cache, incidents)
    df = impute_n_attacked(df)

    # Warn on unexpected bias_type values
    unexpected = df[~df["bias_type"].isin(VALID_BIAS) & df["bias_type"].notna()]
    if len(unexpected):
        print(f"  WARNING: {len(unexpected)} incidents have unexpected bias_type: {unexpected['bias_type'].unique()}")

    # Filter to xenophobic/both for regional analysis
    df_xen = df[df["bias_type"].isin({"xenophobic", "both"})].copy()
    print(f"  Xenophobic/both: {len(df_xen)} / {len(df)} total incidents")

    df_xen = geocode(df_xen)

    col_order = [
        "id", "date", "year", "bias_type", "source_text",
        "location", "state", "ags_8", "ags_5", "gem_name", "lat", "lon",
        "is_violent", "incident_type", "target", "victim_nationalities",
        "n_attacked", "n_killed", "n_life_threatening", "n_severe_injury",
        "n_wounded", "success",
    ]
    df_xen = df_xen[[c for c in col_order if c in df_xen.columns]]
    df_xen.to_csv(INCIDENTS_XEN_CSV, index=False, encoding="utf-8")
    print(f"\nSaved {len(df_xen)} incidents → {INCIDENTS_XEN_CSV.name}")

    print("\nComputing top nationalities...")
    top_natio = get_top_nationalities(df_xen)
    print(f"  Top {TOP_N_NATIO}: {top_natio}")

    print("\nBuilding municipality panel (ags_8 × year)...")
    panel_muni = build_panel(df_xen, ["ags_8", "year"], top_natio)
    panel_muni.to_csv(PANEL_MUNI, index=False, encoding="utf-8")
    print(f"  Saved {len(panel_muni)} rows → {PANEL_MUNI.name}")

    print("\nBuilding county panel (ags_5 × year)...")
    panel_cty = build_panel(df_xen, ["ags_5", "year"], top_natio)
    panel_cty.to_csv(PANEL_CTY, index=False, encoding="utf-8")
    print(f"  Saved {len(panel_cty)} rows → {PANEL_CTY.name}")

    print("\n" + "=" * 60)
    print("DONE")
    print("=" * 60)
    print(f"Source rows:          {n_source}")
    print(f"Cached rows:          {n_cached}")
    print(f"All incidents:        {len(df)}")
    print(f"Xenophobic/both:      {len(df_xen)}")
    print(f"  with ags_8:         {df_xen['ags_8'].notna().sum()}")
    print(f"  years covered:      {sorted(df_xen['year'].dropna().astype(int).unique().tolist())}")
    print(f"Municipality panel:   {len(panel_muni)} rows")
    print(f"County panel:         {len(panel_cty)} rows")

    print("\nBias type breakdown (all incidents):")
    for label, n in df["bias_type"].value_counts(dropna=False).items():
        print(f"  {str(label):<15} {n:>6}")


if __name__ == "__main__":
    main()
