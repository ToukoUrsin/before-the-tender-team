# DEAD: Italy: the last supplementary protection certificate of a medicine ends (date public since 2015); the buyers that bought the substance run a competitive lot for it

**Idea.** The Italian patent office published in December 2015 the list of supplementary protection certificates for medicines with their end dates. The end date is known years ahead and comes before the AIFA transparency list names the substance.
**Rule.** If the last supplementary protection certificate of an active substance in the 2015 UIBM list ends, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** UIBM (Italian Patent and Trademark Office): list of supplementary protection certificates granted and ending from 2015-01-01, register as of 2015-12-17

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.83, interval 0.69 to 1.00, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1840 in the file, 1511 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 177 of 1511 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 12%; n=1511) |
| Baseline 2: matched organisations without the signal | 0.1% (247 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 0.83 (95% interval 0.69 to 1.00) |
| Lift over matched organisations | 136.54 (95% interval 24.36 to 765.44) |
| Lead time (signal to tender) | median 79.0 days; middle half 39.0 to 125.0; 83% at least 30 days ahead (n=177) |
| Real tenders in scope | 132004; caught 450 (0.3%); missed 131554 |
| Of those in Viran's dataset | 38 in scope, 0 caught |

## What to tune: how long we wait for the competitive lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 1821 | 4.4% (80) | 0.1% (158 of 132004) | 0.92 |
| balanced | 180 | 1511 | 12% (177) | 0.3% (450 of 132004) | 0.83 |
| wide | 365 | 1381 | 24% (328) | 0.7% (964 of 132004) | 0.93 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1511 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.83 (95% interval 0.69 to 1.00) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 136.54 (95% interval 24.36 to 765.44) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 79.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-23: before 13% (137 of 1084), after 9.4% (40 of 427)

## Leakage
- Signals with any linked tender: 458. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-23: before 13% (137 of 1084), after 9.4% (40 of 427). Does not hold.

## Organisations
- 166 organisations in the signals, 166 found as buyers in the corpus (166 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-28: REGIONE SICILIANA, Supplementary protection certificate of ZEBINIX (ESLICARBAZEPINA ACETATO) ends 2021-06-28 (UIBM list of certificates, register as of 2015-12-17). This buyer ran a lot naming the substance before (last: 2020-11-10, direct_award). (ZEBINIX (ESLICARBAZEPINA ACETATO)). [source](https://uibm.mise.gov.it/images/Decreti/Listaccp2015.pdf)  
  **Predicted** If the last supplementary protection certificate of an active substance in the 2015 UIBM list ends, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2021-12-25.  
  **Happened** 2021-12-07, 162 days later: REGIONE SICILIANA, ESLICARBAZEPINA ACETATO 800 MG + OPICAPONE 50 MG. [anac:8997795F50](https://dettaglio-cig.anticorruzione.it/cig/8997795F50)
- **Saw** 2022-06-13: SOCIETA REGIONALE PER LA SANITA SO.RE.SA. S.P.A., Supplementary protection certificate of REVLIMID (LENALIDOMIDE) ends 2022-06-13 (UIBM list of certificates, register as of 2015-12-17). This buyer ran a lot naming the substance before (last: 2021-04-13, competition). (REVLIMID (LENALIDOMIDE)). [source](https://uibm.mise.gov.it/images/Decreti/Listaccp2015.pdf)  
  **Predicted** If the last supplementary protection certificate of an active substance in the 2015 UIBM list ends, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2022-12-10.  
  **Happened** 2022-07-22, 39 days later: SOCIETA REGIONALE PER LA SANITA SO.RE.SA. S.P.A., LENALIDOMIDE. [anac:9316583F7E](https://dettaglio-cig.anticorruzione.it/cig/9316583F7E)
- **Saw** 2022-11-13: REGIONE TOSCANA, Supplementary protection certificate of EUCREAS (VILDAGLIPTIN/METFORMINA CLORIDRATO) ends 2022-11-13 (UIBM list of certificates, register as of 2015-12-17). This buyer ran a lot naming the substance before (last: 2021-02-23, competition). (EUCREAS (VILDAGLIPTIN/METFORMINA CLORIDRATO)). [source](https://uibm.mise.gov.it/images/Decreti/Listaccp2015.pdf)  
  **Predicted** If the last supplementary protection certificate of an active substance in the 2015 UIBM list ends, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2023-05-12.  
  **Happened** 2023-01-31, 79 days later: REGIONE TOSCANA, LOTTO 3175 - VILDAGLIPTIN / METFORMINA. [anac:96157629D2](https://dettaglio-cig.anticorruzione.it/cig/96157629D2)
- **Saw** 2026-01-10: SOCIETA REGIONALE PER LA SANITA SO.RE.SA. S.P.A., Supplementary protection certificate of VITAROS (ALPROSTADIL) ends 2026-01-10 (UIBM list of certificates, register as of 2015-12-17). This buyer ran a lot naming the substance before (last: 2025-12-18, competition). (VITAROS (ALPROSTADIL)). [source](https://uibm.mise.gov.it/images/Decreti/Listaccp2015.pdf)  
  **Predicted** If the last supplementary protection certificate of an active substance in the 2015 UIBM list ends, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2026-07-09.  
  **Happened** 2026-05-15, 125 days later: SOCIETA REGIONALE PER LA SANITA SO.RE.SA. S.P.A., ALPROSTADIL. [anac:BBAD73D7CA](https://dettaglio-cig.anticorruzione.it/cig/BBAD73D7CA)
- **Saw** 2026-03-21: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., Supplementary protection certificate of NUWIQ (SIMOCTOCOG ALFA) ends 2026-03-21 (UIBM list of certificates, register as of 2015-12-17). This buyer ran a lot naming the substance before (last: 2023-12-22, competition). (NUWIQ (SIMOCTOCOG ALFA)). [source](https://uibm.mise.gov.it/images/Decreti/Listaccp2015.pdf)  
  **Predicted** If the last supplementary protection certificate of an active substance in the 2015 UIBM list ends, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2026-09-17.  
  **Happened** 2026-04-07, 17 days later: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., SIMOCTOCOG ALFA*SOL INIET POLV SOLV*1.000UI/2,5ML. [anac:BB24CE8FE7](https://dettaglio-cig.anticorruzione.it/cig/BB24CE8FE7)

Signals with no tender (false alarms): 2023-01-13 ENTE REGIONE MARCHE (ELONVA (CORIFOLLITROPINA ALFA)); 2022-06-13 AZIENDA OSPEDALIERA DI PADOVA (REVLIMID (LENALIDOMIDE)); 2025-03-13 AZIENDA SOCIO -SANITARIA TERRITORIALE RHODENSE (REVOLADE (ELTROMBOPAG OLAMINA)).
Tenders with no signal (misses): [ted:671883-2026](https://ted.europa.eu/en/notice/-/detail/671883-2026) 2026-09-30; [ted:672177-2026](https://ted.europa.eu/en/notice/-/detail/672177-2026) 2026-09-30; [ted:672548-2026](https://ted.europa.eu/en/notice/-/detail/672548-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4s-it-anac-drug-lots.jsonl (270569 tenders). Thresholds: lab/bench.py, top of file.
