# PROVEN: Italy: design lot for roads, water, land safety, parks or cemeteries -> works lot quoting the same project code (CUP)

**Idea.** In Italy every public investment has a project code (CUP) and every tender lot must quote it. The designer is hired first; the works tender for the same building is a different procedure that quotes the same code. The design lot is the dated early warning.
**Rule.** If the first tender lot quoting a project code is a design-service lot for roads, water, land safety, parks or cemeteries, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 44304 in the file, 30026 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 8878 of 30026 (95% interval 29% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 89%; n=19778) |
| Baseline 2: matched organisations without the signal | 84% (682 control organisations) |
| Same organisations, same length of time just before the signal | 88% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.05 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1729 of 24573 codes ever seen in a notice |
| Lead time (signal to tender) | median 238.0 days; middle half 116.0 to 394.0; 93% at least 30 days ahead (n=8878) |
| Real tenders in scope | 230757; caught 12789 (5.5%); missed 217968 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 37003 | 22% (8057) | 4.1% (9521 of 230757) | 1.06 |
| balanced | 730 | 30026 | 30% (8878) | 5.5% (12789 of 230757) | 1.04 |
| wide | 1095 | 23944 | 32% (7641) | 6.0% (13897 of 230757) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30026 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 29% to 30% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 532 of 13999 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.04) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 44304 of 44304 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 238.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-22: before 29% (6116 of 21024), after 31% (2762 of 9002)

## Leakage
- Signals with any linked tender: 13999. Tender on or before the signal (and none after): 502. Same procedure as the signal: 0. Share not ahead: 3.6%.
- Hits inside 7 days: 124 (1.4%). Signals dated by an archive copy or an estimate: 44304. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 24573; already in a notice on or before the signal date: 1729; only ever in awards, direct awards or prior notices (no call): 10574.

## Out of time
- cut 2023-04-22: before 29% (6116 of 21024), after 31% (2762 of 9002). Holds.

