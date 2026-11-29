# PARTIAL: Netherlands: college or council decision to tender

**Idea.** If a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase (TenderNed or TED) within 365 days.
**Rule.** If a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase (TenderNed or TED) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** openbesluitvorming.nl search API (council information systems of Dutch municipalities, provinces and water boards: iBabs, Notubiz, GemeenteOplossingen, Parlaeus), open data

**Verdict: PARTIAL.** fails: lead time (median 25.5 days (need 30))

| | |
|---|---|
| Signals | 274 in the file, 205 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 32 of 205 (95% interval 11% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.6% (organisation level; after the signal: 16%; n=205) |
| Baseline 2: matched organisations without the signal | 4.2% (218 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 3.29 (95% interval 1.66 to 6.54) |
| Lift over matched organisations | 3.57 (95% interval 1.76 to 7.26) |
| Lead time (signal to tender) | median 25.5 days; middle half 4.0 to 101.8; 44% at least 30 days ahead (n=32) |
| Real tenders in scope | 12071; caught 125 (1.0%); missed 11946 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 243 | 12% (30) | 0.6% (73 of 12071) | 4.12 |
| balanced | 365 | 205 | 16% (32) | 1.0% (125 of 12071) | 3.29 |
| wide | 540 | 172 | 16% (27) | 1.2% (140 of 12071) | 1.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 205 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 11% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.29 (95% interval 1.66 to 6.54) over a baseline of 4.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.57 (95% interval 1.76 to 7.26) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 14% (20 of 143), after 19% (12 of 62)

## Leakage
- Signals with any linked tender: 40. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (34%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-28: before 14% (20 of 143), after 19% (12 of 62). Holds.

## Organisations
- 111 organisations in the signals, 109 found as buyers in the corpus (109 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-07: Gemeente Zwolle, Beslisnota College Aanbesteding geclusterd wonen Beschermd Thuis v1.1.docx. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:zwolle:d5c4e2dc-e313-49d9-86bf-e815861c2a2e)  
  **Predicted** If a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2024-03-06.  
  **Happened** 2023-03-11, 4 days later: Gemeente Zwolle, Geclusterd wonen Beschermd Thuis. [tn:291088](https://www.tenderned.nl/aankondigingen/overzicht/291088)
- **Saw** 2023-11-06: Gemeente Almere, CV Aanbesteding Jeugdhulp met Verblijf. [source](https://openbesluitvorming.nl/api/entities/document:notubiz:gemeente:almere:13444027)  
  **Predicted** If a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2024-11-05.  
  **Happened** 2023-11-30, 24 days later: Gemeente Almere, Jeugdhulp 24-uurs hulp. [ted:726778-2023](https://ted.europa.eu/en/notice/-/detail/726778-2023)
- **Saw** 2024-11-19: Gemeente Heerenveen, Collegevoorstel - Inkoop/aanbesteding maatwerkvoorziening hulp in het huishouden per 1 januari 2026. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:heerenveen:265f9a1b-f237-4c0d-b1e4-7693169fc123)  
  **Predicted** If a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2025-11-19.  
  **Happened** 2025-05-03, 165 days later: Gemeente Heerenveen, Hulp bij het huishouden. [tn:377308](https://www.tenderned.nl/aankondigingen/overzicht/377308)
- **Saw** 2024-11-26: gemeente Nijmegen, Collegevoorstel Europese aanbesteding taalaanbod inburgeringstrajecten B1- en Z-route. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:nijmegen:0a04c9e2-e830-4776-8eab-a80a30ad9cb8)  
  **Predicted** If a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2025-11-26.  
  **Happened** 2024-11-28, 2 days later: gemeente Nijmegen, Leerroutes B1- en Zelfredzaamheidsroute Wet inburgering 2021. [tn:358962](https://www.tenderned.nl/aankondigingen/overzicht/358962)
- **Saw** 2025-10-27: Gemeente Enschede, raadsbesluit Voorbereidingskrediet aanbesteding transformatie Warenhuis. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:enschede:05c3bcb2-130c-45ae-92f9-e32172282eca)  
  **Predicted** If a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2026-10-27.  
  **Happened** 2026-02-05, 101 days later: Gemeente Enschede, Ontwerper warenhuis. [tn:410798](https://www.tenderned.nl/aankondigingen/overzicht/410798)

Signals with no tender (false alarms): 2023-01-17 Gemeente Roerdalen; 2023-10-24 Gemeente Roerdalen; 2024-11-05 Gemeente Hilversum.
Tenders with no signal (misses): [tn:451251](https://www.tenderned.nl/aankondigingen/overzicht/451251) 2026-11-28; [ted:825162-2026](https://ted.europa.eu/en/notice/-/detail/825162-2026) 2026-11-27; [ted:825435-2026](https://ted.europa.eu/en/notice/-/detail/825435-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-tenderned.jsonl (122355 tenders). Thresholds: lab/bench.py, top of file.
