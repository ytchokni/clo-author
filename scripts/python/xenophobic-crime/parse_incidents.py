"""
Parse incident entries from 'Jeder ist uns der Nächste' documentation
into a structured CSV with columns:
  date, location, description, n_killed, n_wounded, n_life_threateningly_wounded
"""

import re
import csv
import glob
import sys

# German month names → month numbers
MONTHS = {
    'JANUAR': 1, 'FEBRUAR': 2, 'MÄRZ': 3, 'APRIL': 4,
    'MAI': 5, 'JUNI': 6, 'JULI': 7, 'AUGUST': 8,
    'SEPTEMBER': 9, 'OKTOBER': 10, 'NOVEMBER': 11, 'DEZEMBER': 12
}

# German number words → integers
NUM_WORDS = {
    'ein': 1, 'eine': 1, 'einem': 1, 'einen': 1, 'einer': 1,
    'beide': 2, 'beiden': 2, 'beider': 2,
    'zwei': 2, 'drei': 3, 'vier': 4, 'fünf': 5, 'sechs': 6,
    'sieben': 7, 'acht': 8, 'neun': 9, 'zehn': 10,
    'elf': 11, 'zwölf': 12, 'dreizehn': 13, 'vierzehn': 14,
    'fünfzehn': 15, 'sechzehn': 16, 'siebzehn': 17, 'achtzehn': 18,
    'neunzehn': 19, 'zwanzig': 20, 'dreißig': 30, 'vierzig': 40,
    'fünfzig': 50, 'sechzig': 60, 'siebzig': 70, 'achtzig': 80,
    'neunzig': 90, 'hundert': 100, 'mehrere': 3, 'zahlreiche': 5,
    'einige': 3, 'etliche': 4,
}

# Extended number pattern for regex (includes "beiden")
NUM_RE = r'(\d+|beide[nr]?|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|dreizehn|vierzehn|fünfzehn|sechzehn|siebzehn|achtzehn|neunzehn|zwanzig|mehrere|zahlreiche|einige)'

# Nouns that can describe victims (broad list for German compound nouns)
VICTIM_NOUNS = (
    r'(?:personen?|menschen?|bewohner|bewohnerin(?:nen)?|opfer|'
    r'ausländer|flüchtlinge?|gäste?|anwesende|besucher|jugendliche[nr]?|'
    r'kinder|frauen?|männer|asylbewerber|namibier|nigerianer|türken?|'
    r'araber|iraner|iraker|albaner|afghanen?|vietnamesen?|rumänen?|'
    r'mosambikaner|angolaner|kurden?|jugoslawen?|polen?|libanes[ei]n?|'
    r'afrikaner|chinesen?|inder|griechen?|italiener|spanier|'
    r'skinheads?|rechtsradikale[nr]?|neonazis?|heimbewohner|'
    r'soldaten?|polizisten?|feuerwehrleute|'
    r'(?:[a-zäöüß]+jährige[nr]?))'  # catches "23jährige" etc.
)

# Day-of-week patterns (used for date detection)
WEEKDAYS = r'(?:Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)'
# Date pattern: "Weekday, DD.MM." or "Weekday/Weekday, DD./DD.MM." etc.
DATE_PATTERN = re.compile(
    rf'({WEEKDAYS}(?:/{WEEKDAYS})?[\s,]+\d{{1,2}}\.(?:/\d{{1,2}}\.)?\s*\d{{0,2}}\.?)',
    re.IGNORECASE
)
# Simpler date with just day.month
SIMPLE_DATE = re.compile(r'(\d{1,2})\.(\d{1,2})\.')
# Approximate date markers
APPROX_DATE = re.compile(
    r'(Anfang|Mitte|Ende|Frühjahr|Herbst|Sommer|Winter)\s*'
    r'(?:bis\s+(?:Mitte|Ende)\s+)?'
    r'(Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)?',
    re.IGNORECASE
)

# German state abbreviations/names for location extraction
STATES = [
    'Baden-Württemberg', 'Bayern', 'Berlin', 'Brandenburg', 'Bremen',
    'Hamburg', 'Hessen', 'Mecklenburg-Vorpommern', 'Niedersachsen',
    'Nordrhein-Westfalen', 'Rheinland-Pfalz', 'Saarland', 'Sachsen-Anhalt',
    'Sachsen', 'Schleswig-Holstein', 'Thüringen',
]


