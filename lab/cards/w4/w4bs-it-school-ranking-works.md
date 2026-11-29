# PROVEN: Italy: school project on the ministry's funded ranking list -> works lot quoting the same project code (CUP)

**Idea.** The ministry publishes the ranking of funded school building projects with the project code (CUP) of each. The municipality must then tender the works under that code against the recovery-plan deadline. The list is the dated early warning; the works lot quoting the same code is the predicted tender.
**Rule.** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (not a direct award) quoting the same project code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministry of Education and Merit, PNRR unit (Futura): ranking lists of funded school building projects, PDF annexes of the approval decrees

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3777 in the file, 3777 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 2631 of 3777 (95% interval 68% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 97%; n=3751) |
| Baseline 2: matched organisations without the signal | 91% (696 control organisations) |
| Same organisations, same length of time just before the signal | 91% |
| Lift over random days | 1.06 (95% interval 1.05 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.05 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 3239 codes ever seen in a notice |
| Lead time (signal to tender) | median 223.0 days; middle half 142.0 to 253.0; 100% at least 30 days ahead (n=2631) |
| Real tenders in scope | 51752; caught 2713 (5.2%); missed 49039 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3777 | 59% (2222) | 4.4% (2266 of 51752) | 1.17 |
| balanced | 730 | 3777 | 70% (2631) | 5.2% (2713 of 51752) | 1.06 |
| wide | 1095 | 2890 | 71% (2041) | 5.3% (2738 of 51752) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3777 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 68% to 71% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 2652 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.06 (95% interval 1.05 to 1.08) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 223.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-28: before 70% (2033 of 2890), after 67% (598 of 887)

## Leakage
- Signals with any linked tender: 2652. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 1 (0%). Signals dated by an archive copy or an estimate: 3777. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3239; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 587.

## Out of time
- cut 2022-09-28: before 70% (2033 of 2890), after 67% (598 of 887). Holds.

## Organisations
- 2713 organisations in the signals, 2697 found as buyers in the corpus (1759 exact name, 11 by name inside name, 8 by key words, 919 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-08: COMUNE DI VADENA, [canteen] school canteens (PNRR M4C1 1.2): Comune di Vadena; Nuova costruzione; status AMMESSO; Decreto direttoriale 8 June 2022 n. 19 (E31B22002230006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/12/22-06-08-Graduatorie-mense-def.pdf)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (not a direct award) quoting the same project code within 730 days. Window closes 2024-06-07.  
  **Happened** 2023-07-24, 411 days later: COMUNE DI VADENA, REALIZZAZIONE DI UNA NUOVA MENSA PER SCUOLE E ASILO NIDO DI VADENA - PNRR. [anac:9973659BC4](https://dettaglio-cig.anticorruzione.it/cig/9973659BC4)
- **Saw** 2022-09-28: COMUNE DI MONTERONI D ARBIA, [nursery] nurseries 0-2 (PNRR M4C1 1.1): Comune di Monteroni D'Arbia; Nuova costruzione di edifici da destinare ad asili nido e scuole di infanzia; status AMMESSO; Decreto direttoriale 8 September 2022 n. 57, Allegato 1 (D95E22000340006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (not a direct award) quoting the same project code within 730 days. Window closes 2024-09-27.  
  **Happened** 2023-05-09, 223 days later: COMUNE DI MONTERONI D ARBIA, LAVORI DI REALIZZAZIONE DELL'ASILO NIDO IN VIA CALIPARI - MONTERONI D'ARBIA (SI). [anac:98098353EF](https://dettaglio-cig.anticorruzione.it/cig/98098353EF)
- **Saw** 2022-09-28: COMUNE DI ROGHUDI, [nursery] nurseries 0-2 (PNRR M4C1 1.1): Comune di Roghudi; Nuova costruzione di edifici da destinare ad asili nido e scuole di infanzia; status AMMESSO; Decreto direttoriale 8 September 2022 n. 57, Allegato 1 (H85E22000280006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (not a direct award) quoting the same project code within 730 days. Window closes 2024-09-27.  
  **Happened** 2023-06-08, 253 days later: COMUNE DI ROGHUDI, REALIZZAZIONE DI UNA STRUTTURA DA DESTINARE AD ASILO NIDO, NEL COMUNE DI ROGHUDI. [anac:9868973627](https://dettaglio-cig.anticorruzione.it/cig/9868973627)
- **Saw** 2024-07-09: COMUNE DI CALATABIANO, [nursery] nurseries 0-2, new plan 2024 (PNRR M4C1 1.1): Comune di Calatabiano; Nuova Costruzione/Ampliamento; status AMMESSO; Decreto del Direttore Generale 13 June 2024 n. 23, Allegato 1 (E15E24000270006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2024/05/DDG-23_13-06-2024_Graduatorie-Decreto-e-Allegato-1-1.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (not a direct award) quoting the same project code within 730 days. Window closes 2026-07-09.  
  **Happened** 2024-11-28, 142 days later: COMUNE DI CALATABIANO, COSTRUZIONE DI UN NUOVO ASILO NIDO PER 28 POSTI IN VIA MARCONI, CALATABIANO. [anac:B47910D40D](https://dettaglio-cig.anticorruzione.it/cig/B47910D40D)
- **Saw** 2024-07-09: COMUNE DI COGLIATE, [nursery] nurseries 0-2, new plan 2024 (PNRR M4C1 1.1): Comune di Cogliate; Nuova Costruzione/Ampliamento; status AMMESSO; Decreto del Direttore Generale 13 June 2024 n. 23, Allegato 1 (C18H24000480006:LAVORI). [source](https://pnrr.istruzione.it/wp-content/uploads/2024/05/DDG-23_13-06-2024_Graduatorie-Decreto-e-Allegato-1-1.zip)  
  **Predicted** If the Ministry of Education's ranking list shows a school, canteen or nursery project as funded, expect a works lot (not a direct award) quoting the same project code within 730 days. Window closes 2026-07-09.  
  **Happened** 2024-10-09, 92 days later: COMUNE DI COGLIATE, LAVORI DI REALIZZAZIONE DEL NUOVO ASILO NIDO COMUNALE M4 C1 INV 1 1 IN FAVORE DEL COMUNE DI COGLIATE. [anac:B35ED92933](https://dettaglio-cig.anticorruzione.it/cig/B35ED92933)

Signals with no tender (false alarms): 2022-05-06 COMUNE DI AREZZO (B12C21001030006:LAVORI); 2022-09-28 COMUNE DI FINALE LIGURE (C51B22001460006:LAVORI); 2022-09-28 COMUNE DI SALERNO (I56F22000160006:LAVORI).
Tenders with no signal (misses): [anac:BD286181CF](https://dettaglio-cig.anticorruzione.it/cig/BD286181CF) 2026-09-30; [anac:BD2CC2E802](https://dettaglio-cig.anticorruzione.it/cig/BD2CC2E802) 2026-09-30; [anac:BD2D273480](https://dettaglio-cig.anticorruzione.it/cig/BD2D273480) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.
