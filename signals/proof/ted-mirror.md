# TED local mirror (infrastructure) + a demo backtest on BT-94/BT-95 "recurring procurement"

## Verdict
BUILT: a complete local copy of TED, 3,296,399 notices from 2023-01-02 to 2026-11-27, at /bulk2/runs/prompthack-viran/ted. Spot checks match the TED API count exactly. Demo signal (BT-95 "when is the next call") is PARTIAL: as a plain yes/no flag it is no better than chance; when the text names a year it works.

## What was built (for the other researchers)
- `/bulk2/runs/prompthack-viran/ted/notices/year=YYYY/month=MM/*.parquet`: one row per notice, 47 columns. README with columns and three tested queries: /bulk2/runs/prompthack-viran/ted/README.md
- `/bulk2/runs/prompthack-viran/ted/text/YYYY-MM/*.jsonl`: the same rows as JSON lines, for ripgrep (55 GB).
- `all_text` holds every free-text field in the original language, one line each as `Parent/Element: text`, e.g. `TenderingTerms/RecurringProcurementDescription: ...`, `ProcessJustification/ProcessReason: ...`, `ChangeReason/ReasonDescription: ...`. The dedicated columns are recurrence (BT-95), modification_text (BT-202/BT-201), justification_text, additional_info, funding_ids (BT-5010/BT-7220 or the old EU_PROGR_RELATED), winners, contract_end_dates and durations.
- Speed: a full scan of all 3.3M rows takes about 10 s; queries limited by year or month take 1-2 s. No API calls needed.

## Sources
- https://ted.europa.eu/packages/monthly/YYYY-MM is a tar of daily tar.gz files. I downloaded 2023-01 to 2026-10 (46 files, 14 GB) on 28 Nov 2026. 2026-11 returns 404 because it is not built yet.
- https://ted.europa.eu/packages/daily/YYYYNNNNN is the year plus a 5-digit OJ S issue number. 202600212 is 2 Nov 2026 and 202600231 is 27 Nov 2026; 202600232 was not out on 28 Nov.
- How the date is known: `pub_date` is the OJ S publication date inside each XML (eForms efac:Publication/efbc:PublicationDate; old schema REF_OJS/DATE_PUB), i.e. the day the notice became public on TED.

## Measured numbers
- Rows per year: 2023 795,680 (726,439 in the old R2.0.9 schema), 2024 801,444, 2025 871,149, 2026 to 27 Nov 828,126. No duplicate publication numbers.
- Completeness: the count per day equals the TED API totalNoticeCount on 2023-05-10 (3,291), 2024-03-15 (2,813) and 2025-06-12 (3,401). All 12,601 TED notices in Viran's hf/notices.parquet are present with the same date. Parse errors: 0.
- Demo backtest, BT-94 recurring flag. Cohort: eForms competition notices from 2024-01-01 to 2025-05-31, the first per buyer and CPV group (4 digits). "Followed" means a new competition from the same buyer in the same CPV group more than 90 days later, under a different procedure id.
  - recurring=true: 18,667 signals, 31.0% followed, median 292 days.
  - recurring=false: 252,622 signals, 34.2% followed. So the flag alone adds nothing. This is a negative result.
  - Medtech and lab (CPV 33/38): recurring=true 61.8% (n=800) against recurring=false 54.3% (n=17,064), median 196 days against 220. A small lift.
- BT-95 text that names a future year (competition notices 2024-01 to 2025-06):
  - Stated 2025: 1,072 notices; the next competition came in 2025 for 466 (43%), earlier for 163, later for 67, never on TED for 376. 58.7% had arrived by the end of the stated year.
  - Stated 2026: 983 notices; 216 came in 2026 and 399 came earlier.
  - Medtech/lab (CPV 33/38): 348 notices; 317 (91%) were followed by a same-buyer, same-CPV-group competition on TED, and 86 in exactly the stated year.