def parse_german_number(text):
    """Parse a German number word or digit string to integer."""
    text = text.strip().lower()
    if text.isdigit():
        return int(text)
    # Handle compound numbers like "fünfundzwanzig"
    if text in NUM_WORDS:
        return NUM_WORDS[text]
    # Try to find a number at the start
    m = re.match(r'(\d+)', text)
    if m:
        return int(m.group(1))
    return None


def normalize_text(text):
    """Remove OCR hyphenation artifacts (e.g., 'Men- schen' → 'Menschen')."""
    # Remove hyphen-space at line breaks
    text = re.sub(r'(\w)- (\w)', r'\1\2', text)
    # Also handle hyphen-newline
    text = re.sub(r'(\w)-\n(\w)', r'\1\2', text)
    return text


def extract_killed(text):
    """Extract number of people killed from incident description."""
    t = normalize_text(text).lower()
    killed = 0

    # Count "sterben" clauses - each with potential number
    # Pattern: "Name1, Name2 und Name3 sterben/kommen ums Leben"
    # Count named victims: "X (age) und Y (age) sterben"
    name_death = re.findall(
        r'(?:und\s+)?[A-ZÄÖÜ][a-zäöüß]+\s+(?:[A-ZÄÖÜ][a-zäöüß]*\.?\s+)?'
        r'(?:\(\d+\)\s+)?'
        r'(?:sterben|komm(?:en|t)\s+(?:bei\s+\w+\s+\w+\s+)?ums\s+leben)',
        text  # use original case for name detection
    )

    # Count all "sterben" occurrences with preceding/following names/numbers
    # Use word boundary to avoid matching "sterbende", "aussterben", etc.
    for m in re.finditer(r'\bsterben\b|kommen?\s+(?:bei\s+(?:dem|der)\s+\w+\s+)?ums\s+leben', t):
        before = t[max(0, m.start()-200):m.start()]
        after = t[m.end():m.end()+30]

        # Count names with ages in parens: "Hülya Genc (9), ... und Hatie Genc (18)"
        named = re.findall(r'[a-zäöüß]+\s+(?:[a-zäöüß]+\s+)?\(\d+\)', before)
        if len(named) >= 2:
            if len(named) > killed:
                killed = len(named)
            continue

        # Count comma+und separated named persons (only for "kommen ums Leben" pattern)
        # e.g., "Bahide Arslan, ... Ayse Yilmaz und ... Yeliz Arslan kommen ums Leben"
        if 'ums leben' in t[m.start():m.end()+15]:
            und_count = before.count(' und ')
            comma_count = before.count(',')
            if und_count >= 1 and comma_count >= 1:
                # Count capitalized name pairs (first+last name)
                caps = len(re.findall(r'[A-ZÄÖÜ][a-zäöüß]+\s+[A-ZÄÖÜ][a-zäöüß]+', text[max(0,m.start()-200):m.start()]))
                if caps >= 2:
                    if caps > killed:
                        killed = caps
                    continue

        # Check for number word BEFORE "sterben"
        n_match = re.search(NUM_RE.lower() + r'\s+(?:\w+\s+){0,4}$', before)
        if n_match:
            n = parse_german_number(n_match.group(1))
            if n and n > killed:
                killed = n
        else:
            # Check for number word AFTER "sterben" (e.g., "sterben zwei Menschen")
            n_match = re.search(r'^\s+' + NUM_RE.lower() + r'\s+', after)
            if n_match:
                n = parse_german_number(n_match.group(1))
                if n and n > killed:
                    killed = n
            elif killed == 0:
                killed = 1

    # Direct patterns
    death_patterns = [
        # "stirbt an seinen Verletzungen"
        (r'stirbt', 1),
        # "ermordet" (allow long distance for compound German sentences)
        (r'(?:wird|wurde)\s+.{0,150}ermordet', 1),
        # "getötet"
        (r'(?:wird|wurde|werden)\s+.{0,150}getötet', 1),
        # "tödlichen Schädelbruch/Verletzungen"
        (r'(?:tödlich(?:en?|er)\s+(?:schädelbruch|verletzung|kopfverletzung|stich))', 1),
        # "Todesopfer"
        (NUM_RE.lower() + r'\s+todes(?:opfer|fälle)', None),
        # "X Menschen getötet/ermordet"
        (NUM_RE.lower() + r'\s+(?:\w+\s+){0,2}(?:getötet|ermordet)', None),
        # "erschossen" (shot dead, allow long distance)
        (r'(?:wird|wurde|werden)\s+.{0,150}erschossen', 1),
        # "tot aufgefunden"
        (r'tot\s+aufgefunden', 1),
        # "verbrennt/verbrennen"
        (r'(?:verbrennt|verbrennen)', 1),
    ]

    for pattern, default_n in death_patterns:
        m = re.search(pattern, t)
        if m:
            if default_n is None:
                # Extract number from match
                groups = m.groups()
                if groups and groups[0]:
                    n = parse_german_number(groups[0])
                    if n and n > killed:
                        killed = n
            elif killed == 0:
                killed = default_n

    return killed


