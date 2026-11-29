# PARTIAL: Italy: a regional law reorganises the health service (Marche 2022, Sardinia 2020, Liguria 2025) -> first call of each new body

**Idea.** When a regional law abolishes a health body and founds new ones, the new bodies must tender under their own name; the law names them and their start date months ahead.
**Rule.** If a regional law founds a new health body, expect that body's first call for tenders on TED within 365 days of the start date written in the law.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Regional official bulletins: BUR Marche n. 68 of 11 Aug 2022 (LR 19/2022), BURAS n. 58 of 24 Sep 2020 (LR 24/2020), BUR Liguria n. 16 of 13 Dec 2025 (LR 18/2025)

**Verdict: PARTIAL.** fails: enough signals (5 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.51 (95% interval 0.76 to 3.01) over a baseline of 63%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.49 (95% interval 0.76 to 2.92) over a baseline of 64%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-08-11: before 100% (5 of 5), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 15 in the file, 5 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 5 of 5 (95% interval 57% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 63% (organisation level; after the signal: 100%; n=5) |
| Baseline 2: matched organisations without the signal | 64% (54 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.51 (95% interval 0.76 to 3.01) |
| Lift over matched organisations | 1.49 (95% interval 0.76 to 2.92) |
| Lead time (signal to tender) | median 274.0 days; middle half 236.0 to 288.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 265; caught 41 (15%); missed 224 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the start date we wait for the first call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 6 | 83% (5) | 9.1% (24 of 265) | 1.79 |
| balanced | 365 | 5 | 100% (5) | 15% (41 of 265) | 1.51 |
| wide | 730 | 5 | 100% (5) | 29% (77 of 265) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 5 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 57% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.51 (95% interval 0.76 to 3.01) over a baseline of 63%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.49 (95% interval 0.76 to 2.92) over a baseline of 64%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 274.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-08-11: before 100% (5 of 5), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-08-11: before 100% (5 of 5), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 15 organisations in the signals, 13 found as buyers in the corpus (1 exact name, 0 by name inside name, 4 by key words, 8 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-11: Azienda Sanitaria Territoriale di Ascoli Piceno, New health body founded by regional law; predecessor: ASUR Marche (+ AO Ospedali Riuniti Marche Nord); start 2023-01-01. [source](https://www.grusol.it/informazioni/08-08-22_1.PDF)  
  **Predicted** If a regional law founds a new health body, expect that body's first call for tenders on TED within 365 days of the start date written in the law. Window closes 2024-01-01.  
  **Happened** 2023-05-12, 274 days later: A.S.T. di Ascoli Piceno, affidamento in concessione del servizio di gestione dei bar interni all'A.S.T. di Ascoli Piceno con attività di rivendita di giornali e periodici e fornitura e gestione di distributori automatici di. [ted:284021-2023](https://ted.europa.eu/en/notice/-/detail/284021-2023)
- **Saw** 2022-08-11: Azienda Sanitaria Territoriale di Macerata, New health body founded by regional law; predecessor: ASUR Marche (+ AO Ospedali Riuniti Marche Nord); start 2023-01-01. [source](https://www.grusol.it/informazioni/08-08-22_1.PDF)  
  **Predicted** If a regional law founds a new health body, expect that body's first call for tenders on TED within 365 days of the start date written in the law. Window closes 2024-01-01.  
  **Happened** 2023-04-04, 236 days later: AST MACERATA, Procedura aperta per fornitura in service di emogasanalizzatori con relativo materiale di consumo e sistema di gestione informatica per AST Macerata.. [ted:199867-2023](https://ted.europa.eu/en/notice/-/detail/199867-2023)
- **Saw** 2022-08-11: Azienda Sanitaria Territoriale di Ancona, New health body founded by regional law; predecessor: ASUR Marche (+ AO Ospedali Riuniti Marche Nord); start 2023-01-01. [source](https://www.grusol.it/informazioni/08-08-22_1.PDF)  
  **Predicted** If a regional law founds a new health body, expect that body's first call for tenders on TED within 365 days of the start date written in the law. Window closes 2024-01-01.  
  **Happened** 2023-05-26, 288 days later: Azienda Sanitaria Territoriale di Ancona - in qualità di soggetto avvalso del Soggetto Aggregatore, PROCEDURA APERTA PER FORNITURA E RELATIVI SERVIZI, TRAMITE ACCORDI QUADRO, DI OSSIGENOTERAPIA E VENTILOTERAPIA PER LE NECESSITA’ DELLA REGIONE MARCHE. [ted:313444-2023](https://ted.europa.eu/en/notice/-/detail/313444-2023)
- **Saw** 2022-08-11: Azienda Sanitaria Territoriale di Fermo, New health body founded by regional law; predecessor: ASUR Marche (+ AO Ospedali Riuniti Marche Nord); start 2023-01-01. [source](https://www.grusol.it/informazioni/08-08-22_1.PDF)  
  **Predicted** If a regional law founds a new health body, expect that body's first call for tenders on TED within 365 days of the start date written in the law. Window closes 2024-01-01.  
  **Happened** 2023-03-06, 207 days later: Azienda Sanitaria Territoriale di fermo, procedura aperta ex art. 60 D.lgs. 50/2016, espletata in modalità telematica, finalizzata all’affidamento dei servizi di guardia attiva medica pediatrica per le esigenze dell’AST di Fermo. [ted:134842-2023](https://ted.europa.eu/en/notice/-/detail/134842-2023)
- **Saw** 2022-08-11: Azienda Sanitaria Territoriale di Pesaro e Urbino, New health body founded by regional law; predecessor: ASUR Marche (+ AO Ospedali Riuniti Marche Nord); start 2023-01-01. [source](https://www.grusol.it/informazioni/08-08-22_1.PDF)  
  **Predicted** If a regional law founds a new health body, expect that body's first call for tenders on TED within 365 days of the start date written in the law. Window closes 2024-01-01.  
  **Happened** 2023-12-08, 484 days later: Azienda Sanitaria Territoriale (AST) Pesaro e Urbino, Procedura aperta, in modalità telematica, finalizzata all’affidamento suddiviso in lotti del servizio medico ed infermieristico per la copertura di turni presso le UOC di questa AST e la Casa Circonda. [ted:742803-2023](https://ted.europa.eu/en/notice/-/detail/742803-2023)
Tenders with no signal (misses): [ted:820813-2026](https://ted.europa.eu/en/notice/-/detail/820813-2026) 2026-11-26; [ted:819946-2026](https://ted.europa.eu/en/notice/-/detail/819946-2026) 2026-11-25; [ted:816680-2026](https://ted.europa.eu/en/notice/-/detail/816680-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
