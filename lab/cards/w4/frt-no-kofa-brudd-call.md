# PARTIAL: Norway: KOFA finds a breach in the call documents or the cancellation

**Idea.** The board says the competition itself was unlawful: the buyer has to run it again.
**Rule.** If KOFA finds a breach that sits in the call documents, the award criteria, the notice or a cancellation, expect a new call from the same buyer for the same object 14 to 365 days after the decision.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** KOFA (Norwegian complaints board for public procurement) decided cases

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 0.73 to 1.81) over a baseline of 24%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 132 in the file, 104 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 29 of 104 (95% interval 20% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 28%; n=104) |
| Baseline 2: matched organisations without the signal | 1.7% (182 control organisations) |
| Same organisations, same length of time just before the signal | 63% |
| Lift over random days | 1.15 (95% interval 0.73 to 1.81) |
| Lift over matched organisations | 12.83 (95% interval 3.45 to 47.74) |
| Lead time (signal to tender) | median 98.0 days; middle half 45.0 to 154.0; 83% at least 30 days ahead (n=29) |
| Real tenders in scope | 43377; caught 99 (0.2%); missed 43278 |
| Of those in Viran's dataset | 574 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 116 | 24% (28) | 0.1% (66 of 43377) | 1.53 |
| balanced | 365 | 104 | 28% (29) | 0.2% (99 of 43377) | 1.15 |
| wide | 540 | 86 | 26% (22) | 0.3% (112 of 43377) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 104 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 20% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.73 to 1.81) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.83 (95% interval 3.45 to 47.74) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-05: before 22% (16 of 73), after 42% (13 of 31)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-05: before 22% (16 of 73), after 42% (13 of 31). Holds.

## Organisations
- 97 organisations in the signals, 95 found as buyers in the corpus (33 exact name, 10 by name inside name, 0 by key words, 52 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-26: Sykehusinnkjøp HF, breach found in the call documents or the cancellation: inngåelse av rammeavtale om håndverkertjenester til Universitetssykehuset Nord-Norge HF (KOFA:2021/424). [source](https://www.klagenemndssekretariatet.no/sak/2021-424)  
  **Predicted** If KOFA finds a breach that sits in the call documents, the award criteria, the notice or a cancellation, expect a new call from the same buyer for the same object 14 to 365 days after the decision. Window closes 2022-04-26.  
  **Happened** 2021-10-12, 169 days later: SYKEHUSINNKJØP HF, Glassarbeider, vinduer og dører - Helse Bergen HF og Helse Førde HF. [doffin:2021-338999](https://www.doffin.no/notices/2021-338999)
- **Saw** 2021-12-06: Trøndelag fylkeskommune, breach found in the call documents or the cancellation: en totalentreprisekontrakt for oppgradering av Åfjord videregående skole (KOFA:2021/1335). [source](https://www.klagenemndssekretariatet.no/sak/2021-1335)  
  **Predicted** If KOFA finds a breach that sits in the call documents, the award criteria, the notice or a cancellation, expect a new call from the same buyer for the same object 14 to 365 days after the decision. Window closes 2022-12-06.  
  **Happened** 2022-05-09, 154 days later: Trøndelag fylkeskommune, Åfjord vgs - simulator for anleggsmaskiner. [doffin:2022-305661](https://www.doffin.no/notices/2022-305661)
- **Saw** 2022-03-24: Asker kommune, breach found in the call documents or the cancellation: inngåelse av rammeavtale om leasing av biler med biladministrasjon (KOFA:2022/242). [source](https://www.klagenemndssekretariatet.no/sak/2022-242)  
  **Predicted** If KOFA finds a breach that sits in the call documents, the award criteria, the notice or a cancellation, expect a new call from the same buyer for the same object 14 to 365 days after the decision. Window closes 2023-03-24.  
  **Happened** 2022-05-08, 45 days later: Asker kommune, Leasing av biler med biladministrasjon. [doffin:2022-348103](https://www.doffin.no/notices/2022-348103)
- **Saw** 2025-07-03: Statens vegvesen, breach found in the call documents or the cancellation: inngåelse av rammeavtale for kjøp av fanggjerde til bruk som beredskap (KOFA:2025/0726). [source](https://www.klagenemndssekretariatet.no/sak/2025-0726)  
  **Predicted** If KOFA finds a breach that sits in the call documents, the award criteria, the notice or a cancellation, expect a new call from the same buyer for the same object 14 to 365 days after the decision. Window closes 2026-07-03.  
  **Happened** 2025-10-09, 98 days later: Statens vegvesen, E16 skredsikring Nakkagjeltunnelen vest. [doffin:2025-114514](https://www.doffin.no/notices/2025-114514)
- **Saw** 2025-09-10: Rogaland fylkeskommune, breach found in the call documents or the cancellation: inngåelse av rammeavtaler om ventilasjon- og kuldetjenester (KOFA:2025/0992/2). [source](https://www.klagenemndssekretariatet.no/sak/2025-0992-2)  
  **Predicted** If KOFA finds a breach that sits in the call documents, the award criteria, the notice or a cancellation, expect a new call from the same buyer for the same object 14 to 365 days after the decision. Window closes 2026-09-10.  
  **Happened** 2025-10-01, 21 days later: Rogaland fylkeskommune, Konkurransen om levering av ventilasjon og kuldetjenester versjon 3. [doffin:2025-114004](https://www.doffin.no/notices/2025-114004)

Signals with no tender (false alarms): 2021-06-24 Bjørnafjorden kommune (KOFA:2020/1007); 2023-02-08 Tromsø kommune (KOFA:2022/1797); 2024-10-24 Tromsø kommune (KOFA:2024/1195).
Tenders with no signal (misses): [doffin:2026-118464](https://www.doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118473](https://www.doffin.no/notices/2026-118473) 2026-11-28; [doffin:2026-118475](https://www.doffin.no/notices/2026-118475) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4frt-no-doffin.jsonl (62984 tenders). Thresholds: lab/bench.py, top of file.