def extract_life_threatening(text):
    """Extract number of people life-threateningly wounded."""
    t = normalize_text(text).lower()
    count = 0

    # Check for "lebensgefährlich" or "Lebensgefahr" anywhere
    if 'lebensgefährlich' not in t and 'lebensgefahr' not in t:
        return 0

    # Look for number within ~60 chars BEFORE "lebensgefährlich verletzt"
    for m in re.finditer(r'lebensgefährlich\w*\s+(?:verletzt\w*|verletzung\w*)', t):
        before = t[max(0, m.start()-60):m.start()]
        n_match = re.search(
            NUM_RE.lower() + r'\s+(?:\w+\s+){0,4}$',
            before
        )
        if n_match:
            num_str = n_match.group(1)
            # Check this isn't an age (e.g., "23 alte" or "19 und 23 alte")
            # Look at text right after the number in the original before string
            num_end_in_before = n_match.start(1) + len(num_str)
            text_after_num = before[num_end_in_before:]
            if re.match(r'\s+(?:und\s+\d+\s+)?(?:alte[nr]?\b|jährige|jahre?\s+alte)', text_after_num):
                # This is an age, not a count
                # Fall through to check if "zwei" appears before the ages
                zwei_match = re.search(r'\b(zwei|drei|vier|fünf|beide[nr]?)\b', before[:n_match.start(1)])
                if zwei_match:
                    n = parse_german_number(zwei_match.group(1))
                    if n and n > count:
                        count = n
                        continue
            else:
                n = parse_german_number(num_str)
                if n and n > count:
                    count = n
                    continue
        if count == 0:
            count = 1

    # Also match "mit lebensgefährlichen Verletzungen"
    for m in re.finditer(r'lebensgefährlichen\s+verletzungen', t):
        before = t[max(0, m.start()-120):m.start()]
        # Count items in list: "ein Säugling, ein Kind und ein Junge werden ... mit lebensgefährlichen..."
        n_match = re.search(NUM_RE.lower() + r'\s+(?:\w+\s+){0,4}$', before)
        if n_match:
            n = parse_german_number(n_match.group(1))
            if n and n > count:
                count = n
        # Count comma/und-separated items with "ein/eine"
        items = re.findall(r'(?:ein(?:e[mnrs]?)?\s+[\w]+)', before)
        if len(items) > count:
            count = len(items)
        if count == 0:
            count = 1

    # "schwebt/schweben in Lebensgefahr"
    if re.search(r'(?:schwebt|schweben)\s+in\s+lebensgefahr', t):
        if count == 0:
            count = 1

    # Generic "lebensgefähr" if nothing else matched (covers both lebensgefährlich and lebensgefahr)
    if count == 0 and ('lebensgefähr' in t or 'lebensgefahr' in t):
        count = 1

    return count


