# Citation census: tenders name their own ancestors

Researcher: citation-census. Measured 28 Nov 2026 on the local TED mirror and Viran's dataset. Scripts: `hackathon/signals/proof/citation-census/`. Outputs: `/bulk2/runs/prompthack-viran/work/citation-census/` (`ranked.md`, `hits.parquet`, `out2/hits.csv`).

## Verdict

PARTIAL. The census works and is reproducible: explicit regex rules over 811,955 TED calls (Jan 2025 to Oct 2026) and Viran's 55,393 tender documents, about 10 minutes on 4 cores. Only 1.9% of TED calls (2.6% of medical and lab calls) cite an earlier dated document in the notice text. The clean NEW source types are environmental decisions, building permits and design approvals. They are mostly works, not instruments. 2 cases checked online today.

## Rule

1. **Discovery (the playbook).** Scan each tender for a reference phrase (`rules.py`, 16 source types, about 20 languages), then look for a date or reference number in the next 140 characters. When a source type appears in many tenders of one country with a median lead of 30 days or more, find the public register that issues those documents. That register becomes a candidate watchlist.
2. **Signals found this way.**
   - Poland: an environmental decision (GDOŚ/RDOŚ, published on gov.pl) or a building permit for a public investor is followed by the works or design-and-build tender. Median 1,108 days for environmental decisions, 596 days for permits.
   - Germany: a Planfeststellungsbeschluss or Baugenehmigung is followed by the planning or works tender. Median 900 days and 267 days.
   - Italy: a "decisione/determina a contrarre" comes a median 11 days before the call. Short lead.

Whom to contact: the investor named in the decision, usually its investment or technical department. For hospitals, that is the technical director or clinical engineering. The decision names the project and the investor.

## Sources (exact)

- Tender side: local TED mirror `/bulk2/runs/prompthack-viran/ted/text/YYYY-MM/monthly-YYYY-MM.jsonl` (built from `https://ted.europa.eu/packages/monthly/YYYY-MM`), all free-text fields. Metadata comes from `/bulk2/runs/prompthack-viran/ted/notices`. Notice URL: `https://ted.europa.eu/en/notice/-/detail/<pub_number>`. Date = TED publication date.
- Viran documents: `/bulk2/runs/prompthack-viran/hf/documents.parquet` joined to the first competition notice of the procedure in `notices.parquet`. Date = `published_at`.
- Cited-document side: the date written in the tender text. Two were checked against the issuer's own page (cases 1 and 2). All others are "not checked".

## Measured numbers

- TED competition notices scanned: 811,955 (2025-01 to 2026-10; Nov 2026 left out because it is in daily files). Medical/lab (CPV 33 or 38): 110,353.
- Notices or tenders with at least one hit: 16,282. TED calls citing an upstream document with a date or number: 15,282 (1.9%); medical/lab: 2,862 (2.6%).
- **Lead of 30 days or more: 11,362 notices or tenders** across all types. NEW types: 4,100 (2,920 of them the noisy `authority_decree`). Cleaner NEW types (permit, environmental, design, feasibility, technical, HTA): **689**. NEW types in medical/lab CPV: 306.
- Precision, eyeball sample of 7 hits per type (not a rigorous estimate). A hit counts as real when it is an upstream document about this project:
  - building_permit: 7 of 7;
  - environmental_decision: 6 of 7;
  - design_approval: 4 of 7;
  - feasibility: 4 of 7, but internal documents;
  - decision_to_procure: 3 of 7, the rest deadline extensions and internal orders;
  - technical_assessment: 3 of 7;
  - authority_decree: 2 of 7; most are legal or delegation decrees, such as the French "arrêté du 22 mars 2019" and Spanish delegation resolutions.
  - Main noise sources: reference-period dates in qualification criteria ("nach dem 01.01.2019"), legal decrees, deadline changes.

### Ranked table, all countries (status: measured = in proof/*.md or measured.md; known = Viran or competitors have it; new = not measured)

