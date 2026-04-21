"""
Extend xenophobic incident extraction with LLM-based field extraction,
geocoding via Nominatim, and spatial join to municipality shapefiles.

Produces attacks_extended.csv (alongside incidents_1991_1993.csv) and
copies to Data_and_Code/01_dta/sample/xenenophobic-crime/attacks_new.dta.

Usage:
    poetry run python "Literature/papers/Xenophobic crime/extract_attacks.py"

Environment:
    ANTHROPIC_API_KEY must be set for the LLM extraction step.
"""

import json
import numbers
import os
import re
import time
from pathlib import Path

from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parents[3] / ".env")

import anthropic
import geopandas as gpd
import pandas as pd
from geopy.extra.rate_limiter import RateLimiter
from geopy.geocoders import Nominatim
from shapely.geometry import Point

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[2]  # xen-crime/

MARKDOWN_FILES = [
    SCRIPT_DIR / "jeder_ist_uns_der_nächste_1991_1992.md",
    SCRIPT_DIR / "jeder_ist_uns_der_nächste_1993.md",
]
INCIDENTS_CSV = SCRIPT_DIR / "incidents_1991_1993.csv"
LLM_CACHE = SCRIPT_DIR / "llm_extraction_cache.json"
GEOCODE_CACHE = SCRIPT_DIR / "geocode_cache.json"
OUTPUT_CSV = SCRIPT_DIR / "attacks_extended.csv"
OUTPUT_DTA = PROJECT_ROOT / "Data_and_Code/01_dta/sample/xenenophobic-crime/attacks_new.dta"
SHAPEFILE = PROJECT_ROOT / "Data_and_Code/01_dta/shapefiles/vg250_ebenen_1231/VG250_GEM.shp"
ATTACKS_DTA = Path.home() / "Dropbox/Ethnic Clubs/Data_and_Code/01_dta/xenenophobic-crime/attacks.dta"

# ---------------------------------------------------------------------------
# Step 0: Parse incident bullets from markdown source files
# ---------------------------------------------------------------------------

_GERMAN_MONTHS = {
    "januar": 1, "februar": 2, "märz": 3, "april": 4,
    "mai": 5, "juni": 6, "juli": 7, "august": 8,
    "september": 9, "oktober": 10, "november": 11, "dezember": 12,
}

# Date header: [**]Weekday, DD[./DD2].MM[.YYYY][**]
# Handles bold (**Samstag, 5.1.**), plain (Samstag, 1.5.), full year (1.1.1993),
# day ranges (9./10.1.), month-less ranges (16./17.)
_RE_DATE = re.compile(
    r"^\s*\*{0,2}"
    r"(?:[^*,\d]+,\s*)?"             # optional "Weekday[/Weekday], "
    r"(\d{1,2})(?:\./\d{1,2})?"      # day (first of possible range, skip /DD2)
    r"\."                             # dot after day
    r"(?:(\d{1,2})\."                # optional month + dot
    r"(?:(\d{4})\s*)?)?"             # optional year
    r"\*{0,2}\s*$"
)

# Approximate date: **Anfang/Mitte/Ende MonthName**
_RE_APPROX = re.compile(
    r"^\s*\*\*(Anfang|Mitte|Ende)\s+(\w+)\*\*\s*$", re.IGNORECASE
)

# Month section header: # JANUAR  or  **JANUAR**  or  JANUAR alone on a line
_RE_MONTH = re.compile(
    r"^\s*(?:#{1,3}\s*)?\*{0,2}"
    r"(JANUAR|FEBRUAR|MÄRZ|APRIL|MAI|JUNI|JULI|AUGUST|SEPTEMBER|OKTOBER|NOVEMBER|DEZEMBER)"
    r"\*{0,2}\s*$",
    re.IGNORECASE,
)

# Standalone 4-digit year
_RE_YEAR = re.compile(r"^\s*(19\d{2})\s*$")

# Bullets (top-level starts at column 0; sub-bullets have 2+ leading spaces)
_RE_TOP_BULLET = re.compile(r"^\*\s+(.+)$")
_RE_SUB_BULLET = re.compile(r"^\s{2,}\*\s+(.+)$")

# Noise: page headers, titles, publisher lines, short page numbers
_RE_NOISE = re.compile(
    r"^("
    r"##\s+Page\s+\d+"              # ## Page N
    r"|---+$"                       # horizontal rule
    r"|&lt;.+?&gt;"                 # HTML-encoded tags
    r"|<[a-zA-Z/].+?>"             # HTML-like tags
    r"|»Jeder ist uns.*"           # book title
    r"|konkret$"                   # journal name
    r"|\d{1,3}$"                   # bare page numbers (1-3 digits only; 4-digit years handled separately)
    r"|Redaktion\s+Konkret.*"
    r")\s*$",
    re.IGNORECASE,
)

# Stop processing a file when we hit back-matter publisher sections.
# Matches bold (**Archiv...**) in 1993 file and heading (## Archiv...) in 1991/92 file.
_RE_SECTION_END = re.compile(
    r"^(?:\*\*|#{1,3}\s+)Archiv\s+für\s+Sozialpolitik\s+e\.V\.",
    re.IGNORECASE,
)