def extract_wounded(text):
    """Extract number of wounded (excluding killed and life-threatening)."""
    t = normalize_text(text).lower()
    wounded = 0

    # Use global NUM_RE and VICTIM_NOUNS
    num_pat = NUM_RE.lower()
    victim_pat = VICTIM_NOUNS.lower() if hasattr(VICTIM_NOUNS, 'lower') else VICTIM_NOUNS

    # Direct wound patterns - ORDER MATTERS (more specific first)
    patterns = [
        # "X der Y Noun werden verletzt" (e.g., "Drei der 23 Asylbewerber") - MUST be first
        num_pat + r'\s+der\s+\d+\s+\w+\s+(?:werden|wurden)\s+(?:dabei\s+)?(?:zum\s+teil\s+)?(?:schwer\s+|leicht\s+)?verletzt',
        # "X weitere Menschen werden verletzt"
        num_pat + r'\s+weitere\s+' + victim_pat + r'\s+(?:werden|wurden)\s+verletzt',
        # "X Personen/Noun werden verletzt"
        num_pat + r'\s+(?:weitere\s+)?' + victim_pat + r'\s+(?:werden|wurden|wird)\s+(?:dabei\s+)?(?:zum\s+teil\s+)?(?:schwer\s+|leicht\s+|erheblich\s+)?verletzt',
        # "X werden verletzt" (number + werden)
        num_pat + r'\s+(?:davon|von\s+ihnen)\s+(?:werden\s+)?(?:schwer\s+|leicht\s+)?verletzt',
        # "X Verletzte"
        num_pat + r'\s+(?:zum\s+teil\s+(?:schwer\s+)?)?verletzte',
        # "werden X Menschen/Personen verletzt"
        r'(?:werden|wurden)\s+' + num_pat + r'\s+(?:\w+\s+){0,2}verletzt',
    ]

    for pattern in patterns:
        m = re.search(pattern, t)
        if m:
            for g in m.groups():
                if g:
                    n = parse_german_number(g)
                    if n and n > wounded:
                        wounded = n
            break  # First matching pattern wins (more specific patterns listed first)

    # Simple "wird/werden verletzt" (implies at least 1)
    if wounded == 0 and re.search(r'(?:wird|werden|wurde|wurden)\s+(?:dabei\s+)?(?:schwer\s+|leicht\s+|erheblich\s+)?verletzt', t):
        wounded = 1

    # "muß ins Krankenhaus" / "ambulant behandelt"
    if wounded == 0 and re.search(r'(?:muß|müssen|muss)\s+.{0,30}(?:ins?\s+krankenhaus|ambulant\s+behandelt|stationär\s+behandelt)', t):
        wounded = 1

    # "zusammengeschlagen" (implies injury)
    if wounded == 0 and re.search(r'(?:krankenhausreif\s+)?zusammengeschlagen', t):
        wounded = 1

    # "niedergestochen"
    if wounded == 0 and 'niedergestochen' in t:
        wounded = 1

    # "Rauchvergiftungen" with number
    m = re.search(num_pat + r'\s+.{0,20}rauchvergiftung', t)
    if m:
        n = parse_german_number(m.group(1))
        if n and n > wounded:
            wounded = n

    # "Splitterverletzungen" with number
    m = re.search(num_pat + r'\s+.{0,20}(?:splitter|stich|schnitt)verletzung', t)
    if m:
        n = parse_german_number(m.group(1))
        if n and n > wounded:
            wounded = n

    return wounded