## Cases (BT-95 statement, then the actual tender; both on TED; dates come from the TED XML)
| Signal date | Signal notice and what the buyer wrote | Tender date | Tender | Days | Link type |
|---|---|---|---|---|---|
| 2024-02-07 | [78714-2024](https://ted.europa.eu/en/notice/-/detail/78714-2024) Jaworzno multi-specialty hospital (PL), laboratory reagents; BT-95 "Luty 2026" (Feb 2026) | 2026-03-04 | [152280-2026](https://ted.europa.eu/en/notice/-/detail/152280-2026) | 756 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-02-08 | [84054-2024](https://ted.europa.eu/en/notice/-/detail/84054-2024) Sveta Sofia obstetrics hospital, Sofia (BG), clinical-lab consumables; BT-95 "февруари 2025" (Feb 2025) | 2025-03-13 | [164255-2025](https://ted.europa.eu/en/notice/-/detail/164255-2025) | 399 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-01-30 | [62036-2024](https://ted.europa.eu/en/notice/-/detail/62036-2024) SPSZOZ (PL), single/multi-use medical equipment; BT-95 "3 kwartał 2025" (Q3 2025) | 2025-08-28 | [563217-2025](https://ted.europa.eu/en/notice/-/detail/563217-2025) | 576 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2025-04-23 | [260836-2025](https://ted.europa.eu/en/notice/-/detail/260836-2025) Szpital Lipno (PL), disposable medical equipment; BT-95 "II kwartale 2026" (Q2 2026) | 2026-05-07 | [314235-2026](https://ted.europa.eu/en/notice/-/detail/314235-2026) | 379 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-09-06 | [535814-2024](https://ted.europa.eu/en/notice/-/detail/535814-2024) Central Clinical Hospital of the Medical University of Łódź (PL), equipment for the orthopaedic operating block; BT-95 "2025 r." (the tender was cardiac-surgery equipment, same CPV 33100000: a weak link) | 2025-01-27 | [56368-2025](https://ted.europa.eu/en/notice/-/detail/56368-2025) | 143 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-07-31 | [460454-2024](https://ted.europa.eu/en/notice/-/detail/460454-2024) Sheinovo obstetrics hospital, Sofia (BG), medical consumables and dressings; BT-95 "август 2025" (Aug 2025) | 2025-09-25 | [627164-2025](https://ted.europa.eu/en/notice/-/detail/627164-2025) | 421 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-04-23 | [241692-2024](https://ted.europa.eu/en/notice/-/detail/241692-2024) National Cardiology Hospital, Sofia (BG), medical devices; BT-95 "април 2025" (Apr 2025) | 2025-06-13 | [381250-2025](https://ted.europa.eu/en/notice/-/detail/381250-2025) | 416 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-05-28 | [312528-2024](https://ted.europa.eu/en/notice/-/detail/312528-2024) Maichin Dom obstetrics hospital, Sofia (BG), medical consumables; BT-95 "май 2025" (May 2025) | 2025-06-16 | [387465-2025](https://ted.europa.eu/en/notice/-/detail/387465-2025) | 384 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-09-17 | [557074-2024](https://ted.europa.eu/en/notice/-/detail/557074-2024) GHT Aude-Pyrénées (FR), radiopharmaceuticals; BT-95 "second semestre 2026" (H2 2026) | 2026-08-24 | [582651-2026](https://ted.europa.eu/en/notice/-/detail/582651-2026) | 706 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-04-29 | [252294-2024](https://ted.europa.eu/en/notice/-/detail/252294-2024) Chief Inspectorate of Environmental Protection (PL), consumables for the monitoring network (CPV 38); BT-95 "II kwartał 2025" (Q2 2025) | 2025-05-08 | [296655-2025](https://ted.europa.eu/en/notice/-/detail/296655-2025) | 374 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-01-17 | [33223-2024](https://ted.europa.eu/en/notice/-/detail/33223-2024) Szpitale Pomorskie (PL), ophthalmic medical supplies; BT-95 "styczeń 2025" (Jan 2025): came 7 months LATE | 2025-08-22 | [549256-2025](https://ted.europa.eu/en/notice/-/detail/549256-2025) | 583 | same buyer + same CPV group; tender came in the year the buyer stated |
| 2024-05-22 | [300457-2024](https://ted.europa.eu/en/notice/-/detail/300457-2024) Karnobat hospital (BG), haemodialysis consumables; BT-95 "май 2025" (May 2025): came 3 months EARLY | 2025-02-14 | [101488-2025](https://ted.europa.eu/en/notice/-/detail/101488-2025) | 268 | same buyer + same CPV group; tender came in the year the buyer stated |

Full list: /bulk2/runs/prompthack-viran/work/ted-mirror/bt95_medtech_pairs.csv (348 rows; CPV 33 includes pharmaceuticals, 336x).
I did not open these TED web pages today. Dates and texts come from TED's own bulk XML.

## Open predictions
68 medtech/lab/pharma notices (CPV 33/38, published since 2024-06) whose BT-95 text names 2026 or 2027, with no later same-buyer, same-CPV-group competition on TED yet: 17 for 2026 (8 buyers) and 51 for 2027. File: /bulk2/runs/prompthack-viran/work/ted-mirror/bt95_open_medtech.csv. I did not check national portals for these.
Short-lead examples:
- [119176-2025](https://ted.europa.eu/en/notice/-/detail/119176-2025): Plovdiv university hospital (BG), dialysis devices and consumables. Stated "Декември 2026", so due now.
- [421716-2024](https://ted.europa.eu/en/notice/-/detail/421716-2024): GHT Béarn et Soule (FR), sterile electrophysiology and cardiac-rhythm devices, "01/01/2027".
- [106516-2025](https://ted.europa.eu/en/notice/-/detail/106516-2025): Szpital Grochowski (PL), pacemakers and defibrillators, "czerwiec 2027" (June 2027).
- [164576-2026](https://ted.europa.eu/en/notice/-/detail/164576-2026): University of Debrecen (HU), neuro-pacemakers, "2027. november".
- [740674-2025](https://ted.europa.eu/en/notice/-/detail/740674-2025): University of Debrecen (HU), da Vinci surgical robot consumables, "2027. III. negyedév" (Q3 2027).
- [736132-2024](https://ted.europa.eu/en/notice/-/detail/736132-2024): DKC-1 Ruse (BG), lab reagents and consumables, "Ноември 2027".
- [644153-2024](https://ted.europa.eu/en/notice/-/detail/644153-2024): Amgros (DK), hearing aids framework, "2026 eller 2027".

## Rule
If a buyer's TED notice says in BT-95 when the next call will come and names a year (or a month or quarter), expect a competition from the same buyer for the same CPV group in that year. Contact the buyer named in the notice; buyer_email is in the row, and so is the current winner of the earlier award. The yes/no recurring flag on its own predicts nothing.

## Other countries
BT-94/BT-95 are eForms fields, so they exist in every country that publishes on TED (EU/EEA). Bulgaria and Poland fill BT-95 with concrete dates most often. The mirror itself covers TED only: Europe, not the US, Japan or South-East Asia. The same bulk approach would work for SAM.gov's bulk extracts (not checked).

## Limits
- BT-95 is inside TED, so Viran probably already holds the field. The value here is the rule plus the backtest, not a new source.
- "Followed" matches on buyer id (or lower-cased name) plus a 4-digit CPV, so a different purchase in the same CPV group can count as a hit. Tenders below the EU threshold or published only nationally are invisible, so the counts undercount follow-ups.
- The year parser takes the earliest year after the notice year that appears in the text; texts like "2026 or 2027" are read as 2026.
- Mirror gaps: contract_end_dates only where an end date was given; winner extraction keeps lots with result code selec-w or no code; old-schema 2023 rows have no procedure_id.

## How to rerun
```
bash /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/ted-mirror/download.sh      # resumable; monthly 2023-01..2026-10 + daily Nov 2026
bash /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/ted-mirror/parse_all.sh     # 16 processes, about 17 min
bash /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/ted-mirror/update.sh        # fetch and parse new daily issues
P=/bulk2/runs/prompthack-viran/venv/bin/python; S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/ted-mirror
cd /tmp && $P -I $S/stats.py && $P -I $S/bt95_backtest.py && $P -I $S/bt95_year.py && $P -I $S/bt95_open.py
```
