# PROVEN: Italy: design lot for a public building -> works lot quoting the same project code (CUP)

**Idea.** In Italy every public investment has a project code (CUP) and every tender lot must quote it. The designer is hired first; the works tender for the same building is a different procedure that quotes the same code. The design lot is the dated early warning.
**Rule.** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 39018 in the file, 28538 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 9796 of 28538 (95% interval 34% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 91%; n=18951) |
| Baseline 2: matched organisations without the signal | 85% (713 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 1.03 (95% interval 1.02 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.07 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1794 of 24937 codes ever seen in a notice |
| Lead time (signal to tender) | median 177.0 days; middle half 84.0 to 328.0; 92% at least 30 days ahead (n=9796) |
| Real tenders in scope | 220635; caught 13915 (6.3%); missed 206720 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 33783 | 29% (9723) | 5.1% (11281 of 220635) | 1.05 |
| balanced | 730 | 28538 | 34% (9796) | 6.3% (13915 of 220635) | 1.03 |
| wide | 1095 | 23848 | 38% (9015) | 6.8% (14954 of 220635) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 28538 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 34% to 35% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 741 of 14939 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.04) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 39018 of 39018 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 4.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 177.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-04: before 36% (7175 of 20007), after 31% (2621 of 8531)

## Leakage
- Signals with any linked tender: 14939. Tender on or before the signal (and none after): 694. Same procedure as the signal: 0. Share not ahead: 4.6%.
- Hits inside 7 days: 137 (1.4%). Signals dated by an archive copy or an estimate: 39018. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 24937; already in a notice on or before the signal date: 1794; only ever in awards, direct awards or prior notices (no call): 9998.

## Out of time
- cut 2023-05-04: before 36% (7175 of 20007), after 31% (2621 of 8531). Holds.

## Organisations
- 8239 organisations in the signals, 8212 found as buyers in the corpus (5812 exact name, 70 by name inside name, 9 by key words, 2321 by national id); 27 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-11-07: COMUNE DI FONTE NUOVA, [school] design lot CIG 8080305E9D (procedura aperta): SERVIZIO DI PROGETTAZIONE DEFINITIVA, COORDINAMENTO DELLA SICUREZZA IN FASE DI ESECUZIONE E DIREZIONE LAVORI NELL'AMBITO DELL'INTERVENTO DI ADEGUAMENTO SISMICO SCUOLA A. MORO. (D33H19000330001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/8080305E9D)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2021-11-06.  
  **Happened** 2020-09-30, 328 days later: COMUNE DI FONTE NUOVA, PROGETTAZIONE ESECUTIVA E REALIZZAZIONE DEI LAVORI DI 'ADEGUAMENTO SISMICO DELLA SCUOLA SECONDARIA ALDO MORO.'. [anac:8442969E6A](https://dettaglio-cig.anticorruzione.it/cig/8442969E6A)
- **Saw** 2020-07-09: COMUNE DI ZERI, [town hall/offices] design lot CIG 8367429CD6 (affidamento diretto): PROGETTAZIONE E DIREZIONE LAVORI PER ADEGUAMENTO FUNZIONALE DI UNA PORZIONE DEL PALAZZO COMUNALE (H47B20000020002:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/8367429CD6)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2022-07-09.  
  **Happened** 2020-10-01, 84 days later: COMUNE DI ZERI, ADEGUAMENTO FUNZIONALE DI UNA PORZIONE DEL PALAZZO COMUNALE. [anac:8458321B4A](https://dettaglio-cig.anticorruzione.it/cig/8458321B4A)
- **Saw** 2022-10-04: AZIENDA SANITARIA LOCALE TERAMO, [community health house] design lot CIG 94209047EA (affidamento diretto): INTERVENTO DI RISTRUTTURAZIONE ED ADEGUAMENTO PER LA REALIZZAZIONE DELLE: · CASE DELLA COMUNITÀ NEL PRESIDIO DI SILVI MARINA (TE), M6 C1 - 1.1.1, · CASE DELLA COMUNITÀ NEL PRESIDIO DI NERETO (TE), M6 C1 - 1.1.1 · CASE DELLA CO (G65F22000560006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/94209047EA)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2024-10-03.  
  **Happened** 2023-03-30, 177 days later: AREACOM AGENZIA REGIONALE DELL'ABRUZZO PER LA COMMITTENZA, BISENTI M6 C1 1.1 CASE DELLA COMUNITÀ E PRESA IN CARICO DELLA PERSONA. [anac:9742586C4B](https://dettaglio-cig.anticorruzione.it/cig/9742586C4B)
- **Saw** 2023-06-05: COMUNE DI SAVIGLIANO, [canteen] design lot CIG 98508266C6 (procedura negoziata per affidamenti sotto soglia): SERVIZIO PROGETTAZIONE MENSA SCOLASTICA SAVIGLIANO (G45E22000000001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/98508266C6)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2025-06-04.  
  **Happened** 2023-07-12, 37 days later: COMUNE DI SAVIGLIANO, LAVORI COSTRUZIONE NUOVA MENSA SCOLASTICA. [anac:9931294B10](https://dettaglio-cig.anticorruzione.it/cig/9931294B10)
- **Saw** 2023-07-20: POLO MUSEALE REGIONALE DELLA BASILICATA MATERA, [library/culture] design lot CIG 9820280F68 (affidamento diretto): OPERE DI MANUTENZIONE STRAORDINARIA PER L'EFFICIENTAMENTO ENERGETICO DEL PALAZZO DUCALE DI TRICARICO, MATERA (MT) (F64H22000680001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9820280F68)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2025-07-19.  
  **Happened** 2024-12-17, 516 days later: POLO MUSEALE REGIONALE DELLA BASILICATA MATERA, OPERE DI MANUTENZIONE STRAORDINARIA PER L'EFFICIENTAMENTO ENERGETICO DEL MUSEO PALAZZO DUCALE DI TRICARICO. [anac:B4D721E930](https://dettaglio-cig.anticorruzione.it/cig/B4D721E930)

Signals with no tender (false alarms): 2019-01-08 COMUNE DI LOCRI (F19C18000060008:LAVORI); 2021-10-29 COMUNE DI IMPERIA (D53B19000190004:LAVORI); 2023-04-13 AZIENDA SANITARIA LOCALE SALERNO (C81B22001730006:LAVORI).
Tenders with no signal (misses): [ted:671554-2026](https://ted.europa.eu/en/notice/-/detail/671554-2026) 2026-09-30; [anac:BD2BAFC75D](https://dettaglio-cig.anticorruzione.it/cig/BD2BAFC75D) 2026-09-30; [anac:BD27055C76](https://dettaglio-cig.anticorruzione.it/cig/BD27055C76) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.