def extract_location(text):
    """Extract location (city/region) from incident description."""
    # Words that look like locations but aren't
    NON_LOCATIONS = {
        'In', 'Im', 'Auf', 'Bei', 'Der', 'Die', 'Das', 'Den', 'Dem', 'Ein',
        'Eine', 'Einem', 'Einen', 'Einer', 'Nach', 'Vor', 'Von', 'Zum',
        'Zur', 'Etwa', 'Rund', 'Mehrere', 'Zwei', 'Drei', 'Vier', 'Fünf',
        'Sechs', 'Sieben', 'Acht', 'Neun', 'Zehn', 'Bereits', 'Erneut',
        'Insgesamt', 'Dabei', 'Laut', 'Seit', 'Gegen', 'Zwischen',
        'Deutschland', 'Teil', 'Toter', 'Tote', 'Anfang', 'Mitte', 'Ende',
        'Bundesrepublik', 'Rechtsradikale', 'Skinheads', 'Neonazis',
        'Asylbewerberheim', 'Asylbewerberunterkunft', 'Flüchtlingsheim',
        'Flüchtlingslager', 'Wohnheim', 'Unterkunft', 'Ausländerwohnheim',
        'Aussiedlerheim', 'Münchner', 'Berliner', 'Hamburger',
    }

    location = ""

    # First try: "City/State" pattern (most precise)
    m2 = re.search(
        r'([A-ZÄÖÜ][a-zäöüß]+(?:-[A-ZÄÖÜ]?[a-zäöüß]+)*)/('
        + '|'.join(re.escape(s) for s in STATES) + ')',
        text
    )
    if m2:
        return f"{m2.group(1)}/{m2.group(2)}"

    # Second try: "in City bei City" or "in City"
    for m in re.finditer(
        r'[Ii]n\s+([A-ZÄÖÜ][a-zäöüß]+(?:[-][A-ZÄÖÜ][a-zäöüß]+)*'
        r'(?:\s+bei\s+[A-ZÄÖÜ][a-zäöüß]+(?:[-][A-ZÄÖÜ][a-zäöüß]+)*)?)',
        text
    ):
        candidate = m.group(1)
        first_word = candidate.split()[0].split('-')[0]
        if first_word not in NON_LOCATIONS:
            location = candidate
            break

    # Third try: "Stadtteil X" or "Kreis X"
    if not location:
        m3 = re.search(r'(?:Stadtteil|Kreis|Landkreis|Bezirk)\s+([A-ZÄÖÜ][a-zäöüß]+(?:-[A-ZÄÖÜ]?[a-zäöüß]+)*)', text)
        if m3:
            location = m3.group(1)

    return location.strip()


def split_entries_1991_92(text):
    """Split the 1991-92 text into individual entries with metadata."""
    entries = []
    current_year = None
    current_month = None
    current_date_str = None

    # Find year sections
    # 1991 starts after introductory text
    year_1991_start = text.find('\n1991\n')
    if year_1991_start < 0:
        year_1991_start = text.find('1991 \n')
    year_1992_start = text.find('\n1992\n', year_1991_start + 10 if year_1991_start > 0 else 0)
    if year_1992_start < 0:
        # Try alternate markers
        idx = text.find('1992', 70000)
        if idx > 0:
            year_1992_start = idx

    # Antisemitic section - stop before this
    anti_start = text.find('ANTISEMITISCHE ANGRIFFE')
    if anti_start < 0:
        anti_start = len(text)

    # Process text from 1991 start to antisemitic section
    work_text = text[year_1991_start:anti_start] if year_1991_start > 0 else text[:anti_start]

    lines = work_text.split('\n')

    current_entry_lines = []

    for line in lines:
        stripped = line.strip()

        # Skip empty lines and page headers/footers
        if not stripped:
            continue
        if stripped in ('µ', '-', '»Jeder ist uns der Nächste«', '„Jeder ist uns der Kächste«'):
            continue
        if re.match(r'^\d{1,2}\s*$', stripped):  # page numbers
            continue
        if stripped.startswith('(Foto:'):
            continue

        # Year markers
        if stripped == '1991':
            current_year = 1991
            continue
        if stripped == '1992':
            current_year = 1992
            continue

        # Month headers
        upper = stripped.upper()
        if upper in MONTHS:
            current_month = MONTHS[upper]
            continue

        # Date lines
        date_match = DATE_PATTERN.match(stripped)
        if date_match:
            # Save previous entry
            if current_entry_lines:
                entry_text = ' '.join(current_entry_lines)
                entries.append({
                    'year': current_year,
                    'month': current_month,
                    'date_str': current_date_str,
                    'text': entry_text
                })
                current_entry_lines = []
            current_date_str = stripped
            continue

        # Approximate date lines
        approx_match = APPROX_DATE.match(stripped)
        if approx_match and len(stripped) < 40 and not stripped.startswith('o ') and not stripped.startswith('• '):
            if current_entry_lines:
                entry_text = ' '.join(current_entry_lines)
                entries.append({
                    'year': current_year,
                    'month': current_month,
                    'date_str': current_date_str,
                    'text': entry_text
                })
                current_entry_lines = []
            current_date_str = stripped
            continue

        # Entry markers: "o " at start of line
        if stripped.startswith('o ') or stripped.startswith('oln ') or stripped.startswith('o\xa0'):
            # Save previous entry
            if current_entry_lines:
                entry_text = ' '.join(current_entry_lines)
                entries.append({
                    'year': current_year,
                    'month': current_month,
                    'date_str': current_date_str,
                    'text': entry_text
                })
            current_entry_lines = [stripped[2:].strip() if stripped.startswith('o ') else stripped[3:].strip()]
            continue

        # Continuation of current entry
        if current_entry_lines:
            current_entry_lines.append(stripped)

    # Don't forget last entry
    if current_entry_lines:
        entry_text = ' '.join(current_entry_lines)
        entries.append({
            'year': current_year,
            'month': current_month,
            'date_str': current_date_str,
            'text': entry_text
        })

    return entries


