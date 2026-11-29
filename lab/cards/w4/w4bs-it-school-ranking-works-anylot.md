# PROVEN: Italy: school project on the ministry's funded ranking list -> works lot quoting the same project code (CUP), any procedure

**Idea.** The ministry publishes the ranking of funded school building projects with the project code (CUP) of each. The municipality must then tender the works under that code against the recovery-plan deadline. The list is the dated early warning; the works lot quoting the same code is the predicted tender.
**Rule.** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (any procedure, direct awards included) quoting the same project code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministry of Education and Merit, PNRR unit (Futura): ranking lists of funded school building projects, PDF annexes of the approval decrees

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3777 in the file, 3777 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 85%: 3218 of 3777 (95% interval 84% to 86%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 100%; n=3750) |
| Baseline 2: matched organisations without the signal | 99% (1110 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 3239 codes ever seen in a notice |
| Lead time (signal to tender) | median 229.0 days; middle half 174.0 to 308.8; 100% at least 30 days ahead (n=3218) |
| Real tenders in scope | 189698; caught 3682 (1.9%); missed 186016 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3777 | 66% (2488) | 1.4% (2668 of 189698) | 1.03 |
| balanced | 730 | 3777 | 85% (3218) | 1.9% (3682 of 189698) | 1.02 |
| wide | 1095 | 2890 | 88% (2553) | 2.1% (3895 of 189698) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3777 scoreable signals (need 30)
- PASS **hit rate**: 85%, 95% interval 84% to 86% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 6 of 3239 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.01 to 1.02) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 229.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-28: before 88% (2544 of 2890), after 76% (674 of 887)

## Leakage
- Signals with any linked tender: 3239. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 1 (0%). Signals dated by an archive copy or an estimate: 3777. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3239; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-09-28: before 88% (2544 of 2890), after 76% (674 of 887). Holds.

## Organisations
- 2713 organisations in the signals, 2697 found as buyers in the corpus (1759 exact name, 11 by name inside name, 8 by key words, 919 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-28: COMUNE DI ARCUGNANO, [preschool] preschools (PNRR M4C1 1.1): Comune di Arcugnano; Ampliamenti di edifici scolastici esistenti e finalizzati alla realizzazione di asili nido e scuole di infanzia; status RISERVA; Decreto direttoriale 8 September 2022 n. 57, Allegato 3 (F14E22000060006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (any procedure, direct awards included) quoting the same project code within 730 days. Window closes 2024-09-27.  
  **Happened** 2023-05-15, 229 days later: COMUNE DI ARCUGNANO, PIANO NAZIONALE DI RIPRESA E RESILIENZA (PNRR) - MISSIONE 4 - ISTRUZIONE E RICERCA - COMPONENTE 1 - POTENZIAMENTO DELL'OFFERTA DEI SERVIZI DI ISTRUZIONE: DAGLI . [anac:98106482D8](https://dettaglio-cig.anticorruzione.it/cig/98106482D8)
- **Saw** 2022-09-28: COMUNE DI CELANO, [nursery] nurseries 0-2 (PNRR M4C1 1.1): Comune di Celano; Demolizione e ricostruzione di edifici pubblici già destinati ad asili nido e scuole di infanzia o da destinare ad asili e/o scuole di infanzia; status RISERVA; Decreto direttoriale 8 September 2022 n. 57, Allegato 1 (G23C22000460006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (any procedure, direct awards included) quoting the same project code within 730 days. Window closes 2024-09-27.  
  **Happened** 2023-03-21, 174 days later: COMUNE DI CELANO, APPALTO INTEGRATO AI SENSI DELL'ART. 23 COMMA 1 BIS DEL DL 152/2021 CONVERTITO IN LEGGE CON L. N. 233/2021 SULLA BASE DEL PROGETTO DI FATTIBILITÀ TECNICA ECONOM. [anac:97246971D6](https://dettaglio-cig.anticorruzione.it/cig/97246971D6)
- **Saw** 2022-09-28: COMUNE DI VILLA ESTENSE, [nursery] nurseries 0-2 (PNRR M4C1 1.1): Comune di Villa Estense; Nuova costruzione di edifici da destinare ad asili nido e scuole di infanzia; status RISERVA; Decreto direttoriale 8 September 2022 n. 57, Allegato 1 (G64E22000140006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (any procedure, direct awards included) quoting the same project code within 730 days. Window closes 2024-09-27.  
  **Happened** 2023-08-02, 308 days later: COMUNE DI VILLA ESTENSE, PNRR LAVORI DI NUOVA COSTRUZIONE DI EDIFICIO PUBBLICO DA DESTINARE AD ASILO NIDO IN VIA ROMA. CUP G64E22000140006. [anac:9972356880](https://dettaglio-cig.anticorruzione.it/cig/9972356880)
- **Saw** 2022-09-28: COMUNE DI SAN GIOVANNI VALDARNO, [nursery] nurseries 0-2 (PNRR M4C1 1.1): Comune di San Giovanni Valdarno; Nuova costruzione di edifici da destinare ad asili nido e scuole di infanzia; status AMMESSO; Decreto direttoriale 8 September 2022 n. 57, Allegato 1 (I55E22000270006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (any procedure, direct awards included) quoting the same project code within 730 days. Window closes 2024-09-27.  
  **Happened** 2022-12-30, 93 days later: COMUNE DI SAN GIOVANNI VALDARNO, REALIZZAZIONE DI UN NUOVO ASILO NIDO IN LOC. PONTE ALLE FORCHE. [anac:9574776B1A](https://dettaglio-cig.anticorruzione.it/cig/9574776B1A)
- **Saw** 2022-09-28: COMUNE DI LISCIANO NICCONE, [preschool] preschools (PNRR M4C1 1.1): Comune di Montone; Nuova costruzione di edifici da destinare ad asili nido e scuole di infanzia; status RISERVA; Decreto direttoriale 8 September 2022 n. 57, Allegato 3 (G38H22000070006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (any procedure, direct awards included) quoting the same project code within 730 days. Window closes 2024-09-27.  
  **Happened** 2023-11-29, 427 days later: COMUNE DI MONTONE, PNRR M4-C1-I1.1-REALIZZAZIONE POLO DELL'INFANZIA APPALTO INTEGRATO. [anac:A030C510D1](https://dettaglio-cig.anticorruzione.it/cig/A030C510D1)

Signals with no tender (false alarms): 2022-05-06 COMUNE DI AREZZO (B12C21001030006:LAVORI); 2022-09-28 COMUNE DI FALERIA (E14E21049490006:LAVORI); 2024-07-09 COMUNE DI MAGLIANO ALFIERI (C15E24000030001:LAVORI).
Tenders with no signal (misses): [anac:BD282AE090](https://dettaglio-cig.anticorruzione.it/cig/BD282AE090) 2026-09-30; [anac:BD27D3191C](https://dettaglio-cig.anticorruzione.it/cig/BD27D3191C) 2026-09-30; [anac:BD28E2DD30](https://dettaglio-cig.anticorruzione.it/cig/BD28E2DD30) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.