| source type | status | notices+tenders | TED notices | doc tenders | with date | median lead (d) | lead>=30d | med/lab | countries |
|---|---|---|---|---|---|---|---|---|---|
| funding_agreement | known | 3430 | 3377 | 53 | 2067 | 368 | 2044 | 1035 | 20 |
| authority_decree | new | 3300 | 2973 | 327 | 3075 | 1910 | 2920 | 290 | 12 |
| governing_body_resolution | known | 3187 | 2706 | 481 | 2587 | 874 | 2388 | 472 | 19 |
| project_code | measured | 3025 | 2851 | 174 | 1779 | 492 | 1723 | 1171 | 21 |
| decision_to_procure | new | 938 | 834 | 104 | 869 | 49 | 523 | 141 | 9 |
| prior_contract | known | 825 | 723 | 102 | 595 | 344 | 565 | 281 | 20 |
| court_or_review | measured | 694 | 673 | 21 | 671 | 1897 | 664 | 56 | 5 |
| design_approval | new | 590 | 561 | 29 | 164 | 189 | 138 | 48 | 10 |
| building_permit | new | 373 | 363 | 10 | 308 | 333 | 297 | 7 | 11 |
| procurement_plan | measured | 354 | 336 | 18 | 249 | 43 | 161 | 103 | 3 |
| market_consultation | known | 324 | 301 | 23 | 245 | 542 | 233 | 55 | 14 |
| environmental_decision | new | 183 | 180 | 3 | 132 | 1043 | 130 | 1 | 9 |
| technical_assessment | new | 138 | 120 | 18 | 88 | 392 | 82 | 6 | 9 |
| feasibility_or_business_case | new | 68 | 62 | 6 | 56 | 558 | 48 | 2 | 9 |
| loan_investment | measured | 28 | 28 | 0 | 17 | 565 | 17 | 0 | 6 |
| hta_or_clinical_committee | new | 11 | 5 | 6 | 4 | 862 | 3 | 3 | 4 |

### Per country (groups with 3+ notices; NEW first)

