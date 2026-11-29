# DEAD: Netherlands: control group, council documents about an award

**Idea.** Control: if a council document is titled with the award (gunning) of a named purchase, a call for tenders for that purchase within 365 days AFTER it should be rare, because the tender already happened.
**Rule.** Control: if a council document is titled with the award (gunning) of a named purchase, a call for tenders for that purchase within 365 days AFTER it should be rare, because the tender already happened.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** openbesluitvorming.nl search API (council information systems of Dutch municipalities, provinces and water boards: iBabs, Notubiz, GemeenteOplossingen, Parlaeus), open data

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.44, interval 0.21 to 0.92, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 325 in the file, 234 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.9%: 9 of 234 (95% interval 2.0% to 7.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.0% (organisation level; after the signal: 3.9%; n=234) |
| Baseline 2: matched organisations without the signal | 1.8% (242 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 0.44 (95% interval 0.21 to 0.92) |
| Lift over matched organisations | 2.02 (95% interval 0.68 to 6.01) |
| Lead time (signal to tender) | median 186.0 days; middle half 114.0 to 210.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 17366; caught 21 (0.1%); missed 17345 |
| Of those in Viran's dataset | 73 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 265 | 2.3% (6) | 0.1% (12 of 17366) | 0.50 |
| balanced | 365 | 234 | 3.9% (9) | 0.1% (21 of 17366) | 0.44 |
| wide | 540 | 195 | 7.2% (14) | 0.2% (35 of 17366) | 0.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 234 scoreable signals (need 30)
- FAIL **hit rate**: 3.9%, 95% interval 2.0% to 7.1% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.44 (95% interval 0.21 to 0.92) over a baseline of 9.0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.02 (95% interval 0.68 to 6.01) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 186.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-13: before 4.9% (8 of 164), after 1.4% (1 of 70)

## Leakage
- Signals with any linked tender: 21. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-13: before 4.9% (8 of 164), after 1.4% (1 of 70). Does not hold.

## Organisations
- 152 organisations in the signals, 151 found as buyers in the corpus (150 exact name, 1 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-09: Gemeente Wijchen, Beslisnota MFA Westwijzer selectie en gunning ontwerpteam. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:wijchen:b4c206e3-d20f-4a6b-824b-75c68c299984)  
  **Predicted** Control: if a council document is titled with the award (gunning) of a named purchase, a call for tenders for that purchase within 365 days AFTER it should be rare, because the tender already happened. Window closes 2025-04-09.  
  **Happened** 2024-11-05, 210 days later: Gemeente Wijchen, Europese niet-openbare aanbesteding uitvoerende partijen "Nieuwbouw MFA Westwijzer" te Wijchen. [tn:356048](https://www.tenderned.nl/aankondigingen/overzicht/356048)
- **Saw** 2024-09-24: Gemeente Houten, Raadsinformatiebrief Gunning Herontwikkeling De Grund. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:houten:28341312-af91-45e6-a184-75a83b18e762)  
  **Predicted** Control: if a council document is titled with the award (gunning) of a named purchase, a call for tenders for that purchase within 365 days AFTER it should be rare, because the tender already happened. Window closes 2025-09-24.  
  **Happened** 2025-03-29, 186 days later: Gemeente Houten, Herontwikkeling SCC De Grund - De Poort 77-81 Houten. [tn:372577](https://www.tenderned.nl/aankondigingen/overzicht/372577)
- **Saw** 2024-10-01: gemeente Nijmegen, Collegevoorstel Gunning Design  Build multifunctioneel sportcentrum Winkelsteeg. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:nijmegen:568a9439-7ef0-4b09-8e50-bb49327fe28b)  
  **Predicted** Control: if a council document is titled with the award (gunning) of a named purchase, a call for tenders for that purchase within 365 days AFTER it should be rare, because the tender already happened. Window closes 2025-10-01.  
  **Happened** 2025-08-07, 310 days later: gemeente Nijmegen, Parkeergarage Winkelsteeg Kanaalknoop Zuid. [tn:388599](https://www.tenderned.nl/aankondigingen/overzicht/388599)
- **Saw** 2024-10-15: Gemeente Kaag en Braassem, BenW Gunning architect IKC Woubrugge. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:kaag_en_brasssem:9b38523a-1894-4fa4-86c3-0223dc11b96b)  
  **Predicted** Control: if a council document is titled with the award (gunning) of a named purchase, a call for tenders for that purchase within 365 days AFTER it should be rare, because the tender already happened. Window closes 2025-10-15.  
  **Happened** 2024-10-18, 3 days later: Gemeente Kaag en Braassem, Nieuwbouw IKC Woubrugge. [tn:353719](https://www.tenderned.nl/aankondigingen/overzicht/353719)
- **Saw** 2025-04-15: gemeente Nijmegen, Collegevoorstel Voorlopige gunning gronduitgifte Winkelsteeg Kanaalknoop-Zuid fase 1. [source](https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:nijmegen:23dc62d9-ba87-44f6-9d3c-830faaf7aaf5)  
  **Predicted** Control: if a council document is titled with the award (gunning) of a named purchase, a call for tenders for that purchase within 365 days AFTER it should be rare, because the tender already happened. Window closes 2026-04-15.  
  **Happened** 2025-08-07, 114 days later: gemeente Nijmegen, Parkeergarage Winkelsteeg Kanaalknoop Zuid. [tn:388599](https://www.tenderned.nl/aankondigingen/overzicht/388599)

Signals with no tender (false alarms): 2023-01-12 Gemeente Ridderkerk; 2024-04-17 Gemeente Maassluis; 2024-12-03 Gemeente Sluis.
Tenders with no signal (misses): [tn:451251](https://www.tenderned.nl/aankondigingen/overzicht/451251) 2026-11-28; [tn:451242](https://www.tenderned.nl/aankondigingen/overzicht/451242) 2026-11-28; [tn:451220](https://www.tenderned.nl/aankondigingen/overzicht/451220) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-tenderned.jsonl (122355 tenders). Thresholds: lab/bench.py, top of file.
