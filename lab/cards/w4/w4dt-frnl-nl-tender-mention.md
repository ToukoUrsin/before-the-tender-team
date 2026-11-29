# PARTIAL: Netherlands: other council document titled with a tender

**Idea.** If any other council document of a Dutch municipality, province or water board is titled with the tendering of a named purchase (annex, letter, plan), expect its call for tenders for that purchase (TenderNed or TED) within 365 days.
**Rule.** If any other council document of a Dutch municipality, province or water board is titled with the tendering of a named purchase (annex, letter, plan), expect its call for tenders for that purchase (TenderNed or TED) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** openbesluitvorming.nl search API (council information systems of Dutch municipalities, provinces and water boards: iBabs, Notubiz, GemeenteOplossingen, Parlaeus), open data

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 7.9% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.82 (95% interval 1.15 to 2.89) over a baseline of 5.6%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 648 in the file, 455 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 47 of 455 (95% interval 7.9% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.6% (organisation level; after the signal: 10%; n=455) |
| Baseline 2: matched organisations without the signal | 1.8% (240 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.82 (95% interval 1.15 to 2.89) |
| Lift over matched organisations | 5.59 (95% interval 2.72 to 11.46) |
| Lead time (signal to tender) | median 88.0 days; middle half 6.5 to 171.5; 64% at least 30 days ahead (n=47) |
| Real tenders in scope | 23898; caught 150 (0.6%); missed 23748 |
| Of those in Viran's dataset | 88 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 548 | 7.5% (41) | 0.5% (110 of 23898) | 2.37 |
| balanced | 365 | 455 | 10% (47) | 0.6% (150 of 23898) | 1.82 |
| wide | 540 | 380 | 12% (45) | 0.7% (160 of 23898) | 1.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 455 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 7.9% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.82 (95% interval 1.15 to 2.89) over a baseline of 5.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.59 (95% interval 2.72 to 11.46) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-03: before 9.8% (31 of 318), after 12% (16 of 137)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (26%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-03: before 9.8% (31 of 318), after 12% (16 of 137). Holds.

## Organisations
- 219 organisations in the signals, 215 found as buyers in the corpus (213 exact name, 2 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-04: Gemeente Heemstede, BBV Aanbesteden financieel softwaresysteem.pdf. [source](https://openbesluitvorming.nl/api/entities/document:gemeenteoplossingen:gemeente:heemstede:34646)  
  **Predicted** If any other council document of a Dutch municipality, province or water board is titled with the tendering of a named purchase (annex, letter, plan), expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2025-06-04.  
  **Happened** 2024-06-06, 2 days later: Gemeente Heemstede, Software Financieel Systeem - gemeente Heemstede. [ted:333935-2024](https://ted.europa.eu/en/notice/-/detail/333935-2024)
- **Saw** 2024-06-24: Gemeente Amersfoort, Aanbesteding maatschappelijke opvang regio Amersfoort. [source](https://openbesluitvorming.nl/api/entities/document:notubiz:gemeente:amersfoort:14275434)  
  **Predicted** If any other council document of a Dutch municipality, province or water board is titled with the tendering of a named purchase (annex, letter, plan), expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2025-06-24.  
  **Happened** 2024-12-07, 166 days later: Gemeente Amersfoort, Maatschappelijke Opvang regio Amersfoort. [tn:360169](https://www.tenderned.nl/aankondigingen/overzicht/360169)
- **Saw** 2024-07-04: Gemeente Amsterdam, 20240618 Raadsinformatiebrief aanbestedingen wagenpark afvalinzameling.pdf. [source](https://openbesluitvorming.nl/api/entities/document:notubiz:gemeente:amsterdam:14309922)  
  **Predicted** If any other council document of a Dutch municipality, province or water board is titled with the tendering of a named purchase (annex, letter, plan), expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2025-07-04.  
  **Happened** 2025-04-03, 273 days later: Gemeente Amsterdam, Voertuigtelematica (inclusief Tachograafmanagement). [ted:216486-2025](https://ted.europa.eu/en/notice/-/detail/216486-2025)
- **Saw** 2025-06-05: Gemeente Roosendaal, 50-2025 Programma van Eisen aanbesteding zwembad de Stok.pdf. [source](https://openbesluitvorming.nl/api/entities/document:gemeenteoplossingen:gemeente:roosendaal:48651)  
  **Predicted** If any other council document of a Dutch municipality, province or water board is titled with the tendering of a named purchase (annex, letter, plan), expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2026-06-05.  
  **Happened** 2025-06-10, 5 days later: Gemeente Roosendaal, Aanbesteding beheer en exploitatie zwembad De Stok. [ted:372609-2025](https://ted.europa.eu/en/notice/-/detail/372609-2025)
- **Saw** 2025-07-08: Gemeente Haarlemmermeer, 12301854 nota Tijdelijke overeenkomst Schiphol Social Work en Europese aanbesteding. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:haarlemmermeer:aadd3cd8-0f3b-4700-86f7-0a67a04c8df5)  
  **Predicted** If any other council document of a Dutch municipality, province or water board is titled with the tendering of a named purchase (annex, letter, plan), expect its call for tenders for that purchase (TenderNed or TED) within 365 days. Window closes 2026-07-08.  
  **Happened** 2025-10-04, 88 days later: Gemeente Haarlemmermeer, Bewustwording- en Weerbaarheidstrainingen tegen Ondermijning Schiphol. [tn:395273](https://www.tenderned.nl/aankondigingen/overzicht/395273)

Signals with no tender (false alarms): 2023-01-10 Gemeente Oosterhout; 2024-01-16 Gemeente IJsselstein; 2024-12-03 Gemeente Hoorn.
Tenders with no signal (misses): [tn:451251](https://www.tenderned.nl/aankondigingen/overzicht/451251) 2026-11-28; [tn:451242](https://www.tenderned.nl/aankondigingen/overzicht/451242) 2026-11-28; [tn:451195](https://www.tenderned.nl/aankondigingen/overzicht/451195) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-tenderned.jsonl (122355 tenders). Thresholds: lab/bench.py, top of file.