## Organisations
- 8444 organisations in the signals, 8423 found as buyers in the corpus (6043 exact name, 3 by name inside name, 10 by key words, 2367 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-26: COMUNE DI ARTA TERME, [roads/bridges] design lot CIG 87717927BF (procedura negoziata per affidamenti sotto soglia): EFFICIENTAMENTO ILLUMINAZIONE PUBBLICA - AFFIDAMENTO SERVIZI DI INGEGNERIA (E49J21000050001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/87717927BF)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for roads, water, land safety, parks or cemeteries, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2023-05-26.  
  **Happened** 2021-07-13, 48 days later: COMUNE DI ARTA TERME, INVESTIMENTI DESTINATI AD OO.PP. IN MATERIA DI EFFICIENTAMENTO ENERGETICO - RIFACIMENTO DI TRATTI DELL'IMPIANTO DI ILLUMINAZIONE PUBBLICA IN COMUNE DI ARTA TERM. [anac:88315498C8](https://dettaglio-cig.anticorruzione.it/cig/88315498C8)
- **Saw** 2021-12-28: COMUNE DI SALANDRA, [land safety] design lot CIG 8806638B92 (affidamento diretto): INCARICO PER DIREZIONE LAVORI E COORDINAMENTO SICURZZA IN FASE DI ESECUZIONE PER I LAVORI DI COMPLETAMENTO PER LA MESSA IN SICUREZZA DELL'AREA A NORD OVEST DEL CENTRO ABITATOO (G23H19000430002:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/8806638B92)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for roads, water, land safety, parks or cemeteries, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2023-12-28.  
  **Happened** 2023-01-26, 394 days later: COMMISSARIO STRAORDINARIO DELEGATO (DPCM DEL 21/01/2011), ACCORDO DI PROGRAMMA FINALIZZATO ALLA PROGRAMMAZIONE E AL FINANZIAMENTO DI INTERVENTI URGENTI E PRIORITARI PER LA MITIGAZIONE DEL RISCHIO IDROGEOLOGICO. PATTO P. [anac:96158892A2](https://dettaglio-cig.anticorruzione.it/cig/96158892A2)
- **Saw** 2022-04-19: COMUNE DI PIEDICAVALLO, [land safety] design lot CIG 9191801225 (affidamento diretto): PROGETTO, DL, COORDINAMENTO SICUREZZA E CRE INTERVENTI DI RIPRISTINO E SISTEMAZIONE IDRAULICA LUNGO IL TORRENTE MOLOGNA (G88H20000690002:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9191801225)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for roads, water, land safety, parks or cemeteries, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2024-04-18.  
  **Happened** 2023-10-30, 559 days later: COMUNE DI PIEDICAVALLO, S.U.A. LAVORI DI RIPRISTINO E SISTEMAZIONE IDRAULICA LUNGO IL TORRENTE MOLOGNA A SEGUITO DEGLI EVENTI ALLUVIONALI - CODICE INTERVENTO REGIONE PIEMONTE BI_A18_71. [anac:A01FFD6233](https://dettaglio-cig.anticorruzione.it/cig/A01FFD6233)
- **Saw** 2023-06-06: AGENZIA INTERREGIONALE PER IL FIUME PO AIPO, [water/sewer] design lot CIG 9865500425 (affidamento diretto): PNRR M2C4-I2.1B SERVIZI D'INGEGNERIA PER INCARICO DI COORDINATORE DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE PER L'INTERVENTO DENOMINATO '(AL-E-1801) - LAVORI DI ADEGUAMENTO IN QUOTA PER RIPRISTINO FRANCO ARGINALE IN SINISTRA (B58H22000100001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9865500425)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for roads, water, land safety, parks or cemeteries, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2025-06-05.  
  **Happened** 2024-01-30, 238 days later: AGENZIA INTERREGIONALE PER IL FIUME PO AIPO, AL-E-1801 - LAVORI DI ADEGUAMENTO IN QUOTA PER RIPRISTINO FRANCOARGINALE IN SINISTRA FIUME TANARO IN LOCALITA' DEPURATORE A MONTEDI FELIZZANO (AL)FINANZIATO DAL. [anac:B02CE99311](https://dettaglio-cig.anticorruzione.it/cig/B02CE99311)
- **Saw** 2023-09-05: COMUNE DI BIANCO, [roads/bridges] design lot CIG 9875753131 (affidamento diretto): PNRR -M2C4I2.1B -AFFIDAMENTO INCARICO DI PROGETTAZIONE DEFINITIVA ED ESECUTIVA CDSP-CDSL-DL-E CERTIFICATO DI REGOLARE ESECUZUINE - LAVORI DI RIPRISTINO FUNZIONALITA STRADA CALVARIO-BIANCO VECCHIO (I37H22002440006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9875753131)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for roads, water, land safety, parks or cemeteries, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2025-09-04.  
  **Happened** 2023-12-30, 116 days later: COMUNE DI BIANCO, PNRR MISSIONE 2 COMPONENTE 4 SUB- INVESTIMENTO 2.1B- MISURE PER LA MITIGAZIONE DEL RISCHIO DI ALLUVIONE E PER LA RIDUZIONE DEL RISCHIO IDROGEOLOGICOLAVORI DI RI. [anac:A03432E71C](https://dettaglio-cig.anticorruzione.it/cig/A03432E71C)

Signals with no tender (false alarms): 2019-01-10 COMUNE DI ZANICA (I68H18000050005:LAVORI); 2021-08-14 COMUNE S GIULIANO DEL SANNIO (E17H21004080001:LAVORI); 2023-02-21 COMUNE DI ALTAVILLA MILICIA (I32C22001240006:LAVORI).
Tenders with no signal (misses): [ted:670775-2026](https://ted.europa.eu/en/notice/-/detail/670775-2026) 2026-09-30; [ted:671554-2026](https://ted.europa.eu/en/notice/-/detail/671554-2026) 2026-09-30; [ted:673514-2026](https://ted.europa.eu/en/notice/-/detail/673514-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.