def parse_incidents_from_markdown(paths: list) -> pd.DataFrame:
    """
    Parse date-stamped bullet entries from Jeder-ist-uns-der-Nächste markdown files.
    Each top-level and sub-level bullet becomes one record: {date, description}.
    Continuation lines (cross-page line breaks) are appended to the current bullet.
    Returns a DataFrame with columns: date (YYYY-MM-DD), description.
    """
    records = []

    for path in paths:
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()

        current_year: int | None = None
        current_month: int | None = None
        current_date: str | None = None
        current_desc: str | None = None

        def flush() -> None:
            nonlocal current_desc
            if current_desc and current_date:
                # Clean up hyphenation artifacts from PDF scanning (e.g. "Bor-\nken")
                desc = re.sub(r"(\w)-\s+([a-zäöüß])", r"\1\2", current_desc.strip())
                records.append({"date": current_date, "description": desc})
            current_desc = None

        for raw_line in lines:
            line = raw_line.rstrip()
            stripped = line.strip()

            if not stripped:
                continue

            # Back-matter publisher section — stop processing this file
            if _RE_SECTION_END.search(stripped):
                flush()
                break

            # Noise — skip without touching state
            if _RE_NOISE.match(stripped):
                continue

            # Year marker
            m = _RE_YEAR.match(stripped)
            if m:
                flush()
                current_year = int(m.group(1))
                continue

            # Month header
            m = _RE_MONTH.match(stripped)
            if m:
                current_month = _GERMAN_MONTHS[m.group(1).lower()]
                continue

            # Date header
            m = _RE_DATE.match(line)
            if m:
                flush()
                day = int(m.group(1))
                month = int(m.group(2)) if m.group(2) else current_month
                year = int(m.group(3)) if m.group(3) else current_year
                if month:
                    current_month = month
                if year:
                    current_year = year
                current_date = f"{year}-{month:02d}-{day:02d}" if (year and month) else None
                continue

            # Approximate date
            m = _RE_APPROX.match(stripped)
            if m:
                flush()
                approx = m.group(1).lower()
                month_name = m.group(2).lower()
                month = _GERMAN_MONTHS.get(month_name, current_month)
                day = 1 if approx == "anfang" else (15 if approx == "mitte" else 28)
                if month and current_year:
                    current_month = month
                    current_date = f"{current_year}-{month:02d}-{day:02d}"
                continue

            # Top-level bullet
            m = _RE_TOP_BULLET.match(line)
            if m:
                flush()
                current_desc = m.group(1).strip()
                continue

            # Sub-bullet
            m = _RE_SUB_BULLET.match(line)
            if m:
                flush()
                current_desc = m.group(1).strip()
                continue

            # Continuation line: plain text that belongs to current bullet
            # (cross-page line wraps from PDF scanning)
            if current_desc is not None and len(stripped) >= 20:
                if not stripped.startswith("#") and not stripped.startswith("*"):
                    current_desc += " " + stripped
                continue

        flush()

    df = (
        pd.DataFrame(records, columns=["date", "description"])
        if records
        else pd.DataFrame(columns=["date", "description"])
    )
    # Group by date, concatenating all bullets for the same date into one row
    df = (
        df.groupby("date", sort=True)["description"]
        .apply(" | ".join)
        .reset_index()
    )
    df.insert(0, "id", range(1, len(df) + 1))
    return df


