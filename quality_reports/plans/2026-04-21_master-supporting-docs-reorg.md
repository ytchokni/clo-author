# Reorganize `master_supporting_docs/`

**Status:** COMPLETED
**Date:** 2026-04-21
**Owner:** ytchokni

## Goal

Convert the current three-way split (`papers/`, `supporting_papers/`, `supporting_slides/`) into a flat topic-based layout directly under `master_supporting_docs/`. Deduplicate, co-locate markdowns with their PDFs, rename cryptic PDFs, and move non-reference content (code, raw data) out of the docs tree.

## Target structure

```
master_supporting_docs/
├── identity-and-diversity/
├── migration-and-integration/
│   └── migrant-orgs-germany/
│       └── sports-clubs/
├── hate-crimes-and-persecution/
├── methods-identification/
├── methods-synthetic-control/
├── writing-guides/
├── paper-reviews/
├── slides/                 (.gitkeep)
└── _to-triage/              files that cannot be confidently classified
```

Outside `master_supporting_docs/` (relocated):
- `scripts/python/xenophobic-crime/` — Python classifiers and parsers
- `data/raw/xenophobic-crime/` — CSVs, JSONL inputs, `openai_output/`

## Filename rules

- Keep the `Author (Year) Title.pdf` convention (spaces, parens preserved).
- Directory names: kebab-case, no spaces.
- Paired markdown uses identical base name (`.md` next to `.pdf`).
- Cryptic PDFs renamed by reading first page/metadata. Unidentifiable files go to `_to-triage/`.

## File mapping

### identity-and-diversity/
- Akerlof Kranton (2000) Economics and Identity.pdf
- Alesina La Ferrara (2000) Participation in Heterogeneous Communities (+md)
- Alesina La Ferrara (2002) Who Trusts Others (+md)
- Algan Cahuc (2010) Inherited Trust and Growth (+md)
- Algan Hemet Laitin (2016) Social Effects of Ethnic Diversity at the Local Level (+md)
- Bazzi et al (2019) Unity in Diversity (+md)
- Bisin Verdier (2000) Beyond the Melting Pot (+md)
- Eifert Miguel Posner (2010) Political Competition and Ethnic Identification in Africa (+md)
- Putnam (2007) E Pluribus Unum (+md)
- Shayo_Zussmann.pdf → rename after reading

### migration-and-integration/
- Abramitzky Boustan Eriksson (2020) Do Immigrants Assimilate More Slowly Today (+md)
- Choi (2026) Does $1 matter?.pdf
- Damm (2009) Ethnic Enclaves and Immigrant Labor Market Outcomes (+md)
- Fouka (2020) Backlash Language Prohibition in US Schools after WWI (+md)
- Tabellini (2020) Gifts of the Immigrants Woes of the Natives (+md)

#### migration-and-integration/migrant-orgs-germany/ (preserve intact)
- 34184_Vermeulen_F.pdf → rename after reading
- IMIS (2015) Teilhabe in der Migrationsgesellschaft.pdf
- Sauer Halm (2005) ... (+md +_images/)
- Schultze Thränhardt (2013) ...
- Sezgin (2011) Turkish Migrants Organizations and Remittances (+md)
- Thränhardt (1989) Patterns of Organization among Different Ethnic Minorities.pdf
- ZiviZ (2012, 2017, 2023) ...
- synthesis.md
- sports-clubs/ (all 9 PDFs preserved as-is)

### hate-crimes-and-persecution/
- Abdelgadir Fouka (2025) Hate Crimes and Identity of Young Muslims in Europe (+md)
- Adena et al (2015) Radio and the Rise of the Nazis (+md)
- Brandanschlag in Solingen bpb.md (news summary)
- Entorf Lange (2023) Refugees welcome (+md)
- Glaeser (2005) Political Economy of Hatred (+md)
- Grosfeld Sakalli Zhuravskaya (2020) Middleman Minorities and Ethnic Violence (+md)
- Jaschke 2022 Scared Straight (+md) → normalize name to `Jaschke (2022) Scared Straight`
- Satyanath Voigtlander Voth (2017) Bowling for Fascism (+md)
- Voigtlander Voth (2012) Persecution Perpetuated (+md)
- From `papers/Xenophobic crime/orig/`:
  - Jeder ist sich selbs der Nächste 1991-92.pdf (+md)
  - Jeder ist sich selbs der Nächste 1993.pdf (+md)
  - Jeder ist sich selbs der Nächste III_texterkennung.pdf
  - Krueger Pischke (1997) Statistical Analysis of Crime against Foreigners.pdf
  - dp11781.pdf → rename

