# PROVEN: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (transport only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 258 in the file, 191 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 95 of 191 (95% interval 43% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 50%; n=191) |
| Baseline 2: matched organisations without the signal | 24% (283 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.54 (95% interval 1.20 to 1.98) |
| Lift over matched organisations | 2.02 (95% interval 1.52 to 2.69) |
| Lead time (signal to tender) | median 149.0 days; middle half 74.5 to 234.0; 86% at least 30 days ahead (n=95) |
| Real tenders in scope | 15602; caught 273 (1.8%); missed 15329 |
| Of those in Viran's dataset | 88 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 221 | 33% (72) | 0.9% (140 of 15602) | 1.45 |
| balanced | 365 | 191 | 50% (95) | 1.8% (273 of 15602) | 1.54 |
| wide | 540 | 160 | 50% (80) | 2.1% (333 of 15602) | 1.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 191 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 43% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.54 (95% interval 1.20 to 1.98) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.02 (95% interval 1.52 to 2.69) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 149.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-09: before 41% (55 of 134), after 70% (40 of 57)

## Leakage
- Signals with any linked tender: 168. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (3.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-09: before 41% (55 of 134), after 70% (40 of 57). Holds.

## Organisations
- 133 organisations in the signals, 133 found as buyers in the corpus (133 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-07: Veiligheidsregio Kennemerland, Waterongevallenvoertuigen | CPV 34144200 (TN-415092). [source](https://www.tenderned.nl/aankondigingen/overzicht/300146)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-06-06.  
  **Happened** 2024-01-24, 231 days later: Veiligheidsregio Kennemerland, Leveren waterongevallenvoertuigen. [ted:48601-2024](https://ted.europa.eu/en/notice/-/detail/48601-2024)
- **Saw** 2024-04-29: Gemeente Utrecht, Bandenpompen | CPV 34000000 (TN-464023). [source](https://www.tenderned.nl/aankondigingen/overzicht/334664)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-04-29.  
  **Happened** 2024-09-25, 149 days later: Gemeente Utrecht, Inzamelvoertuigen binnenstad Utrecht. [ted:574549-2024](https://ted.europa.eu/en/notice/-/detail/574549-2024)
- **Saw** 2024-09-05: Rijkswaterstaat Programma's, Projecten en Onderhoud, AT-2024-22: Levering van 3 emissieloze (ERTv's), inclusief 5 laadvoorzieningen op de Noordzee en 5 aan de wal. | CPV 34510000 31681500 34513200 73120000 76521000 (TN-484458). [source](https://www.tenderned.nl/aankondigingen/overzicht/348021)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-09-05.  
  **Happened** 2025-07-04, 302 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31202402: Levering van 3 emissieloze (ERTV's), inclusief 5 laadvoorzieningen op de Noordzee en 5 aan de wal.. [ted:434394-2025](https://ted.europa.eu/en/notice/-/detail/434394-2025)
- **Saw** 2025-08-27: Gemeente Delft (en de aan de gemeente Delft gelieerde ondernemingen), Marktconsultatie Levering Verkeersvoorzieningen | CPV 34992200 45233290 (TN-543225). [source](https://www.tenderned.nl/aankondigingen/overzicht/390365)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-08-27.  
  **Happened** 2025-11-07, 72 days later: Gemeente Delft (en de aan de gemeente Delft gelieerde ondernemingen), Leveren Armaturen - gemeente Delft en gemeente Rijswijk. [ted:741477-2025](https://ted.europa.eu/en/notice/-/detail/741477-2025)
- **Saw** 2025-09-09: Gemeente Ede, Deelmobiliteit | CPV 60100000 (TN-543306). [source](https://www.tenderned.nl/aankondigingen/overzicht/392031)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-09-09.  
  **Happened** 2025-10-03, 24 days later: Gemeente Ede, Deelmobiliteit. [ted:648646-2025](https://ted.europa.eu/en/notice/-/detail/648646-2025)

Signals with no tender (false alarms): 2021-01-18 Gemeente Hoeksche Waard (TN-297276); 2022-05-11 Gemeente Hoorn (TN-361251); 2023-12-22 Nederlands Instituut Publieke Veiligheid (TN-445763).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:825435-2026](https://ted.europa.eu/en/notice/-/detail/825435-2026) 2026-11-27; [ted:825456-2026](https://ted.europa.eu/en/notice/-/detail/825456-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