def split_entries_1993(text):
    """Split the 1993 OCR text into individual entries."""
    entries = []
    current_month = None
    current_date_str = None
    current_entry_lines = []
    current_year = 1993

    # Stop before antisemitic section
    for marker in ['Antisemitische Angriffe', 'ANTISEMITISCHE ANGRIFFE',
                    'antisemitische Angriffe', 'Antisemitische angriffe']:
        idx = text.find(marker)
        if idx > 0:
            text = text[:idx]
            break

    lines = text.split('\n')

    # Find where actual entries start (after stats section)
    start_idx = 0
    for i, line in enumerate(lines):
        if 'JANUAR' in line.upper() and i > 5:
            start_idx = i
            break

    for line in lines[start_idx:]:
        stripped = line.strip()

        if not stripped:
            continue
        if stripped in ('»Jeder ist uns der Nächste«', '»jeder ist uns der Nächste«',
                       '"Jeder ist uns der Nächste"', '«Jeder ist uns der Nächste»'):
            continue
        if re.match(r'^\d{1,3}\s*$', stripped):
            continue
        # Skip "--- PAGE BREAK ---"
        if 'PAGE BREAK' in stripped:
            continue

        upper = stripped.upper().strip()
        if upper in MONTHS:
            current_month = MONTHS[upper]
            continue

        # Date lines
        date_match = DATE_PATTERN.match(stripped)
        if date_match:
            if current_entry_lines:
                entry_text = ' '.join(current_entry_lines)
                entries.append({
                    'year': current_year,
                    'month': current_month,
                    'date_str': current_date_str,
                    'text': entry_text
                })
                current_entry_lines = []
            current_date_str = stripped
            continue

        # Approximate dates
        approx_match = APPROX_DATE.match(stripped)
        if approx_match and len(stripped) < 40 and not stripped.startswith('•') and not stripped.startswith('*'):
            if current_entry_lines:
                entry_text = ' '.join(current_entry_lines)
                entries.append({
                    'year': current_year,
                    'month': current_month,
                    'date_str': current_date_str,
                    'text': entry_text
                })
                current_entry_lines = []
            current_date_str = stripped
            continue

        # Entry markers: "• ", "* ", "e ", "« ", "® ", "+ " (OCR variations of bullet)
        is_bullet = False
        marker_len = 2
        for prefix in ['• ', '* ', '« ', '® ', '+ ', 'e ']:
            if stripped.startswith(prefix):
                # "e " needs extra check - must look like start of entry, not just "ein..."
                if prefix == 'e ' and len(stripped) < 15:
                    continue
                if prefix == 'e ' and stripped[2:3].islower() and not stripped[2:].startswith('In ') and not stripped[2:].startswith('Bei ') and not stripped[2:].startswith('Im ') and not stripped[2:].startswith('Auf ') and not stripped[2:].startswith('Brand') and not stripped[2:].startswith('Das ') and not stripped[2:].startswith('Die ') and not stripped[2:].startswith('Der ') and not stripped[2:].startswith('Ein') and not stripped[2:].startswith('Etwa') and not stripped[2:].startswith('Nach'):
                    continue
                is_bullet = True
                marker_len = len(prefix)
                break

        if is_bullet:
            if current_entry_lines:
                entry_text = ' '.join(current_entry_lines)
                entries.append({
                    'year': current_year,
                    'month': current_month,
                    'date_str': current_date_str,
                    'text': entry_text
                })
            current_entry_lines = [stripped[marker_len:].strip()]
            continue

        # Also handle "o " marker (OCR might produce this)
        if stripped.startswith('o ') and len(stripped) > 5:
            if current_entry_lines:
                entry_text = ' '.join(current_entry_lines)
                entries.append({
                    'year': current_year,
                    'month': current_month,
                    'date_str': current_date_str,
                    'text': entry_text
                })
            current_entry_lines = [stripped[2:].strip()]
            continue

        if current_entry_lines:
            current_entry_lines.append(stripped)

    if current_entry_lines:
        entry_text = ' '.join(current_entry_lines)
        entries.append({
            'year': current_year,
            'month': current_month,
            'date_str': current_date_str,
            'text': entry_text
        })

    return entries