### methods-identification/
- From `supporting_papers/Identification/`:
  - 73-4-1009.pdf → rename
  - dp12114.pdf → rename
  - medicaid_mortality.pdf → rename
  - w32622.pdf → rename

### methods-synthetic-control/
- 2006-the-economic-costs-of-conflict-a-case-study-of-the-basque-country.pdf → `Abadie Gardeazabal (2003) Economic Costs of Conflict.pdf` (verify after reading)
- Abadie Diamond Hainmueller (2010) Synthetic Control Methods (+md)
- Akhundjanov (2026) Revisiting the impact of the Indian Ocean tsunami.pdf
- arkhangelsky-et-al-2021-synthetic-difference-in-differences.pdf → `Arkhangelsky et al (2021) Synthetic Difference in Differences.pdf` (+md from `md/`)

### writing-guides/
- BellemareHowToPaperSeptember2020.pdf → `Bellemare (2020) How to Write Applied Papers.pdf`
- how_to_write.md (single copy; both originals are identical)
- writing_tips.md (single copy)

### paper-reviews/
- Emerieau.pdf + Emerieau Intro.pdf → rename after reading
- Grosjean.pdf + Grosjean Intro.pdf → rename after reading
- ajps12829-sup-0001-suppmat.pdf → rename
- qjac037_online_appendix.pdf → rename
- dp12635.pdf → rename (may instead belong in methods or a topic folder depending on content)

### _to-triage/
- econ_segregation.pdf (topic unclear from name)
- `papers/md/1-s2.0-S0166046223000480-main.md` (will match with PDF after identifying)
- Any PDFs whose content can't be identified from first page

## Duplicate / dissolved content

- `papers/Paper writing/` + `supporting_papers/Paper writing/` — identical pairs, keep one copy each in `writing-guides/`.
- `papers/md/` — dissolve; each `.md` co-located with matching PDF or dropped if duplicate of MD already beside the PDF at top level.
- `supporting_papers/how_to_write.md` — identical to the one in `Paper writing/`, drop.

## Relocation outside `master_supporting_docs/`

From `papers/Xenophobic crime/`:
- **To `scripts/python/xenophobic-crime/`**: `build_attack_datasets.py`, `classify_incidents.py`, `extract_attacks.py`, `parse_incidents.py`
- **To `data/raw/xenophobic-crime/`**: `incidents.csv`, `incidents_classified.csv`, `incidents_classified_claude.csv`, `incidents_classified_openai.csv`, `incidents_classified_xen.csv`, `classify_batch_input.jsonl`, `openai_output/batch_v1.jsonl`
- The top-level `Xenophobic crime/` directory disappears.

## Execution order

1. Create target directory skeleton.
2. Read cryptic PDFs' first page to determine canonical names (best effort). Log mapping.
3. Move and rename PDFs + paired MDs in one pass per topic.
4. Dissolve `papers/md/` — each MD co-located or dropped (diff against top-level duplicate).
5. Dedupe `Paper writing/` into `writing-guides/`.
6. Relocate code and data out of `master_supporting_docs/`. Create `scripts/python/` and `data/raw/` parents if missing.
7. Remove empty `papers/`, `supporting_papers/`, and sub-directories.
8. Clean up `.DS_Store` files encountered along the way.
9. Verify: `git status`, spot-check each topic folder, confirm nothing lost (count files pre/post).
10. Commit with clear message.

## Verification

- [ ] No files lost: `find master_supporting_docs/ -type f | wc -l` before vs after (modulo the code+data moved out).
- [ ] No duplicate MDs remain.
- [ ] All top-level folders exist, all expected files are inside.
- [ ] `_to-triage/` contents listed for user decision.
- [ ] Cryptic-rename mapping written to this file's appendix.
- [ ] `git status` shows coherent moves (Git should track renames).

## Deviations from original plan

- `paper-reviews/` renamed to `exemplar-intros/` — the "Intro" PDFs turned out to be intro excerpts of the main papers (writing-craft exemplars), not paper reviews. Main papers (Emeriau, Grosjean) relocated to their substantive topic folders (migration-and-integration, hate-crimes-and-persecution).
- Jaschke filename normalised: `Jaschke 2022 Scared Straight` → `Jaschke (2022) Scared Straight` (matches other files).
- German typo `Jeder ist sich selbs` (missing 't') corrected to `Jeder ist sich selbst`.
- `1-s2.0-S0166046223000480-main.md` in the old `md/` folder is a near-duplicate of the Entorf-Lange (2023) MD that already exists at top level — 2-line diff, likely formatting. Moved to `_to-triage/` for user to confirm before dropping.

