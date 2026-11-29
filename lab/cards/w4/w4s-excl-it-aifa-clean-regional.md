# PARTIAL: Italy: a substance enters the AIFA transparency list for the first time; the regional purchasing bodies that tendered it run a competitive lot for it

**Idea.** Same as w4s-excl-it-aifa-clean, keeping only regional purchasing bodies (regions and their purchasing companies and agencies), which run the medicine tenders; hospitals and local health bodies mostly call off from them. A cut by mechanism, not by list.
**Rule.** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** AIFA (Italian Medicines Agency) transparency lists: monthly list of off-patent medicines with reference prices; archive of dated monthly files

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.36 (95% interval 1.11 to 1.67) over a baseline of 21%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 638 in the file, 567 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 162 of 567 (95% interval 25% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 29%; n=567) |
| Baseline 2: matched organisations without the signal | 0.1% (14 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.36 (95% interval 1.11 to 1.67) |
| Lift over matched organisations | 180.56 (95% interval 22.82 to 1428.68) |
| Lead time (signal to tender) | median 63.0 days; middle half 23.0 to 110.5; 70% at least 30 days ahead (n=162) |
| Real tenders in scope | 87902; caught 395 (0.4%); missed 87507 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the competitive lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 598 | 14% (85) | 0.2% (198 of 87902) | 1.92 |
| balanced | 180 | 567 | 29% (162) | 0.4% (395 of 87902) | 1.36 |
| wide | 365 | 536 | 43% (230) | 0.8% (731 of 87902) | 1.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 567 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 25% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.36 (95% interval 1.11 to 1.67) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 180.56 (95% interval 22.82 to 1428.68) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-15: before 26% (108 of 412), after 35% (54 of 155)

## Leakage
- Signals with any linked tender: 309. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (6.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-15: before 26% (108 of 412), after 35% (54 of 155). Holds.

## Organisations
- 17 organisations in the signals, 17 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-15: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., Active substance Desametasone: first on the AIFA transparency list named 2021-12-15 (main file Lista_farmaci_equivalenti.csv; public 2021-12-15; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2021-09-24, PROCEDURA RISTRETTA). (DESAMETASONE). [source](https://www.aifa.gov.it/documents/20142/825643/2021-12-15_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2022-06-13.  
  **Happened** 2022-02-16, 63 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., LOTTO 577 - DESAMETASONE. [anac:9078058A71](https://dettaglio-cig.anticorruzione.it/cig/9078058A71)
- **Saw** 2022-06-15: REGIONE TOSCANA, Active substance Eslicarbazepina: first on the AIFA transparency list named 2022-06-15 (main file Lista_farmaci_equivalenti.csv; public 2022-06-15; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2021-02-23, PROCEDURA RISTRETTA). (ESLICARBAZEPINA). [source](https://www.aifa.gov.it/documents/20142/825643/2022-06-15_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2022-12-12.  
  **Happened** 2022-07-08, 23 days later: REGIONE TOSCANA, LOTTO 3041 - ESLICARBAZEPINA. [anac:9315542472](https://dettaglio-cig.anticorruzione.it/cig/9315542472)
- **Saw** 2023-10-16: ENTE REGIONE MARCHE, Active substance Teriflunomide: first on the AIFA transparency list named 2023-10-16 (main file Lista_farmaci_equivalenti.csv; public 2023-10-16; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2020-12-23, SISTEMA DINAMICO DI ACQUISIZIONE). (TERIFLUNOMIDE). [source](https://www.aifa.gov.it/documents/20142/825643/2023-10-16_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2024-04-13.  
  **Happened** 2023-10-23, 7 days later: ENTE REGIONE MARCHE, LOTTO 162 - TERIFLUNOMIDE. [anac:A01F88CE50](https://dettaglio-cig.anticorruzione.it/cig/A01F88CE50)
- **Saw** 2025-04-14: REGIONE AUTONOMA DELLA SARDEGNA, Active substance Lurasidone: first on the AIFA transparency list named 2025-04-14 (main file Lista_farmaci_equivalenti.csv; public 2025-04-14; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2022-11-21, PROCEDURA RISTRETTA). (LURASIDONE). [source](https://www.aifa.gov.it/documents/20142/825643/2025-04-14_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2025-10-11.  
  **Happened** 2025-08-01, 109 days later: REGIONE AUTONOMA DELLA SARDEGNA, LURASIDONE. [anac:B7DBB020C9](https://dettaglio-cig.anticorruzione.it/cig/B7DBB020C9)
- **Saw** 2025-11-17: UMBRIA SALUTE E SERVIZI SCARL, Active substance Glicopirronio: first on the AIFA transparency list named 2025-11-17 (main file Lista_farmaci_equivalenti.csv; public 2025-11-17; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2024-11-08, PROCEDURA APERTA). (GLICOPIRRONIO). [source](https://www.aifa.gov.it/documents/20142/825643/2025-11-17_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2026-05-16.  
  **Happened** 2026-04-17, 151 days later: UMBRIA SALUTE E SERVIZI SCARL, GLICOPIRRONIO BROMURO. [anac:BB4CDF7499](https://dettaglio-cig.anticorruzione.it/cig/BB4CDF7499)

Signals with no tender (false alarms): 2020-09-15 REGIONE LIGURIA (BRINZOLAMIDE + TIMOLOLO); 2022-09-22 UMBRIA SALUTE E SERVIZI SCARL (BUPRENORFINA); 2023-10-16 AGENZIA REGIONALE PER L'INFORMATICA E LA TELEMATICA (RANOLAZINA).
Tenders with no signal (misses): [ted:673973-2026](https://ted.europa.eu/en/notice/-/detail/673973-2026) 2026-09-30; [anac:BD2B5CE11F](https://dettaglio-cig.anticorruzione.it/cig/BD2B5CE11F) 2026-09-30; [anac:BD2B5B5C7A](https://dettaglio-cig.anticorruzione.it/cig/BD2B5B5C7A) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4s-excl-it-aifa-clean-lots.jsonl (270569 tenders). Thresholds: lab/bench.py, top of file.