def parse_date(date_str, year, month):
    """Parse a date string into YYYY-MM-DD format."""
    if not date_str or not year:
        return f"{year or ''}--"

    # Try to find day.month pattern
    m = SIMPLE_DATE.search(date_str)
    if m:
        day = int(m.group(1))
        mon = int(m.group(2)) if m.group(2) else month
        if mon and year:
            return f"{year}-{mon:02d}-{day:02d}"

    # Approximate dates
    approx = APPROX_DATE.match(date_str)
    if approx:
        period = approx.group(1)
        mon_name = approx.group(2)
        if mon_name:
            mon = MONTHS.get(mon_name.upper(), month)
        else:
            mon = month
        if period.lower() == 'anfang':
            day = 1
        elif period.lower() == 'mitte':
            day = 15
        elif period.lower() == 'ende':
            day = 28
        elif period.lower() == 'frühjahr':
            mon = mon or 4
            day = 15
        elif period.lower() == 'herbst':
            mon = mon or 10
            day = 15
        elif period.lower() == 'sommer':
            mon = mon or 7
            day = 15
        elif period.lower() == 'winter':
            mon = mon or 1
            day = 15
        else:
            day = 1
        if mon and year:
            return f"{year}-{mon:02d}-{day:02d}"

    if month and year:
        return f"{year}-{month:02d}-00"
    return f"{year or ''}--"


def process_entries(raw_entries):
    """Process raw entries into structured records."""
    records = []
    for entry in raw_entries:
        text = entry['text'].strip()
        if len(text) < 10:
            continue

        text_lower = text.lower()

        # Detect aggregate statistics entries (report numbers for a period, not individual incidents)
        is_aggregate_stats = False
        # Strong indicators of aggregate reports
        stats_sources = [
            'bundeskriminalamt', 'verfassungsschutz', 'innenminister',
            'landeskriminalamt', 'pressemitteilung', 'mitteilung des',
            'nach angaben des', 'jahresbericht', 'bundesarbeitsgemeinschaft',
            'bundesamt für', 'nach auskunft',
        ]
        stats_content = [
            'straftaten', 'gewalttaten', 'delikte', 'übergriffe registriert',
            'brandanschläge,', 'körperverletzung',  # listing types of crimes
        ]
        has_stats_source = any(kw in text_lower for kw in stats_sources)
        has_stats_content = any(kw in text_lower for kw in stats_content)
        has_large_numbers = bool(re.search(r'\d{3,}', text_lower))

        if has_stats_source and has_stats_content:
            is_aggregate_stats = True
        if has_stats_source and has_large_numbers:
            is_aggregate_stats = True
        # Any entry mentioning "registriert" with 3+ digit numbers
        if 'registriert' in text_lower and has_large_numbers:
            is_aggregate_stats = True
        # Entries that are clearly court verdicts (not direct incidents) - still extract casualties
        # since they may reference what happened

        date = parse_date(entry['date_str'], entry['year'], entry['month'])
        location = extract_location(text)

        # For aggregate stats entries, don't extract individual casualty counts
        if is_aggregate_stats:
            killed = 0
            life_threat = 0
            wounded = 0
        else:
            killed = extract_killed(text)
            life_threat = extract_life_threatening(text)
            wounded = extract_wounded(text)

        records.append({
            'date': date,
            'location': location,
            'description': text,
            'n_killed': killed,
            'n_wounded': wounded,
            'n_life_threateningly_wounded': life_threat,
        })

    return records