| source type | status | country | TED notices | doc tenders | with date | median lead | lead>=30d | med/lab |
|---|---|---|---|---|---|---|---|---|
| authority_decree | new | FRA | 1920 | 140 | 2027 | 2163 | 2017 | 155 |
| authority_decree | new | ITA | 600 | 92 | 567 | 1471 | 542 | 45 |
| decision_to_procure | new | ITA | 330 | 61 | 359 | 11 | 116 | 64 |
| design_approval | new | POL | 292 | 6 | 17 | 67 | 15 | 45 |
| decision_to_procure | new | POL | 239 | 8 | 228 | 682 | 222 | 20 |
| decision_to_procure | new | ROU | 217 | 6 | 215 | 42 | 140 | 44 |
| building_permit | new | POL | 181 | 3 | 154 | 596 | 151 | 7 |
| authority_decree | new | POL | 171 | 7 | 165 | 792 | 162 | 3 |
| authority_decree | new | ESP | 66 | 40 | 104 | 370 | 83 | 29 |
| authority_decree | new | NLD | 62 | 34 | 94 | 41 | 45 | 20 |
| authority_decree | new | BEL | 66 | 12 | 78 | 12 | 33 | 10 |
| environmental_decision | new | POL | 74 | 0 | 42 | 1108 | 42 | 0 |
| design_approval | new | ROU | 73 | 1 | 31 | 197 | 30 | 0 |
| environmental_decision | new | DEU | 73 | 0 | 69 | 900 | 68 | 0 |
| design_approval | new | DEU | 70 | 0 | 63 | 677 | 62 | 0 |
| design_approval | new | CZE | 66 | 2 | 3 | 61 | 3 | 0 |
| building_permit | new | DEU | 58 | 1 | 56 | 267 | 53 | 0 |
| feasibility_or_business_case | new | DEU | 54 | 0 | 50 | 520 | 44 | 0 |
| technical_assessment | new | DEU | 45 | 5 | 39 | 842 | 38 | 2 |
| authority_decree | new | ROU | 49 | 0 | 1 | 59 | 1 | 26 |
| building_permit | new | CZE | 40 | 0 | 26 | 294 | 26 | 0 |
| authority_decree | new | DEU | 32 | 0 | 30 | 1720 | 30 | 2 |
| building_permit | new | ROU | 31 | 0 | 29 | 221 | 29 | 0 |
| design_approval | new | ITA | 23 | 7 | 30 | 60 | 17 | 3 |
| environmental_decision | new | ROU | 26 | 1 | 16 | 1322 | 16 | 0 |
| design_approval | new | SVK | 21 | 5 | 1 | 20 | 0 | 0 |
| decision_to_procure | new | FIN | 11 | 15 | 26 | 32 | 13 | 4 |
| building_permit | new | FIN | 24 | 2 | 26 | 114 | 22 | 0 |
| technical_assessment | new | ROU | 25 | 0 | 22 | 251 | 22 | 0 |
| decision_to_procure | new | FRA | 20 | 3 | 19 | 42 | 14 | 3 |
| technical_assessment | new | CZE | 21 | 0 | 0 |  | 0 | 0 |
| design_approval | new | FIN | 14 | 5 | 16 | 47 | 10 | 0 |
| building_permit | new | FRA | 19 | 0 | 4 | 90 | 3 | 0 |
| technical_assessment | new | FIN | 14 | 2 | 16 | 312 | 16 | 0 |
| decision_to_procure | new | CZE | 13 | 0 | 13 | 175 | 13 | 3 |
| decision_to_procure | new | ESP | 2 | 11 | 7 | 33 | 4 | 3 |
| technical_assessment | new | ITA | 5 | 5 | 2 | 16 | 1 | 3 |
| technical_assessment | new | POL | 5 | 1 | 0 |  | 0 | 0 |
| technical_assessment | new | ESP | 2 | 4 | 5 | 13 | 1 | 1 |
| building_permit | new | HUN | 5 | 0 | 5 | 290 | 5 | 0 |
| hta_or_clinical_committee | new | ITA | 0 | 5 | 2 | 1707 | 2 | 2 |
| authority_decree | new | HRV | 5 | 0 | 5 | 651 | 5 | 0 |
| environmental_decision | new | FRA | 4 | 0 | 2 | 546 | 2 | 0 |
| hta_or_clinical_committee | new | FRA | 4 | 0 | 0 |  | 0 | 0 |
| feasibility_or_business_case | new | POL | 3 | 0 | 0 |  | 0 | 0 |
| technical_assessment | new | FRA | 3 | 0 | 3 | 1587 | 3 | 0 |
| building_permit | new | SWE | 0 | 3 | 2 | 946 | 2 | 0 |
| building_permit | new | DNK | 3 | 0 | 3 | 151 | 3 | 0 |
| feasibility_or_business_case | new | CZE | 2 | 1 | 1 | 800 | 1 | 0 |
| project_code | measured | ROU | 1636 | 33 | 996 | 830 | 974 | 590 |
| funding_agreement | known | ROU | 1550 | 26 | 1311 | 368 | 1299 | 456 |
| funding_agreement | known | POL | 1503 | 8 | 485 | 285 | 477 | 539 |
| governing_body_resolution | known | POL | 890 | 11 | 787 | 1032 | 775 | 73 |
| project_code | measured | POL | 873 | 1 | 492 | 168 | 478 | 474 |
| court_or_review | measured | POL | 660 | 4 | 647 | 1900 | 643 | 51 |
| prior_contract | known | POL | 567 | 24 | 493 | 370 | 478 | 224 |
| governing_body_resolution | known | ROU | 453 | 18 | 354 | 175 | 321 | 45 |
| governing_body_resolution | known | DEU | 459 | 5 | 456 | 2350 | 449 | 3 |
| governing_body_resolution | known | ITA | 212 | 160 | 318 | 413 | 277 | 96 |
| project_code | measured | ITA | 272 | 72 | 208 | 914 | 192 | 63 |
| procurement_plan | measured | POL | 311 | 0 | 227 | 42 | 146 | 92 |
| governing_body_resolution | known | BEL | 171 | 99 | 270 | 3299 | 269 | 71 |
| market_consultation | known | POL | 224 | 2 | 186 | 654 | 185 | 50 |
| governing_body_resolution | known | CZE | 155 | 12 | 8 | 2181 | 8 | 62 |
| governing_body_resolution | known | FRA | 137 | 16 | 150 | 182 | 132 | 5 |
| governing_body_resolution | known | SVK | 143 | 8 | 24 | 240 | 24 | 29 |
| funding_agreement | known | DEU | 146 | 1 | 140 | 663 | 137 | 1 |
| prior_contract | known | FRA | 92 | 9 | 29 | 120 | 19 | 7 |
| governing_body_resolution | known | ESP | 71 | 12 | 76 | 720 | 52 | 14 |
| funding_agreement | known | SVK | 63 | 10 | 49 | 212 | 49 | 18 |
| governing_body_resolution | known | PRT | 5 | 67 | 68 | 9 | 12 | 37 |
| prior_contract | known | ROU | 47 | 3 | 50 | 248 | 48 | 17 |
| funding_agreement | known | ESP | 43 | 3 | 41 | 840 | 41 | 2 |
| procurement_plan | measured | ITA | 24 | 18 | 21 | 100 | 14 | 11 |
| prior_contract | known | SVK | 1 | 33 | 4 | 267 | 4 | 21 |
| funding_agreement | known | FRA | 31 | 0 | 25 | 596 | 25 | 1 |
| market_consultation | known | FIN | 22 | 8 | 30 | 48 | 22 | 4 |
| governing_body_resolution | known | SWE | 0 | 29 | 29 | 988 | 29 | 22 |
| market_consultation | known | ITA | 23 | 1 | 8 | 306 | 8 | 0 |
| governing_body_resolution | known | NLD | 3 | 21 | 24 | 1478 | 24 | 10 |
| project_code | measured | SVK | 14 | 8 | 3 | 101 | 2 | 4 |
| project_code | measured | GRC | 15 | 6 | 21 | 210 | 20 | 10 |
| project_code | measured | HRV | 20 | 0 | 19 | 450 | 19 | 0 |
| project_code | measured | FIN | 0 | 19 | 19 | 452 | 19 | 4 |
| governing_body_resolution | known | FIN | 1 | 16 | 12 | 265 | 8 | 2 |
| market_consultation | known | DEU | 16 | 1 | 15 | 163 | 15 | 0 |
| court_or_review | measured | ITA | 5 | 12 | 14 | 114 | 11 | 4 |
| project_code | measured | CZE | 13 | 1 | 1 | 10 | 0 | 9 |
| market_consultation | known | FRA | 13 | 0 | 0 |  | 0 | 0 |
| prior_contract | known | CZE | 1 | 10 | 1 | 41 | 1 | 7 |
| loan_investment | measured | POL | 8 | 0 | 0 |  | 0 | 0 |
| loan_investment | measured | SRB | 8 | 0 | 8 | 528 | 8 | 0 |
| funding_agreement | known | BGR | 8 | 0 | 8 | 182 | 8 | 8 |
| court_or_review | measured | DNK | 4 | 4 | 5 | 178 | 5 | 1 |
| prior_contract | known | NOR | 2 | 6 | 1 | 557 | 1 | 3 |
| project_code | measured | DEU | 2 | 5 | 5 | 761 | 5 | 2 |
| funding_agreement | known | ITA | 5 | 2 | 3 | 174 | 3 | 2 |
| loan_investment | measured | LUX | 7 | 0 | 7 | 484 | 7 | 0 |
| project_code | measured | LTU | 0 | 6 | 0 |  | 0 | 5 |
| project_code | measured | NOR | 0 | 6 | 0 |  | 0 | 4 |
| project_code | measured | SWE | 0 | 6 | 6 | 352 | 6 | 0 |
| prior_contract | known | BEL | 1 | 4 | 2 | 498 | 1 | 1 |
| project_code | measured | MLT | 5 | 0 | 0 |  | 0 | 3 |
| funding_agreement | known | CZE | 5 | 0 | 2 | 470 | 2 | 4 |
| market_consultation | known | ROU | 0 | 5 | 2 | 984 | 2 | 1 |
| funding_agreement | known | GRC | 5 | 0 | 0 |  | 0 | 2 |
| prior_contract | known | DEU | 4 | 0 | 4 | 746 | 4 | 0 |
| funding_agreement | known | FIN | 2 | 2 | 2 | 440 | 2 | 0 |
| governing_body_resolution | known | NOR | 0 | 4 | 3 | 1100 | 3 | 2 |
| project_code | measured | GBR | 0 | 4 | 4 | 42 | 4 | 0 |
| prior_contract | known | IRL | 0 | 3 | 2 | 616 | 2 | 0 |
| prior_contract | known | FIN | 2 | 1 | 3 | 124 | 3 | 0 |
| prior_contract | known | ESP | 3 | 0 | 2 | 578 | 2 | 0 |
| court_or_review | measured | DEU | 2 | 1 | 3 | 2202 | 3 | 0 |
| funding_agreement | known | ECU | 3 | 0 | 0 |  | 0 | 0 |
| governing_body_resolution | known | DNK | 2 | 1 | 3 | 238 | 2 | 0 |
| funding_agreement | known | MDA | 3 | 0 | 0 |  | 0 | 0 |

