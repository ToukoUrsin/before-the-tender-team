# PROVEN: Italy: AIFA transparency list, regional purchasing bodies, lists from 2023 on (out-of-sample check)

**Idea.** Same as w4s-excl-it-aifa-clean-regional, signals from 2023-01-01 on.
**Rule.** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** AIFA (Italian Medicines Agency) transparency lists: monthly list of off-patent medicines with reference prices; archive of dated monthly files

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 318 in the file, 247 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 86 of 247 (95% interval 29% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 35%; n=247) |
| Baseline 2: matched organisations without the signal | 0.1% (14 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 1.83 (95% interval 1.34 to 2.49) |
| Lift over matched organisations | 123.57 (95% interval 11.84 to 1289.92) |
| Lead time (signal to tender) | median 68.0 days; middle half 21.0 to 101.8; 71% at least 30 days ahead (n=86) |
| Real tenders in scope | 54713; caught 203 (0.4%); missed 54510 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the competitive lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 278 | 17% (46) | 0.2% (108 of 54713) | 2.32 |
| balanced | 180 | 247 | 35% (86) | 0.4% (203 of 54713) | 1.83 |
| wide | 365 | 216 | 45% (97) | 0.6% (309 of 54713) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 247 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 29% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.83 (95% interval 1.34 to 2.49) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 123.57 (95% interval 11.84 to 1289.92) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 68.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-14: before 33% (59 of 181), after 41% (27 of 66)

## Leakage
- Signals with any linked tender: 128. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-14: before 33% (59 of 181), after 41% (27 of 66). Holds.

## Organisations
- 17 organisations in the signals, 17 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-16: UMBRIA SALUTE E SERVIZI SCARL, Active substance Iloprost: first on the AIFA transparency list named 2023-09-15 (main file Lista_farmaci_equivalenti.csv; public 2023-10-16; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2022-01-28, PROCEDURA RISTRETTA). (ILOPROST). [source](https://www.aifa.gov.it/documents/20142/825643/2023-09-15_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2024-04-13.  
  **Happened** 2023-12-21, 66 days later: UMBRIA SALUTE E SERVIZI SCARL, ILOPROST SALE DI TROMETAMOLO FIALE 10 MCG. [anac:A0429F6977](https://dettaglio-cig.anticorruzione.it/cig/A0429F6977)
- **Saw** 2024-04-16: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., Active substance Rivaroxaban: first on the AIFA transparency list named 2024-04-16 (main file Lista_farmaci_equivalenti.csv; public 2024-04-16; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2023-07-25, PROCEDURA RISTRETTA). (RIVAROXABAN). [source](https://www.aifa.gov.it/documents/20142/825643/2024-04-16_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2024-10-13.  
  **Happened** 2024-05-07, 21 days later: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., LOTTO 119 - RIVAROXABAN GRANULATO PER SOSPENS ORALE 5,25 G 1 MG/ML. [anac:B18920E947](https://dettaglio-cig.anticorruzione.it/cig/B18920E947)
- **Saw** 2025-04-14: SOCIETA REGIONALE PER LA SANITA SO.RE.SA. S.P.A., Active substance Lurasidone: first on the AIFA transparency list named 2025-04-14 (main file Lista_farmaci_equivalenti.csv; public 2025-04-14; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2022-12-22, PROCEDURA RISTRETTA). (LURASIDONE). [source](https://www.aifa.gov.it/documents/20142/825643/2025-04-14_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2025-10-11.  
  **Happened** 2025-07-24, 101 days later: SOCIETA REGIONALE PER LA SANITA SO.RE.SA. S.P.A., LURASIDONE. [anac:B7C23D7F53](https://dettaglio-cig.anticorruzione.it/cig/B7C23D7F53)
- **Saw** 2025-04-14: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., Active substance Lurasidone: first on the AIFA transparency list named 2025-04-14 (main file Lista_farmaci_equivalenti.csv; public 2025-04-14; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2023-12-27, PROCEDURA RISTRETTA). (LURASIDONE). [source](https://www.aifa.gov.it/documents/20142/825643/2025-04-14_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2025-10-11.  
  **Happened** 2025-08-27, 135 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., LURASIDONE. [anac:B80DF0D532](https://dettaglio-cig.anticorruzione.it/cig/B80DF0D532)
- **Saw** 2026-02-16: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., Active substance Apremilast: first on the AIFA transparency list named 2026-02-16 (main file Lista_farmaci_equivalenti.csv; public 2026-02-16; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2023-12-27, PROCEDURA RISTRETTA). (APREMILAST). [source](https://www.aifa.gov.it/documents/20142/825643/2026-02-16_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each regional purchasing body that had run a lot naming it before. Window closes 2026-08-15.  
  **Happened** 2026-02-25, 9 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., APREMILAST. [anac:BA93CA95A3](https://dettaglio-cig.anticorruzione.it/cig/BA93CA95A3)

Signals with no tender (false alarms): 2023-04-17 REGIONE AUTONOMA DELLA SARDEGNA (CALCIFEDIOLO); 2023-12-15 REGIONE AUTONOMA DELLA SARDEGNA (TAPENTADOLO); 2025-03-17 REGIONE LIGURIA (ROTIGOTINA).
Tenders with no signal (misses): [ted:673973-2026](https://ted.europa.eu/en/notice/-/detail/673973-2026) 2026-09-30; [anac:BD2B5CE11F](https://dettaglio-cig.anticorruzione.it/cig/BD2B5CE11F) 2026-09-30; [anac:BD2B5B5C7A](https://dettaglio-cig.anticorruzione.it/cig/BD2B5B5C7A) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4s-excl-it-aifa-clean-lots.jsonl (270569 tenders). Thresholds: lab/bench.py, top of file.
