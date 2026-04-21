"""
Batch-classify parsed incident descriptions using the OpenAI Batch API.

Reads incidents_1991_1993.csv (id, date, description), sends each row to
OpenAI's gpt-4.1-mini via the Batch API, and writes incidents_classified.csv
(one row per classified event, exploded from the JSON arrays returned).

Results are cached in classify_cache.json keyed by row id, so re-runs only
process uncached rows.

Usage:
    poetry run python "Literature/papers/Xenophobic crime/classify_incidents.py"

Environment:
    OPENAI_API_KEY must be set (in .env at project root or in environment).
"""

import json
import os
import re
import time
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[3] / ".env")

import pandas as pd
from openai import OpenAI

# ---------------------------------------------------------------------------
# Paths & constants
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[2]

INCIDENTS_CSV = SCRIPT_DIR / "incidents.csv"
CLASSIFIED_CSV = SCRIPT_DIR / "incidents_classified.csv"
BATCH_CACHE = SCRIPT_DIR / "classify_cache.json"
BATCH_INPUT_JSONL = SCRIPT_DIR / "classify_batch_input.jsonl"
BATCH_ID_FILE = SCRIPT_DIR / "classify_batch_id.txt"
PROMPT_FILE = PROJECT_ROOT / ".claude/commands/references/classification-prompt.md"

MODEL = "gpt-4.1-mini"
MAX_TOKENS = 8192
POLL_INTERVAL = 30  # seconds between status checks


# ---------------------------------------------------------------------------
# Prompt construction
# ---------------------------------------------------------------------------

def build_system_prompt() -> str:
    """
    Load the classification prompt, strip the <incident_text> placeholder block
    and the 'Here is the text...' line, and adapt Claude-specific thinking-block
    instructions for OpenAI (just output JSON).
    """
    raw = PROMPT_FILE.read_text(encoding="utf-8")
    lines = raw.splitlines()
    out = []
    in_skip = False

    for line in lines:
        # Drop the "Here is the text..." intro line and everything until
        # the closing </incident_text> tag (the user message provides the text)
        if line.strip() == "Here is the text you need to classify:":
            in_skip = True
            continue
        if in_skip and "</incident_text>" in line:
            in_skip = False
            continue
        if in_skip:
            continue

        # Replace Claude's thinking-block instruction with a plain chain-of-thought ask
        if "inside <analysis> tags within your thinking block" in line:
            out.append(
                "Work through the steps below carefully inside <analysis> tags, "
                "then output ONLY the final JSON array — no text before or after it."
            )
            continue

        # Replace the final Claude-specific output instruction
        if "After your analysis in the thinking block" in line:
            out.append(
                "After your analysis, output ONLY the JSON array. "
                "It must be valid JSON with all required fields for each object."
            )
            continue

        out.append(line)

    return "\n".join(out)


# ---------------------------------------------------------------------------
# Batch request construction
# ---------------------------------------------------------------------------

def build_batch_requests(incidents: pd.DataFrame, system_prompt: str) -> list[dict]:
    """Return a list of OpenAI batch request dicts, one per incident row."""
    requests = []
    for _, row in incidents.iterrows():
        requests.append({
            "custom_id": str(row["id"]),
            "method": "POST",
            "url": "/v1/chat/completions",
            "body": {
                "model": MODEL,
                "max_completion_tokens": MAX_TOKENS,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": row["description"]},
                ],
            },
        })
    return requests


# ---------------------------------------------------------------------------
# Batch API: upload → create → poll → download
# ---------------------------------------------------------------------------

def upload_batch_file(client: OpenAI, requests: list[dict]) -> str:
    """Write requests to JSONL, upload to OpenAI Files API, return file_id."""
    with open(BATCH_INPUT_JSONL, "w", encoding="utf-8") as f:
        for req in requests:
            f.write(json.dumps(req, ensure_ascii=False) + "\n")

    with open(BATCH_INPUT_JSONL, "rb") as f:
        response = client.files.create(file=f, purpose="batch")

    print(f"  Uploaded batch file: {response.id} ({len(requests)} requests)")
    return response.id


def create_batch(client: OpenAI, file_id: str) -> str:
    """Create a batch job for chat completions, return batch_id."""
    batch = client.batches.create(
        input_file_id=file_id,
        endpoint="/v1/chat/completions",
        completion_window="24h",
    )
    print(f"  Batch created: {batch.id} (status: {batch.status})")
    return batch.id


def poll_batch(client: OpenAI, batch_id: str) -> str:
    """Poll until batch completes. Returns output_file_id."""
    while True:
        batch = client.batches.retrieve(batch_id)
        counts = batch.request_counts
        print(
            f"  [{batch.status}] "
            f"completed={counts.completed}/{counts.total}  "
            f"failed={counts.failed}"
        )
        if batch.status == "completed":
            return batch.output_file_id
        if batch.status in ("failed", "expired", "cancelled"):
            raise RuntimeError(f"Batch ended with status: {batch.status}")
        time.sleep(POLL_INTERVAL)