# ---------------------------------------------------------------------------
# Few-shot examples for the LLM prompt (hand-matched from incidents + attacks)
# ---------------------------------------------------------------------------
FEW_SHOT_EXAMPLES = [
    {
        "description": (
            "In Mölln/Schleswig-Holstein werden zwei Häuser türkischer Familien "
            "durch Molotowcocktails in Brand gesetzt. Bahide Arslan (51), Yeliz "
            "Arslan (10) und Ayse Yilmaz (14) kommen ums Leben. Neun weitere "
            "Bewohner werden zum Teil schwer verletzt."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Mölln",
            "district": None,
            "state": "DE-SH",
            "incident_type": "arson",
            "target": "residential_building",
            "weapon": "molotov_cocktail",
            "victim_nationalities": ["TUR"],
            "victim_group": "guest_worker",
            "n_directly_affected": 12,
            "n_killed": 3,
            "n_life_threatening": 0,
            "n_injured": 9,
            "n_injury_unknown": 0,
            "perpetrator_type": "unknown",
            "perpetrator_n": None,
            "perpetrators_arrested": None,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "In Solingen/Nordrhein-Westfalen wird das Haus der türkischen "
            "Familie Genc durch einen Brandanschlag zerstört. Fünf Menschen "
            "sterben: Gürsün Ince (27), Hatice Genc (18), Gülüstan Öztürk (12), "
            "Hülya Genc (9) und Saime Genc (4). 14 weitere Familienmitglieder "
            "werden zum Teil schwer verletzt."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Solingen",
            "district": None,
            "state": "DE-NW",
            "incident_type": "arson",
            "target": "residential_building",
            "weapon": "molotov_cocktail",
            "victim_nationalities": ["TUR"],
            "victim_group": "guest_worker",
            "n_directly_affected": 19,
            "n_killed": 5,
            "n_life_threatening": 0,
            "n_injured": 14,
            "n_injury_unknown": 0,
            "perpetrator_type": "unknown",
            "perpetrator_n": None,
            "perpetrators_arrested": None,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "In Dresden wird der 28jährige Mosambikaner Jorge Gomondai von "
            "sieben bis zehn Skinheads aus einer fahrenden Straßenbahn geworfen. "
            "Er stirbt eine Woche später an seinen Verletzungen."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Dresden",
            "district": None,
            "state": "DE-SN",
            "incident_type": "murder",
            "target": "person_on_street",
            "weapon": "hands_feet",
            "victim_nationalities": ["MOZ"],
            "victim_group": "guest_worker",
            "n_directly_affected": 1,
            "n_killed": 1,
            "n_life_threatening": 0,
            "n_injured": 0,
            "n_injury_unknown": 0,
            "perpetrator_type": "skinhead_group",
            "perpetrator_n": None,
            "perpetrators_arrested": None,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "In Hünxe/Nordrhein-Westfalen werden zwei libanesische Mädchen "
            "(beide unter 10 Jahren) durch einen Brandanschlag auf ihr Wohnheim "
            "lebensgefährlich verletzt."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Hünxe",
            "district": None,
            "state": "DE-NW",
            "incident_type": "arson",
            "target": "asylum_seeker_home",
            "weapon": "incendiary_device",
            "victim_nationalities": ["LBN"],
            "victim_group": "asylum_seeker",
            "n_directly_affected": 2,
            "n_killed": 0,
            "n_life_threatening": 2,
            "n_injured": 0,
            "n_injury_unknown": 0,
            "perpetrator_type": "unknown",
            "perpetrator_n": None,
            "perpetrators_arrested": None,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "In Hoyerswerda überfallen 40 rechtsradikale Jugendliche nach einem "
            "Konzert einer Heavy-Metal-Band den Jugendclub »Nachtasyl«. Sie "
            "mißhandeln mehrere Gäste, schlagen den Fahrer der Band Mike Z. "
            "zusammen und stürzen den Kleinbus der Band auf ihn. Der Musiker "
            "wird lebensgefährlich verletzt. Gegen drei Jugendliche wird "
            "Haftbefehl erlassen."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Hoyerswerda",
            "district": None,
            "state": "DE-SN",
            "incident_type": "mob_attack",
            "target": "person_on_street",
            "weapon": "blunt_object",
            "victim_nationalities": ["unknown"],
            "victim_group": None,
            "n_directly_affected": 2,
            "n_killed": 0,
            "n_life_threatening": 1,
            "n_injured": 1,
            "n_injury_unknown": 0,
            "perpetrator_type": "neonazi_group",
            "perpetrator_n": 40,
            "perpetrators_arrested": True,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "Zwei Polizeibeamte nehmen vier Skinheads fest, die in der "
            "Innenstadt von Magdeburg einen 23jährigen Algerier mit Messern "
            "angegriffen und schwer verletzt haben."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Magdeburg",
            "district": None,
            "state": "DE-ST",
            "incident_type": "aggravated_assault",
            "target": "person_on_street",
            "weapon": "knife",
            "victim_nationalities": ["DZA"],
            "victim_group": None,
            "n_directly_affected": 1,
            "n_killed": 0,
            "n_life_threatening": 0,
            "n_injured": 1,
            "n_injury_unknown": 0,
            "perpetrator_type": "skinhead_group",
            "perpetrator_n": 4,
            "perpetrators_arrested": True,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "Etwa 1000 Rechtsradikale und Schaulustige greifen die Zentrale "
            "Aufnahmestelle für Asylbewerber in Rostock-Lichtenhagen an. Unter "
            "dem Beifall der Umstehenden werden Steine und Molotowcocktails "
            "geworfen. Polizei setzt Wasserwerfer ein."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Rostock",
            "district": "Lichtenhagen",
            "state": "DE-MV",
            "incident_type": "mob_attack",
            "target": "asylum_seeker_home",
            "weapon": "molotov_cocktail",
            "victim_nationalities": ["unknown"],
            "victim_group": "asylum_seeker",
            "n_directly_affected": 0,
            "n_killed": 0,
            "n_life_threatening": 0,
            "n_injured": 0,
            "n_injury_unknown": 0,
            "perpetrator_type": "neonazi_group",
            "perpetrator_n": 1000,
            "perpetrators_arrested": None,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "Brandanschlag auf ein Asylbewerberwohnheim in Freising/Bayern."
        ),
        "output": {
            "entry_type": "incident",
            "incident_date": None,
            "location": "Freising",
            "district": None,
            "state": "DE-BY",
            "incident_type": "arson",
            "target": "asylum_seeker_home",
            "weapon": "fire_accelerant",
            "victim_nationalities": [],
            "victim_group": "asylum_seeker",
            "n_directly_affected": 0,
            "n_killed": 0,
            "n_life_threatening": 0,
            "n_injured": 0,
            "n_injury_unknown": 0,
            "perpetrator_type": "unknown",
            "perpetrator_n": None,
            "perpetrators_arrested": None,
            "category": "xenophobic",
        },
    },
    {
        "description": (
            "Das Bundesarbeitsministerium stellt eine Studie des »Instituts für "
            "Sozialforschung und Gesellschaftspolitik« in Köln vor, in der vor "
            "der Ausländerfeindlichkeit in den fünf neuen Bundesländern gewarnt "
            "wird."
        ),
        "output": {
            "entry_type": "statistic",
            "incident_date": None,
            "location": "Köln",
            "district": None,
            "state": "DE-NW",
            "incident_type": None,
            "target": None,
            "weapon": None,
            "victim_nationalities": [],
            "victim_group": None,
            "n_directly_affected": 0,
            "n_killed": 0,
            "n_life_threatening": 0,
            "n_injured": 0,
            "n_injury_unknown": 0,
            "perpetrator_type": "unknown",
            "perpetrator_n": None,
            "perpetrators_arrested": None,
            "category": "xenophobic",
        },
    },
]

