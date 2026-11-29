# DEAD: Italy: the first EU generic or biosimilar of a substance is authorised; the Italian buyers that bought the substance run a competitive lot for it

**Idea.** The EU authorisation of the first generic or biosimilar is the earliest public date; Italian market entry comes later (patent expiry), so this is the early and weak version of the signal.
**Rule.** If the first EU generic or biosimilar of an active substance is authorised, expect a competitive lot naming that substance within 365 days from each Italian buyer that had run a lot naming it before.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** EMA medicines list (first generic or biosimilar per active substance, marketing authorisation date)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.79, interval 0.66 to 0.94, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1311 in the file, 968 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 172 of 968 (95% interval 15% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 18%; n=968) |
| Baseline 2: matched organisations without the signal | 0.6% (237 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 0.79 (95% interval 0.66 to 0.94) |
| Lift over matched organisations | 26.54 (95% interval 12.19 to 57.78) |
| Lead time (signal to tender) | median 218.5 days; middle half 126.0 to 291.2; 95% at least 30 days ahead (n=172) |
| Real tenders in scope | 126911; caught 432 (0.3%); missed 126479 |
| Of those in Viran's dataset | 45 in scope, 0 caught |

## What to tune: how long we wait for the competitive lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1053 | 6.3% (66) | 0.1% (126 of 126911) | 0.51 |
| balanced | 365 | 968 | 18% (172) | 0.3% (432 of 126911) | 0.79 |
| wide | 540 | 886 | 27% (241) | 0.5% (634 of 126911) | 0.87 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 968 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 15% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.79 (95% interval 0.66 to 0.94) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.54 (95% interval 12.19 to 57.78) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 218.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-19: before 19% (133 of 709), after 15% (39 of 259)

## Leakage
- Signals with any linked tender: 353. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-19: before 19% (133 of 709), after 15% (39 of 259). Does not hold.

## Organisations
- 161 organisations in the signals, 161 found as buyers in the corpus (161 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-15: REGIONE LIGURIA, First EU generic of ertapenem authorised 2022-07-15 (Ertapenem SUN). This buyer ran a lot naming the substance before (last: 2020-01-21, SISTEMA DINAMICO DI ACQUISIZIONE). (ERTAPENEM). [source](https://www.ema.europa.eu/en/medicines/human/EPAR/ertapenem-sun)  
  **Predicted** If the first EU generic or biosimilar of an active substance is authorised, expect a competitive lot naming that substance within 365 days from each Italian buyer that had run a lot naming it before. Window closes 2023-07-15.  
  **Happened** 2023-06-05, 325 days later: REGIONE LIGURIA, LOTTO N. 854 - J01DH03 - ERTAPENEM SODICO - FIALE - 1 G - FIALA -. [anac:9722932150](https://dettaglio-cig.anticorruzione.it/cig/9722932150)
- **Saw** 2023-03-24: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., First EU generic of dapagliflozin authorised 2023-03-24 (Dapagliflozin Viatris). This buyer ran a lot naming the substance before (last: 2023-03-15, PROCEDURA NEGOZIATA SENZA PREVIA PUBBLICAZIONE). (DAPAGLIFLOZIN). [source](https://www.ema.europa.eu/en/medicines/human/EPAR/dapagliflozin-viatris)  
  **Predicted** If the first EU generic or biosimilar of an active substance is authorised, expect a competitive lot naming that substance within 365 days from each Italian buyer that had run a lot naming it before. Window closes 2024-03-23.  
  **Happened** 2023-05-24, 61 days later: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., LOTTO - 10 - DAPAGLIFLOZIN - CPR/CPS - 5 MG. [anac:980928915D](https://dettaglio-cig.anticorruzione.it/cig/980928915D)
- **Saw** 2023-04-19: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., First EU biosimilar of eculizumab authorised 2023-04-19 (Bekemv). This buyer ran a lot naming the substance before (last: 2022-02-16, PROCEDURA RISTRETTA). (ECULIZUMAB). [source](https://www.ema.europa.eu/en/medicines/human/EPAR/bekemv)  
  **Predicted** If the first EU generic or biosimilar of an active substance is authorised, expect a competitive lot naming that substance within 365 days from each Italian buyer that had run a lot naming it before. Window closes 2024-04-18.  
  **Happened** 2023-08-23, 126 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., LOTTO 2582 - ECULIZUMAB. [anac:A005311D3E](https://dettaglio-cig.anticorruzione.it/cig/A005311D3E)
- **Saw** 2024-01-05: UMBRIA SALUTE E SERVIZI SCARL, First EU biosimilar of ustekinumab authorised 2024-01-05 (Uzpruvo). This buyer ran a lot naming the substance before (last: 2023-12-21, PROCEDURA RISTRETTA). (USTEKINUMAB). [source](https://www.ema.europa.eu/en/medicines/human/EPAR/uzpruvo)  
  **Predicted** If the first EU generic or biosimilar of an active substance is authorised, expect a competitive lot naming that substance within 365 days from each Italian buyer that had run a lot naming it before. Window closes 2025-01-04.  
  **Happened** 2024-08-09, 217 days later: UMBRIA SALUTE E SERVIZI SCARL, USTEKINUMAB. [anac:B2BEECC824](https://dettaglio-cig.anticorruzione.it/cig/B2BEECC824)
- **Saw** 2024-02-16: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., First EU generic of pomalidomide authorised 2024-02-16 (Pomalidomide Viatris). This buyer ran a lot naming the substance before (last: 2023-12-27, PROCEDURA RISTRETTA). (POMALIDOMIDE). [source](https://www.ema.europa.eu/en/medicines/human/EPAR/pomalidomide-viatris)  
  **Predicted** If the first EU generic or biosimilar of an active substance is authorised, expect a competitive lot naming that substance within 365 days from each Italian buyer that had run a lot naming it before. Window closes 2025-02-15.  
  **Happened** 2024-12-03, 291 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., POMALIDOMIDE - FORMA ORALE SOLIDA - 1 MG - 2 MG - 3 MG - 4 MG. [anac:B490D4EFAC](https://dettaglio-cig.anticorruzione.it/cig/B490D4EFAC)

Signals with no tender (false alarms): 2021-02-11 REGIONE LIGURIA (SUNITINIB); 2023-03-24 AGENZIA REGIONALE PER L'INFORMATICA E LA TELEMATICA (DAPAGLIFLOZIN); 2024-04-19 AZIENDA SANITARIA LOCALE DI MATERA (NINTEDANIB).
Tenders with no signal (misses): [ted:671883-2026](https://ted.europa.eu/en/notice/-/detail/671883-2026) 2026-09-30; [ted:672177-2026](https://ted.europa.eu/en/notice/-/detail/672177-2026) 2026-09-30; [ted:672548-2026](https://ted.europa.eu/en/notice/-/detail/672548-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4s-it-anac-drug-lots.jsonl (270569 tenders). Thresholds: lab/bench.py, top of file.