def download_results(client: OpenAI, output_file_id: str) -> dict[str, list[dict]]:
    """
    Download batch output JSONL. Returns mapping custom_id -> list of event dicts
    (the JSON array the model returned for that row).
    """
    content = client.files.content(output_file_id).text
    results: dict[str, list[dict]] = {}

    for line in content.splitlines():
        if not line.strip():
            continue
        entry = json.loads(line)
        custom_id = entry["custom_id"]
        text = entry["response"]["body"]["choices"][0]["message"]["content"].strip()

        # Strip markdown code fences if the model wrapped the JSON
        if text.startswith("```"):
            text = re.sub(r"^```(?:json)?\n?", "", text)
            text = re.sub(r"\n?```\s*$", "", text.strip())
            text = text.strip()

        # Strip any <analysis>...</analysis> preamble before the JSON array
        text = re.sub(r"<analysis>.*?</analysis>\s*", "", text, flags=re.DOTALL)
        text = text.strip()

        if not text:
            print(f"  WARNING: empty response for custom_id={custom_id}, skipping")
            continue
        try:
            results[custom_id] = json.loads(text)
        except json.JSONDecodeError as e:
            print(f"  WARNING: JSON parse error for custom_id={custom_id}: {e}")
            print(f"    raw text: {text[:200]!r}")

    return results


# ---------------------------------------------------------------------------
# Assemble output
# ---------------------------------------------------------------------------

def assemble_classified(
    incidents: pd.DataFrame, cache: dict[str, list[dict]]
) -> pd.DataFrame:
    """
    Explode the cached JSON-array results into one row per classified event,
    joined with the source row's id and date.
    """
    rows = []
    for _, inc in incidents.iterrows():
        events = cache.get(str(inc["id"]), [])
        for event in events:
            row = {"id": inc["id"], "date": inc["date"]}
            row.update(event)
            rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 60)
    print("Classify Incidents: OpenAI Batch API")
    print(f"Model: {MODEL}")
    print("=" * 60)

    incidents = pd.read_csv(INCIDENTS_CSV, encoding="utf-8")
    print(f"\nLoaded {len(incidents)} rows from {INCIDENTS_CSV.name}")

    # Load cache
    cache: dict[str, list[dict]] = {}
    if BATCH_CACHE.exists():
        cache = json.loads(BATCH_CACHE.read_text(encoding="utf-8"))

    cached_ids = set(cache.keys())

    # Re-queue cached entries missing any required new fields
    required_fields = {"bias_type", "source_text"}
    missing_fields = {
        k for k, events in cache.items()
        if isinstance(events, list) and events
        and not all(required_fields.issubset(e.keys()) for e in events)
    }
    if missing_fields:
        print(f"  Re-queuing {len(missing_fields)} cached rows missing new fields")
        for k in missing_fields:
            del cache[k]
        cached_ids -= missing_fields

    uncached = incidents[~incidents["id"].astype(str).isin(cached_ids)]
    print(f"  Cached: {len(cached_ids)}  |  To classify: {len(uncached)}")

    if len(uncached) > 0 or BATCH_ID_FILE.exists():
        client = OpenAI()

        if BATCH_ID_FILE.exists():
            batch_id = BATCH_ID_FILE.read_text().strip()
            print(f"\nResuming existing batch: {batch_id}")
        else:
            system_prompt = build_system_prompt()
            requests = build_batch_requests(uncached, system_prompt)

            print(f"\nStep 1: Uploading {len(requests)} requests...")
            file_id = upload_batch_file(client, requests)

            print("Step 2: Creating batch job...")
            batch_id = create_batch(client, file_id)
            BATCH_ID_FILE.write_text(batch_id)
            print(f"  Batch ID saved → {BATCH_ID_FILE.name}  (safe to kill now)")

        print("Step 3: Polling for completion (checking every 30s)...")
        output_file_id = poll_batch(client, batch_id)

        print("Step 4: Downloading results...")
        new_results = download_results(client, output_file_id)
        cache.update(new_results)
        BATCH_CACHE.write_text(
            json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        BATCH_ID_FILE.unlink(missing_ok=True)
        print(f"  Cache saved: {len(cache)} entries → {BATCH_CACHE.name}")

    print("\nAssembling output...")
    classified = assemble_classified(incidents, cache)
    classified.to_csv(CLASSIFIED_CSV, index=False, encoding="utf-8")
    print(f"  Saved {len(classified)} events → {CLASSIFIED_CSV.name}")

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Source rows:          {len(incidents)}")
    print(f"Classified events:    {len(classified)}")
    if "entry_type" in classified.columns:
        print(f"  incidents:          {(classified['entry_type'] == 'incident').sum()}")
        print(f"  summaries:          {(classified['entry_type'] == 'summary').sum()}")
    if "is_violent" in classified.columns:
        print(f"  violent incidents:  {classified['is_violent'].eq(True).sum()}")
    if "n_killed" in classified.columns:
        print(f"  total killed:       {pd.to_numeric(classified['n_killed'], errors='coerce').clip(lower=0).sum():.0f}")
    if "bias_type" in classified.columns:
        print("\nBias type breakdown:")
        for label, n in classified["bias_type"].value_counts(dropna=False).items():
            print(f"  {str(label):<15} {n:>6}")


if __name__ == "__main__":
    main()
