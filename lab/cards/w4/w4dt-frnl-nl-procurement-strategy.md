# PROVEN: Netherlands: council paper fixing the tender strategy or tender documents

**Idea.** If a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its council agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days.
**Rule.** If a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its council agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** openbesluitvorming.nl search API (council information systems of Dutch municipalities, provinces and water boards: iBabs, Notubiz, GemeenteOplossingen, Parlaeus), open data

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 211 in the file, 116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 20 of 116 (95% interval 11% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.2% (organisation level; after the signal: 17%; n=116) |
| Baseline 2: matched organisations without the signal | 1.9% (231 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.13 (95% interval 1.35 to 7.25) |
| Lift over matched organisations | 7.59 (95% interval 2.19 to 26.31) |
| Lead time (signal to tender) | median 41.0 days; middle half 3.0 to 170.2; 55% at least 30 days ahead (n=20) |
| Real tenders in scope | 13714; caught 108 (0.8%); missed 13606 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 143 | 16% (23) | 0.7% (90 of 13714) | 6.88 |
| balanced | 365 | 116 | 17% (20) | 0.8% (108 of 13714) | 3.13 |
| wide | 540 | 89 | 21% (19) | 0.9% (124 of 13714) | 2.69 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 116 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 11% to 25% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.13 (95% interval 1.35 to 7.25) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.59 (95% interval 2.19 to 26.31) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-15: before 17% (14 of 82), after 18% (6 of 34)

## Leakage
- Signals with any linked tender: 42. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (35%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-15: before 17% (14 of 82), after 18% (6 of 34). Holds.

## Organisations
- 117 organisations in the signals, 115 found as buyers in the corpus (115 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-06: Gemeente Breda, Inkoopdocument Open House Re-integratiedienstverlening. [source](https://openbesluitvorming.nl/api/entities/document:notubiz:gemeente:breda:12594754)  
  **Predicted** If a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its council agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2024-04-05.  
  **Happened** 2024-02-14, 314 days later: Gemeente Breda, Open House - Beschermd Wonen regio Breda. [tn:326148](https://www.tenderned.nl/aankondigingen/overzicht/326148)
- **Saw** 2024-11-26: gemeente Nijmegen, Bijlage 1 Aanbestedingsleidraad Inburgering Rijk van Nijmegen 2024. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:nijmegen:996353cc-f3d8-4ed2-9e8a-72e3403e5a7b)  
  **Predicted** If a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its council agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2025-11-26.  
  **Happened** 2024-11-28, 2 days later: gemeente Nijmegen, Leerroutes B1- en Zelfredzaamheidsroute Wet inburgering 2021. [tn:358962](https://www.tenderned.nl/aankondigingen/overzicht/358962)
- **Saw** 2025-01-16: gemeente Doetinchem, 2024-95 Inkoopstrategie jeugdhulp Wmo en wonen voor nieuwe inkoopprocedure en contracten per 1 januari 2026.pdf. [source](https://openbesluitvorming.nl/api/entities/document:gemeenteoplossingen:gemeente:doetinchem:48861)  
  **Predicted** If a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its council agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-02-24, 39 days later: gemeente Doetinchem, SAS - procedure Ambulante Jeugdhulp ten behoeve van Sociaal Domein Achterhoek. [ted:120688-2025](https://ted.europa.eu/en/notice/-/detail/120688-2025)
- **Saw** 2025-02-25: Gemeente Roermond, BW voorstel - inkoopstrategie en documenten ambulante jeugdhulp en wonen 2026 en verder. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:roermond:3c66db15-9ee0-4176-bb4a-3cd806377041)  
  **Predicted** If a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its council agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2026-02-25.  
  **Happened** 2025-02-28, 3 days later: Gemeente Nederweert, Ambulante jeugdhulp en wonen Midden-Limburg 2026 en verder. [ted:136201-2025](https://ted.europa.eu/en/notice/-/detail/136201-2025)
- **Saw** 2025-06-10: Gemeente Heerlen, Bijlage 1 Aanbestedingsleidraad Heerlense sport- en beweegstimuleringsprogramma 0.1__573971__. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:heerlen:1f8746dd-17ba-4ae5-80b0-05391cd7b429)  
  **Predicted** If a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its council agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2026-06-10.  
  **Happened** 2025-11-13, 156 days later: Gemeente Heerlen, Uitvoeringsopdracht voor het Heerlense sport- en beweegstimuleringsprogramma. [tn:400898](https://www.tenderned.nl/aankondigingen/overzicht/400898)

Signals with no tender (false alarms): 2023-01-19 Gemeente Haarlem; 2024-05-14 Gemeente Katwijk; 2025-03-27 Gemeente Drimmelen.
Tenders with no signal (misses): [tn:451251](https://www.tenderned.nl/aankondigingen/overzicht/451251) 2026-11-28; [tn:451220](https://www.tenderned.nl/aankondigingen/overzicht/451220) 2026-11-28; [ted:824991-2026](https://ted.europa.eu/en/notice/-/detail/824991-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-tenderned.jsonl (122355 tenders). Thresholds: lab/bench.py, top of file.