Denominators per country are in `ranked.md`.

## Cases

| # | Signal (cited document) | Signal date | Signal URL | Tender | Tender date | Days | Link type | Checked |
|---|---|---|---|---|---|---|---|---|
| 1 | GDOŚ environmental decision DOOŚ-WDŚOO.420.78.2021.KN.25, S12 expressway to Radom Południe | 2023-01-10, page published 2023-01-13 12:45 | https://www.gov.pl/web/gdos/decyzja-generalnego-dyrektora-ochrony-srodowiska-z-dnia-10-stycznia-2023-r-znak-doos-wdszoo-420782021kn25 | GDDKiA, S12 Wieniawa to Radom Południe, design and build, TED 430618-2026 https://ted.europa.eu/en/notice/-/detail/430618-2026 | 2026-06-24 | 1,258 (from publication) | exact shared identifier | yes, today |
| 2 | Univ. Jaén resolution of 22 Jul 2024: final award of FEDER 2023 research projects | 2024-07-22 (signed, PDF created the same day) | https://www.ujaen.es/investigacion-y-transferencia/sites/segundonivel_investigacion_y_transferencia/files/uploads/PLANCOMPLEMENTARIO/Resol_Def_Adjudicacion%20Proyectos%20FEDER%202023.pdf | Univ. Jaén, equipment for a clinical simulation centre (CPV 33), TED 312003-2025 https://ted.europa.eu/en/notice/-/detail/312003-2025 | 2025-05-15 | 297 | tender text names the signal. Whether this project is in the resolution: not checked | yes, date and existence |
| 3 | MUR decree prot. I.0018010: FIS 3 ranking, project admitted to funding | 2025-11-12 | not checked | Italian university, lab supplies (CPV 38), TED 695202-2026 https://ted.europa.eu/en/notice/-/detail/695202-2026 | 2026-10-08 | 330 | tender text names the signal | no |
| 4 | Ministry of Health decree MDS-DGPROGS-279 (investment code 160.160114.U.028) | 2024-12-23 | not checked | ASL Bari, medical devices (CPV 33192), Viran doc, EmPULIA bando 2562998 | 2026-05-22 | 515 | tender text names the signal | no |
| 5 | Romanian government decision HG 628/14.08.2026 re-approving the investment indicators | 2026-08-14 | not found online today | CNI, TED 671671-2026 and 706491-2026 | 2026-09-30 / 2026-10-13 | 47 / 60 | tender text names the signal | no |
| 6 | Baugenehmigung, Landratsamt Rems-Murr-Kreis, Bürgerhaus Manolzweiler | 2025-12-02 | not found online today | Gemeinde Winterbach, MEP planning, TED 111462-2026 | 2026-02-17 | 77 | tender text names the signal | no |
| 7 | Building permits 125/2025 and 52/2025, Mayor of Suwałki | 2025-09-15 / 2025-04-17 | not checked (RWDZ register) | Suwałki, school extension, TED 341929-2026 | 2026-05-19 | 246 / 397 | tender text names the signal | no |
| 8 | Building permit 45/2025/AN (maritime office) | 2025-04-28 | not found online today | Port of Gdynia, Basin V, TED 699239-2026 | 2026-10-09 | 529 | tender text names the signal | no |
| 9 | Planfeststellungsbeschluss, City of Delmenhorst | 2024-03-25 | not checked | Ochtumverband, general planning, TED 588344-2025 | 2025-09-09 | 533 | tender text names the signal | no |
| 10 | Préfet de Guyane environmental authorisation R03-2025-11-13-00002 | 2025-11-13 | not found online today | EPFAG, ZAC Cogneau-Larivot, TED 733623-2026 | 2026-10-23 | 344 | exact shared identifier | no |
| 11 | Building authorisation no. 40, Hunedoara | 2025-04-16 | not checked | Hunedoara, energy retrofit, TED 711757-2026 | 2026-10-15 | 547 | tender text names the signal | no |
| 12 | Needs statement ("referat de necesitate") 7402/2/17.09.2026, endoscopy department head | 2026-09-17 | internal, not public | Mediaș municipal hospital, 4K video endoscopy line, TED 720929-2026 | 2026-10-19 | 32 | tender text names the signal | internal document, so not a usable signal |