def main():
    base_dir = 'Literature/Xenophobic crime/'

    # --- 1991-92 ---
    path_91_92 = glob.glob(base_dir + 'Jeder*texterkennung.txt')[0]
    with open(path_91_92, 'r', encoding='utf-8') as f:
        text_91_92 = f.read()

    print(f"Parsing 1991-92 text ({len(text_91_92)} chars)...")
    entries_91_92 = split_entries_1991_92(text_91_92)
    print(f"  Found {len(entries_91_92)} raw entries for 1991-92")
    records_91_92 = process_entries(entries_91_92)
    print(f"  Processed to {len(records_91_92)} incident records")

    # --- 1993 ---
    path_93_candidates = glob.glob(base_dir + 'Jeder*1993.txt')
    records_93 = []
    if path_93_candidates:
        path_93 = path_93_candidates[0]
        with open(path_93, 'r', encoding='utf-8') as f:
            text_93 = f.read()
        if len(text_93) > 200:
            print(f"\nParsing 1993 text ({len(text_93)} chars)...")
            entries_93 = split_entries_1993(text_93)
            print(f"  Found {len(entries_93)} raw entries for 1993")
            records_93 = process_entries(entries_93)
            print(f"  Processed to {len(records_93)} incident records")
        else:
            print("\n1993 text too short - skipping")

    # --- Combine and write CSV ---
    all_records = records_91_92 + records_93
    all_records.sort(key=lambda r: r['date'])

    # --- Apply manual corrections from JSON ---
    corrections_path = base_dir + 'manual_corrections.json'
    import json, os
    if os.path.exists(corrections_path):
        with open(corrections_path, 'r', encoding='utf-8') as f:
            corrections = json.load(f)
        n_applied = 0
        for rec in all_records:
            key = rec['date'] + '|' + rec['description'][:60]
            if key in corrections:
                corr = corrections[key]
                if rec['location'] != corr['location']:
                    rec['location'] = corr['location']
                    n_applied += 1
                rec['n_killed'] = int(corr['n_killed']) if corr['n_killed'] else 0
                rec['n_wounded'] = int(corr['n_wounded']) if corr['n_wounded'] else 0
                rec['n_life_threateningly_wounded'] = int(corr['n_life_threateningly_wounded']) if corr['n_life_threateningly_wounded'] else 0
        print(f"\nApplied {n_applied} manual location corrections from {corrections_path}")

    # --- Hardcoded fixes for entries that need splitting or special handling ---
    # Split merged Borken/Frankfurt entry: originally parsed as one entry
    # Borken/Schwalm-Eder: K=0 W=5, Frankfurt/Main: K=1 W=0
    for i, rec in enumerate(all_records):
        if 'Asyibewerberheim in Bor' in rec['description'][:60] or \
           ('Borken' in rec['description'][:80] and 'Frank' in rec['description'] and 'Schwalm' in rec['description']):
            rec['n_killed'] = 0
            rec['n_wounded'] = 5
            rec['n_life_threateningly_wounded'] = 0
            rec['location'] = 'Borken/Schwalm-Eder-Kreis'
            frankfurt_rec = {
                'date': rec['date'],
                'location': 'Frankfurt/Main',
                'description': 'In Frankfurt/Main wird ein 53jähriger Obdachloser von zwei Skinheads zusammengeschlagen. Er stirbt wenige Tage später an den Folgen der Mißhandlung.',
                'n_killed': 1,
                'n_wounded': 0,
                'n_life_threateningly_wounded': 0,
            }
            all_records.insert(i + 1, frankfurt_rec)
            print("  Split Borken/Frankfurt entry")
            break

    out_path = base_dir + 'incidents_1991_1993.csv'
    with open(out_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'date', 'location', 'description',
            'n_killed', 'n_wounded', 'n_life_threateningly_wounded'
        ])
        writer.writeheader()
        writer.writerows(all_records)

    print(f"\n=== SUMMARY ===")
    print(f"Total incidents: {len(all_records)}")
    print(f"  1991: {sum(1 for r in all_records if r['date'].startswith('1991'))}")
    print(f"  1992: {sum(1 for r in all_records if r['date'].startswith('1992'))}")
    print(f"  1993: {sum(1 for r in all_records if r['date'].startswith('1993'))}")
    print(f"Total killed: {sum(r['n_killed'] for r in all_records)}")
    print(f"Total wounded: {sum(r['n_wounded'] for r in all_records)}")
    print(f"Total life-threateningly wounded: {sum(r['n_life_threateningly_wounded'] for r in all_records)}")
    print(f"\nCSV written to: {out_path}")


if __name__ == '__main__':
    main()