SYSTEM_PROMPT = """\
You extract structured fields from German-language xenophobic incident descriptions (1991-1993).
Return ONLY a JSON object with these fields (no markdown, no explanation):

{
  "entry_type": "incident" | "verdict" | "statistic" | "policy",
  "incident_date": "YYYY-MM-DD" | null,
  "location": string,
  "district": string | null,
  "state": "DE-BW"|"DE-BY"|"DE-BE"|"DE-BB"|"DE-HB"|"DE-HH"|"DE-HE"|"DE-MV"|"DE-NI"|"DE-NW"|"DE-RP"|"DE-SL"|"DE-SN"|"DE-ST"|"DE-SH"|"DE-TH" | null,
  "incident_type": "arson"|"simple_assault"|"aggravated_assault"|"murder"|"attempted_murder"|"shooting"|"bombing"|"vandalism"|"desecration"|"property_damage"|"mob_attack"|"harassment"|"threat"|"discrimination" | null,
  "target": "asylum_seeker_home"|"residential_building"|"commercial_property"|"memorial"|"cemetery"|"religious_site"|"soviet_memorial"|"person_on_street"|"individual"|"community_center"|"vehicle" | null,
  "weapon": "firearm"|"knife"|"molotov_cocktail"|"incendiary_device"|"explosive"|"blunt_object"|"baseball_bat"|"stones"|"gas_pistol"|"hands_feet"|"fire_accelerant"|"unknown" | null,
  "victim_nationalities": ["ISO 3166-1 alpha-3" | "unknown" | "multiple"],
  "victim_group": "asylum_seeker"|"guest_worker"|"ethnic_german_resettler"|"tourist"|"student"|"homeless" | null,
  "n_directly_affected": integer,
  "n_killed": integer,
  "n_life_threatening": integer,
  "n_injured": integer,
  "n_injury_unknown": integer,
  "perpetrator_type": "individual"|"group"|"skinhead_group"|"neonazi_group"|"police"|"unknown",
  "perpetrators_arrested": true | false | null,
  "perpetrator_n": integer | null,
  "category": "xenophobic"|"antisemitic"|"both"
}

Rules:
- entry_type: "incident" = actual attack/crime. "verdict" = court sentencing or Urteil. "statistic" = study/statistics/Studie. "policy" = policy event, demonstration, political decision.
- incident_date: Only set (YYYY-MM-DD) for "verdict"/"statistic" entries where the text mentions the date the original incident occurred. Otherwise null.
- location: City name only, no state suffix (e.g. "Mölln" not "Mölln/Schleswig-Holstein").
- district: Sub-city district if mentioned (e.g. "Lichtenhagen" from "Rostock-Lichtenhagen"). null otherwise.
- state: ISO 3166-2:DE code derived from state name in text or well-known city locations. null if unknown. Mappings: Bayern->DE-BY, Nordrhein-Westfalen->DE-NW, Schleswig-Holstein->DE-SH, Sachsen->DE-SN, Sachsen-Anhalt->DE-ST, Brandenburg->DE-BB, Mecklenburg-Vorpommern->DE-MV, Thüringen->DE-TH, Hessen->DE-HE, Niedersachsen->DE-NI, Baden-Württemberg->DE-BW, Rheinland-Pfalz->DE-RP, Saarland->DE-SL, Hamburg->DE-HH, Bremen->DE-HB, Berlin->DE-BE.
- incident_type: Best-matching type. null for non-incident entries. arson=Brandanschlag/angezündet. murder=getötet/ermordet/starb. mob_attack=group of 10+ attackers. aggravated_assault=serious assault with weapon or severe injury. simple_assault=minor assault. desecration=graves/memorials defaced.
- target: Primary target. null for non-incident entries. asylum_seeker_home=Asylbewerberheim/Aufnahmelager. residential_building=private home/apartment. person_on_street=attack on persons in public space. individual=named individual.
- weapon: Primary weapon. null for non-incidents or unknown. molotov_cocktail=Molotowcocktail explicitly mentioned. fire_accelerant=general arson/Brandanschlag without specific method. incendiary_device=other fire-starting device. For multiple weapons, pick the most severe.
- victim_nationalities: ISO 3166-1 alpha-3 codes. Türken->TUR, Vietnamesen->VNM, Mosambikaner->MOZ, Rumänen->ROU, Afghanen->AFG, Iraner->IRN, Syrer->SYR, Libanese->LBN, Jugoslawen->YUG, Polen->POL, Nigerianer->NGA, Marokkaner->MAR, Algerier->DZA, Ghanaer->GHA, Äthiopier->ETH. For ethnic groups without a country (Roma, Kurden, Tamilen): use "unknown". [] if no victims mentioned.
- victim_group: asylum_seeker if in Asylbewerberheim/Aufnahmelager. guest_worker if established foreign resident/Gastarbeiter. null if unclear or non-incident.
- n_directly_affected: Total individuals directly harmed (sum of killed + life-threatening + injured). 0 if no human victims or unknown.
- n_killed: Deaths (starb, getötet, ermordet, ums Leben gekommen). 0 if none.
- n_life_threatening: Explicitly "lebensgefährlich verletzt" or "schwebt in Lebensgefahr". 0 if none.
- n_injured: Other injuries (verletzt, zusammengeschlagen). 0 if none. Do NOT double-count with n_life_threatening.
- n_injury_unknown: Injured persons with unspecified severity. 0 if none.
- perpetrator_type: skinhead_group=explicitly Skinheads. neonazi_group=Rechtsradikale/Neonazis/NPD. group=multiple unknown perps. individual=single perp. unknown=not specified or non-incident.
- perpetrator_n: Integer if stated. null if unknown or range given.
- perpetrators_arrested: true if arrest/Festnahme/Haftbefehl mentioned. false if explicitly not arrested. null if not mentioned.
- category: xenophobic=targets foreigners/asylum seekers. antisemitic=targets Jewish persons/sites. both=targets both. Infer from context for non-incident entries.
- Output ONLY the JSON object, no markdown."""