## Appendix — cryptic-file rename log

| Original | Renamed to | Destination |
|---|---|---|
| `73-4-1009.pdf` | `Lalive van Ours Zweimuller (2006) How Changes in Financial Incentives Affect the Duration of Unemployment.pdf` | methods-identification/ |
| `dp12114.pdf` | `Williams Liccardo Pacula Smart (2019) De Facto or De Jure Ethnic Differences in Quit Responses to Legal Protections of Medical Marijuana Dispensaries.pdf` | methods-identification/ |
| `medicaid_mortality.pdf` | `Miller Johnson Wherry (2021) Medicaid and Mortality.pdf` | methods-identification/ |
| `w32622.pdf` | `Flynn Glennon Murciano-Goroff Xiao (2024) Building a Wall Around Science.pdf` | methods-identification/ |
| `dp11781.pdf` | `Steinhardt (2018) The Impact of Xenophobic Violence on the Integration of Immigrants.pdf` | hate-crimes-and-persecution/ |
| `dp12635.pdf` | `Brodeur Wright (2019) Terrorism Immigration and Asylum Approval.pdf` | migration-and-integration/ |
| `ajps12829-sup-0001-suppmat.pdf` | `Emeriau (2024) Victim or Threat [Supplement].pdf` | migration-and-integration/ |
| `Emerieau.pdf` | `Emeriau (2024) Victim or Threat Shipwrecks Terrorist Attacks and Asylum Decisions in France.pdf` | migration-and-integration/ |
| `Emerieau Intro.pdf` | `Emeriau (2024) Victim or Threat [Intro excerpt].pdf` | exemplar-intros/ |
| `Grosjean.pdf` | `Grosjean Masera Yousaf (2023) Inflammatory Political Campaigns and Racial Bias in Policing.pdf` | hate-crimes-and-persecution/ |
| `Grosjean Intro.pdf` | `Grosjean Masera Yousaf (2023) Inflammatory Political Campaigns and Racial Bias in Policing [Intro excerpt].pdf` | exemplar-intros/ |
| `qjac037_online_appendix.pdf` | `Grosjean Masera Yousaf (2023) Inflammatory Political Campaigns and Racial Bias in Policing [Online Appendix].pdf` | hate-crimes-and-persecution/ |
| `Shayo_Zussmann.pdf` | `Shayo Zussman (2011) Judicial Ingroup Bias in the Shadow of Terrorism.pdf` | identity-and-diversity/ |
| `2006-the-economic-costs-of-conflict-a-case-study-of-the-basque-country.pdf` | `Abadie Gardeazabal (2003) The Economic Costs of Conflict.pdf` | methods-synthetic-control/ |
| `arkhangelsky-et-al-2021-synthetic-difference-in-differences.pdf` (+md) | `Arkhangelsky et al (2021) Synthetic Difference in Differences.pdf` (+md) | methods-synthetic-control/ |
| `econ_segregation.pdf` | `Campion Wiedemann (2025) Economic Segregation Political Participation and Social Capital.pdf` | identity-and-diversity/ |
| `34184_Vermeulen_F.pdf` | `Vermeulen (2005) The Immigrant Organising Process.pdf` | migration-and-integration/migrant-orgs-germany/ |
| `BellemareHowToPaperSeptember2020.pdf` | `Bellemare (2020) How to Write Applied Papers.pdf` | writing-guides/ |
| `jeder_ist_uns_der_nächste_1991_1992.md` | `Jeder ist sich selbst der Nächste 1991-92.md` | hate-crimes-and-persecution/ |
| `jeder_ist_uns_der_nächste_1993.md` | `Jeder ist sich selbst der Nächste 1993.md` | hate-crimes-and-persecution/ |

## Verification result

- Pre-reorg file count: 111 (excluding .DS_Store and .gitkeep)
- Post-reorg: 97 files in `master_supporting_docs/` + 11 relocated to scripts/data = 108
- Discrepancy of 3 accounted for by deduplication: `how_to_write.md` existed in 3 places (→ 1), `writing_tips.md` existed in 2 places (→ 1). Total: -3.
- No other files missing. No files added beyond the rename targets.

## Per-topic file counts

| Folder | Files |
|---|---|
| identity-and-diversity | 20 |
| migration-and-integration | 35 (incl. migrant-orgs-germany/ + sports-clubs/) |
| hate-crimes-and-persecution | 26 |
| methods-identification | 4 |
| methods-synthetic-control | 6 |
| writing-guides | 3 |
| exemplar-intros | 2 |
| slides | 0 (.gitkeep only) |
| _to-triage | 1 |