Only cases 1 and 2 meet the bar "signal found online with its own URL and date". The ten-new-types-times-three-cases target was not met in the time box.

## Open predictions

None built. The natural next step is a watchlist from the GDOŚ/RDOŚ decision lists on gov.pl and from Poland's building-permit register (RWDZ, GUNB, open data): public investors with a decision in the last 12 months and no tender yet.

## Other countries

- The method runs on any language in TED (16 source types, PL/DE/IT/ES/FR/RO/CZ/SK/HU/FI/SE/NL/DK/NO stems in `rules.py`).
- Matching registers:
  - Germany: UVP portals (uvp-verbund.de, uvp.niedersachsen.de), Planfeststellung;
  - France: prefecture "recueil des actes administratifs";
  - Romania: Monitorul Oficial (HG); ministries publish draft HGs on edu.ro and ms.ro;
  - Italy: Amministrazione Trasparente (determina a contrarre);
  - Finland: Lupapiste and Ryhti (building permits; catalogued, no case).
- Outside Europe: not checked.

## Limits

- ripgrep matches do not overlap, so a second trigger within 140 characters of the first is missed. The date taken is the first one in the window and can be a different date in the same sentence.
- `authority_decree` is mostly legal noise. Treat its count as an upper bound.
- Viran documents start around June 2026, so their leads are short-window.
- Most clean NEW hits are works and planning tenders. Medical and lab are thin (306 notices).
- TED notice text is a summary. The tender documents cite more, but we have them only for Viran's procedures.
- Nov 2026 is not scanned.
- A first run had a bug: the trigger ate the first digit of "Resolución de 22 …". Fixed with a lookahead; the numbers above are from the fixed run.

## How to rerun

```bash
cd /tmp
P=/bulk2/runs/prompthack-viran/venv/bin/python
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/citation-census
$P -I $S/rgpat.py > /bulk2/runs/prompthack-viran/work/citation-census/pat.txt   # rules -> one ripgrep pattern
$P -I $S/census_rg.py      # rg over TED months + Viran docs, classify, write out2/hits.csv (~10 min; rg output cached in raw/)
$P -I $S/rank.py           # ranked.md + hits.parquet
```

Rules: `rules.py`, the only place to edit. `census.py` holds the date and number parsers; its slow pure-Python path is superseded.