# ---------------------------------------------------------------------------
# Step 1: LLM-based field extraction
# ---------------------------------------------------------------------------


def build_user_prompt(description: str) -> str:
    """Build the user prompt with few-shot examples and the target description."""
    examples_text = ""
    for ex in FEW_SHOT_EXAMPLES:
        examples_text += f"\nDescription: {ex['description']}\nOutput: {json.dumps(ex['output'])}\n"

    return (
        f"Here are examples:\n{examples_text}\n"
        f"Now extract fields from this description:\n\n{description}"
    )


def extract_fields_llm(
    incidents: pd.DataFrame,
    batch_size: int = 50,
) -> list[dict]:
    """
    Extract structured fields from incident descriptions using Claude Haiku.
    Results are cached in LLM_CACHE (keyed by date|description[:60]).
    """
    # Load cache; purge empty entries (previous failures) so they get retried
    cache = {}
    if LLM_CACHE.exists():
        with open(LLM_CACHE, "r", encoding="utf-8") as f:
            raw = json.load(f)
        for k, v in raw.items():
            if isinstance(v, dict) and v:
                cache[k] = v

    results = []
    to_extract = []

    for _, row in incidents.iterrows():
        key = f"{row['date']}|{row['description'][:60]}"
        if key in cache:
            results.append(cache[key])
        else:
            to_extract.append((key, row["description"]))
            results.append(None)

    if not to_extract:
        print(f"  All {len(cache)} incidents found in cache.")
    elif not os.environ.get("ANTHROPIC_API_KEY"):
        print(f"  WARNING: ANTHROPIC_API_KEY not set. {len(to_extract)} incidents need extraction.")
        print(f"  Set the env var and re-run to extract. Using cache only ({len(cache)} entries).")
        for i, (_, row) in enumerate(incidents.iterrows()):
            if results[i] is None:
                results[i] = {}
        return results
    else:
        print(f"  Extracting {len(to_extract)} incidents via Claude API...")

    client = anthropic.Anthropic()
    max_retries = 3

    extracted_count = 0
    for key, description in to_extract:
        user_msg = build_user_prompt(description)

        for attempt in range(max_retries + 1):
            try:
                response = client.messages.create(
                    model="claude-haiku-4-5-20251001",
                    max_tokens=512,
                    system=SYSTEM_PROMPT,
                    messages=[{"role": "user", "content": user_msg}],
                )
                text = response.content[0].text.strip()
                if text.startswith("```"):
                    text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
                parsed = json.loads(text)
                cache[key] = parsed
                break
            except anthropic.APIStatusError as e:
                if e.status_code == 529 and attempt < max_retries:
                    wait = 2 ** (attempt + 1)
                    time.sleep(wait)
                    continue
                print(f"    Error for {key[:40]}: {e}")
                break
            except (json.JSONDecodeError, anthropic.APIError) as e:
                print(f"    Error for {key[:40]}: {e}")
                break

        extracted_count += 1
        if extracted_count % 100 == 0:
            print(f"    Processed {extracted_count}/{len(to_extract)}")
            with open(LLM_CACHE, "w", encoding="utf-8") as f:
                json.dump(cache, f, ensure_ascii=False, indent=2)

    # Final cache save
    if to_extract:
        with open(LLM_CACHE, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
        print(f"    Done. Cache saved ({len(cache)} entries).")

    # Fill in results from cache
    for i, (_, row) in enumerate(incidents.iterrows()):
        if results[i] is None:
            key = f"{row['date']}|{row['description'][:60]}"
            results[i] = cache.get(key, {})

    return results


# ---------------------------------------------------------------------------
# Step 2: Nominatim geocoding
# ---------------------------------------------------------------------------

def normalize_location_for_geocoding(loc: str) -> str:
    """Clean location string for Nominatim queries."""
    if not loc or loc == "???":
        return ""

    # Replace "/" with ", " for "City/State" patterns
    loc = re.sub(r"/", ", ", loc)

    # Handle district names: "Berlin-Moabit" -> "Berlin Moabit"
    # But keep compound city names like "Frankfurt-Oder"
    # Heuristic: split on hyphen only if first part is a known large city
    large_cities = {
        "Berlin", "Hamburg", "München", "Köln", "Frankfurt",
        "Düsseldorf", "Stuttgart", "Dortmund", "Essen", "Bremen",
        "Dresden", "Leipzig", "Hannover", "Nürnberg", "Rostock",
    }
    parts = loc.split("-")
    if len(parts) == 2 and parts[0].strip() in large_cities:
        loc = parts[0].strip() + " " + parts[1].strip()

    # Remove "bei X" qualifiers for geocoding (use main city)
    loc = re.sub(r"\s+bei\s+.*", "", loc)

    # Remove "Kreis" prefix
    loc = re.sub(r"^Kreis\s+", "", loc)

    return loc.strip()


def geocode_locations(incidents: pd.DataFrame) -> dict[str, tuple[float, float]]:
    """
    Geocode unique location strings to (lat, lon) via Nominatim.
    Results are cached in GEOCODE_CACHE.
    """
    # Load cache
    cache = {}
    if GEOCODE_CACHE.exists():
        with open(GEOCODE_CACHE, "r", encoding="utf-8") as f:
            cache = json.load(f)

    # Get unique locations
    unique_locs = incidents["location"].dropna().unique()
    unique_locs = [loc for loc in unique_locs if loc and loc != "???"]

    to_geocode = []
    for loc in unique_locs:
        norm = normalize_location_for_geocoding(loc)
        if norm and norm not in cache:
            to_geocode.append((loc, norm))

    if to_geocode:
        print(f"  Geocoding {len(to_geocode)} unique locations...")
        geolocator = Nominatim(user_agent="xen_crime_research_project", timeout=10)
        geocode_fn = RateLimiter(geolocator.geocode, min_delay_seconds=1.1)

        for i, (orig, norm) in enumerate(to_geocode):
            try:
                result = geocode_fn(norm, country_codes="de")
                if result:
                    cache[norm] = {
                        "lat": result.latitude,
                        "lon": result.longitude,
                        "display": result.address,
                    }
                else:
                    # Try just the first word (city name)
                    city_only = norm.split(",")[0].strip()
                    if city_only != norm:
                        result = geocode_fn(city_only, country_codes="de")
                        if result:
                            cache[norm] = {
                                "lat": result.latitude,
                                "lon": result.longitude,
                                "display": result.address,
                            }
                    if norm not in cache:
                        cache[norm] = None
                        print(f"    Not found: {orig} -> {norm}")
            except Exception as e:
                cache[norm] = None
                print(f"    Error geocoding {orig}: {e}")

            if (i + 1) % 50 == 0:
                print(f"    Geocoded {i + 1}/{len(to_geocode)}")
                with open(GEOCODE_CACHE, "w", encoding="utf-8") as f:
                    json.dump(cache, f, ensure_ascii=False, indent=2)

        # Final save
        with open(GEOCODE_CACHE, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
        print(f"    Done. Cache has {len(cache)} entries.")

    return cache


def assign_coordinates(incidents: pd.DataFrame, geocode_cache: dict) -> pd.DataFrame:
    """Add lat/lon columns to incidents based on geocoded locations."""
    lats, lons = [], []
    for loc in incidents["location"]:
        norm = normalize_location_for_geocoding(loc)
        entry = geocode_cache.get(norm)
        if entry and entry is not None:
            lats.append(entry["lat"])
            lons.append(entry["lon"])
        else:
            lats.append(None)
            lons.append(None)
    incidents = incidents.copy()
    incidents["lat"] = lats
    incidents["lon"] = lons
    return incidents


# ---------------------------------------------------------------------------
# Step 3: Spatial join to municipality shapefiles
# ---------------------------------------------------------------------------

def spatial_join_municipalities(incidents: pd.DataFrame) -> pd.DataFrame:
    """
    Point-in-polygon join with VG250_GEM.shp (EPSG:31467).
    Adds ags_8, ags_5, and gem_name columns.
    """
    print("Step 3: Spatial join to municipality shapefiles...")
    municipalities = gpd.read_file(SHAPEFILE)

    # Filter to valid geocoded rows
    has_coords = incidents["lat"].notna() & incidents["lon"].notna()
    geo_df = incidents[has_coords].copy()

    if geo_df.empty:
        incidents["ags_8"] = None
        incidents["ags_5"] = None
        incidents["gem_name"] = None
        return incidents

    # Create GeoDataFrame from geocoded points (WGS84)
    geometry = [Point(lon, lat) for lon, lat in zip(geo_df["lon"], geo_df["lat"])]
    points_gdf = gpd.GeoDataFrame(geo_df, geometry=geometry, crs="EPSG:4326")

    # Reproject to match shapefile CRS (EPSG:31467)
    points_gdf = points_gdf.to_crs(municipalities.crs)

    # Spatial join: point in polygon
    joined = gpd.sjoin(points_gdf, municipalities[["AGS", "GEN", "geometry"]], how="left", predicate="within")

    # Fallback: nearest neighbor within 5km for unmatched points
    unmatched = joined[joined["AGS"].isna()]
    if len(unmatched) > 0:
        print(f"  {len(unmatched)} points not within any municipality, trying nearest-neighbor...")
        for idx in unmatched.index:
            pt = points_gdf.loc[idx, "geometry"]
            # Buffer 5km
            buffer = pt.buffer(5000)
            candidates = municipalities[municipalities.geometry.intersects(buffer)]
            if not candidates.empty:
                distances = candidates.geometry.centroid.distance(pt)
                nearest_idx = distances.idxmin()
                joined.loc[idx, "AGS"] = municipalities.loc[nearest_idx, "AGS"]
                joined.loc[idx, "GEN"] = municipalities.loc[nearest_idx, "GEN"]

    # Map back to original DataFrame
    incidents = incidents.copy()
    incidents["ags_8"] = None
    incidents["ags_5"] = None
    incidents["gem_name"] = None

    for idx in joined.index:
        if pd.notna(joined.loc[idx, "AGS"]):
            ags = str(joined.loc[idx, "AGS"])
            incidents.loc[idx, "ags_8"] = ags
            incidents.loc[idx, "ags_5"] = ags[:5]
            incidents.loc[idx, "gem_name"] = joined.loc[idx, "GEN"]

    n_matched = incidents["ags_5"].notna().sum()
    print(f"  Matched {n_matched}/{has_coords.sum()} geocoded incidents to municipalities")
    return incidents


# ---------------------------------------------------------------------------
# Step 4: Validation against attacks.dta
# ---------------------------------------------------------------------------

def validate_against_reference(extended: pd.DataFrame) -> None:
    """Cross-reference with Krueger-Pischke attacks.dta for overlapping incidents."""
    print("\nStep 4: Validation against attacks.dta...")

    if not ATTACKS_DTA.exists():
        print("  attacks.dta not found, skipping validation.")
        return

    ref = pd.read_stata(ATTACKS_DTA)
    print(f"  Reference dataset: {len(ref)} attacks")

    # Parse reference dates (M/DD/YY format, may have leading spaces) to YYYY-MM-DD
    def parse_ref_date(d):
        try:
            parts = d.strip().split("/")
            month, day, year = int(parts[0]), int(parts[1]), int(parts[2])
            year = 1900 + year if year > 50 else 2000 + year
            return f"{year}-{month:02d}-{day:02d}"
        except (ValueError, IndexError, AttributeError):
            return None

    ref["date_std"] = ref["date"].apply(parse_ref_date)
    ref["city_lower"] = ref["city"].str.lower().str.strip()

    ext = extended.copy()
    ext["city_lower"] = ext["location"].str.split("/").str[0].str.lower().str.strip()
    ext["desc_lower"] = ext["description"].str.lower()

    # Match on date + city (try location column, then description text)
    matches = []
    for _, r_row in ref.iterrows():
        if not r_row["date_std"]:
            continue
        date_match = ext[ext["date"] == r_row["date_std"]]
        if date_match.empty:
            continue
        ref_city = r_row["city_lower"]
        # Try location column
        candidates = date_match[
            date_match["city_lower"].str.contains(ref_city, na=False, regex=False)
            | date_match["city_lower"].apply(lambda x: x in ref_city if pd.notna(x) else False)
        ]
        if candidates.empty:
            # Fallback: search in description text
            candidates = date_match[
                date_match["desc_lower"].str.contains(ref_city, na=False, regex=False)
            ]
        if len(candidates) > 0:
            matches.append((r_row, candidates.iloc[0]))

    print(f"  Matched {len(matches)}/{len(ref)} reference attacks to our incidents")

    if not matches:
        return

    # Field-by-field agreement (only when both sides have values)
    def _is_empty(val):
        return pd.isna(val) or (isinstance(val, str) and not val.strip())

    # Numeric fields
    for label, ref_col, ext_col in [("kild", "kild", "n_killed"), ("wnd", "wnd", "n_injured")]:
        agree, total = 0, 0
        for r_row, e_row in matches:
            r_val, e_val = r_row.get(ref_col), e_row.get(ext_col)
            if _is_empty(r_val) or _is_empty(e_val):
                continue
            total += 1
            if isinstance(r_val, numbers.Number) and isinstance(e_val, numbers.Number):
                if abs(float(r_val) - float(e_val)) < 0.5:
                    agree += 1
        print(f"    {label}: {agree}/{total} agree ({agree/total:.0%})" if total else f"    {label}: no comparable values")

    # Nationality: check if ref natl_1 appears in our pipe-separated victim_nationalities
    agree, total = 0, 0
    for r_row, e_row in matches:
        r_val = r_row.get("natl_1")
        e_val = e_row.get("victim_nationalities")
        if _is_empty(r_val) or _is_empty(e_val):
            continue
        total += 1
        if str(r_val).lower().strip() in str(e_val).lower():
            agree += 1
    print(f"    natl: {agree}/{total} agree ({agree/total:.0%})" if total else "    natl: no comparable values")


# ---------------------------------------------------------------------------
# Step 5: Assemble and output
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("Extract Attacks: LLM + Geocoding + Spatial Join Pipeline")
    print("=" * 60)

    # Step 0: Parse incidents from markdown source files
    print("\nStep 0: Parsing incidents from markdown files...")
    incidents = parse_incidents_from_markdown(MARKDOWN_FILES)
    print(f"  {len(incidents)} bullets parsed")
    incidents.to_csv(INCIDENTS_CSV, index=False, encoding="utf-8")
    print(f"  Saved to {INCIDENTS_CSV}")

    # Step 1: LLM extraction
    print("\nStep 1: LLM-based field extraction (Claude Haiku)...")
    llm_results = extract_fields_llm(incidents)

    # Merge LLM fields into dataframe
    llm_fields = [
        "entry_type", "incident_date", "location", "district", "state",
        "incident_type", "target", "weapon",
        "victim_nationalities", "victim_group",
        "n_directly_affected", "n_killed", "n_life_threatening",
        "n_injured", "n_injury_unknown",
        "perpetrator_type", "perpetrator_n", "perpetrators_arrested",
        "category",
    ]
    # Normalize: if LLM returned a list of dicts, take first element
    llm_results = [r[0] if isinstance(r, list) else r for r in llm_results]
    for field in llm_fields:
        incidents[field] = [r.get(field) for r in llm_results]

    # Convert list fields to pipe-separated strings for CSV/DTA
    incidents["victim_nationalities"] = incidents["victim_nationalities"].apply(
        lambda x: "|".join(x) if isinstance(x, list) else ""
    )

    # Coerce numeric fields
    for col in ["n_directly_affected", "n_killed", "n_life_threatening", "n_injured", "n_injury_unknown", "perpetrator_n"]:
        incidents[col] = pd.to_numeric(incidents[col], errors="coerce")

    # Step 2: Geocoding
    print("\nStep 2: Geocoding locations...")
    geocode_cache = geocode_locations(incidents)
    incidents = assign_coordinates(incidents, geocode_cache)
    n_geocoded = incidents["lat"].notna().sum()
    n_total = len(incidents[incidents["location"].notna() & (incidents["location"] != "???")])
    print(f"  Geocoded {n_geocoded}/{n_total} incidents with valid locations")

    # Step 3: Spatial join
    incidents = spatial_join_municipalities(incidents)

    # Step 4: Validation
    validate_against_reference(incidents)

    # Step 5: Output
    print("\nStep 5: Writing outputs...")

    # Column order for output
    output_cols = [
        "date", "entry_type", "incident_date",
        "location", "district", "state",
        "lat", "lon", "ags_8", "ags_5", "gem_name",
        "incident_type", "target", "weapon",
        "victim_nationalities", "victim_group",
        "n_directly_affected", "n_killed", "n_life_threatening",
        "n_injured", "n_injury_unknown",
        "perpetrator_type", "perpetrator_n", "perpetrators_arrested",
        "category",
        "description",
    ]

    output = incidents[output_cols].copy()
    output.to_csv(OUTPUT_CSV, index=False, encoding="utf-8")
    print(f"  CSV: {OUTPUT_CSV}")

    # Write Stata .dta
    dta_df = output.copy()
    for col in dta_df.select_dtypes(include=["object", "str"]).columns:
        dta_df[col] = dta_df[col].fillna("").astype(str).str[:2045]
    dta_df.to_stata(OUTPUT_DTA, write_index=False, version=118)
    print(f"  DTA: {OUTPUT_DTA}")

    # Summary statistics
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total entries:         {len(output)}")
    print(f"  incidents:           {(output['entry_type'] == 'incident').sum()}")
    print(f"  verdicts:            {(output['entry_type'] == 'verdict').sum()}")
    print(f"  statistics/policy:   {(output['entry_type'].isin(['statistic', 'policy'])).sum()}")
    print(f"Geocoded:              {output['lat'].notna().sum()}")
    print(f"Municipality match:    {output['ags_5'].notna().sum()}")
    print(f"Has nationality:       {(output['victim_nationalities'].fillna('') != '').sum()}")
    print(f"Has weapon:            {output['weapon'].notna().sum()}")
    print(f"Total killed:          {output['n_killed'].sum()}")
    print(f"Total life-threatening:{output['n_life_threatening'].sum()}")
    print(f"Total injured:         {output['n_injured'].sum()}")
    print(f"Category xenophobic:   {(output['category'] == 'xenophobic').sum()}")
    print(f"Category antisemitic:  {(output['category'] == 'antisemitic').sum()}")
    print(f"Category both:         {(output['category'] == 'both').sum()}")


if __name__ == "__main__":
    main()
