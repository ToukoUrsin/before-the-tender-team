# PROVEN: Italy: design approval for a CUP not yet tendered, dates scored 30 days late (stress test)

**Idea.** Stress test of the design-approval rule: every decision is counted as public 30 days after adoption instead of 15.
**Rule.** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Maggioli open-data portal: registers of the decisions of the political bodies (giunta and council: Provvedimenti organi indirizzo politico) of Italian municipalities and provinces

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2186 in the file, 1556 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 325 of 1556 (95% interval 19% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 94%; n=1553) |
| Baseline 2: matched organisations without the signal | 81% (188 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.00 (95% interval 0.98 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.17 (95% interval 1.13 to 1.20) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 822 of 1507 codes ever seen in a notice |
| Lead time (signal to tender) | median 68.0 days; middle half 22.0 to 152.0; 68% at least 30 days ahead (n=325) |
| Real tenders in scope | 4497; caught 385 (8.6%); missed 4112 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1895 | 17% (317) | 6.7% (302 of 4497) | 1.00 |
| balanced | 365 | 1556 | 21% (325) | 8.6% (385 of 4497) | 1.00 |
| wide | 540 | 1225 | 24% (292) | 9.1% (411 of 4497) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1556 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 19% to 23% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 518 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.98 to 1.01) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2186 of 2186 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 68.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-15: before 21% (228 of 1091), after 21% (97 of 465)

## Leakage
- Signals with any linked tender: 518. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (6.5%). Signals dated by an archive copy or an estimate: 2186. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1507; already in a notice on or before the signal date: 822; only ever in awards, direct awards or prior notices (no call): 989.

## Out of time
- cut 2025-01-15: before 21% (228 of 1091), after 21% (97 of 465). Holds.

## Organisations
- 90 organisations in the signals, 90 found as buyers in the corpus (44 exact name, 0 by name inside name, 0 by key words, 46 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-29: COMUNE DI CASALMAGGIORE, RIAPPROVAZIONE PROGETTO ESECUTIVO “RIGENERAZIONE DEL CAMPO SCUOLA DI ATLETICA LEGGERA STRADA BASLENGA, 24 A CASALMAGGIORE (CR)” ED ACCETTAZIONE DEL CONTRIBUTO - CUP: H44H20000530005. (H44H20000530005). [source](https://www.opendata.maggioli.cloud/dataset/6d7e02d4-0351-49f3-bbb4-195bcc800f48/resource/44088349-3516-4122-b278-647bd6e89caf/download/comune-di-casalmaggiore-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2024-10-28.  
  **Happened** 2024-03-29, 152 days later: COMUNE DI CASALMAGGIORE, LAVORI DI RIGENERAZIONE DEL CAMPO SCUOLA DI ATLETICA LEGGERA STRADA BASLENGA, 24 A CASALMAGGIORE (CR) – CODICE CONI: FFTCE. [anac:B1064BB20B](https://dettaglio-cig.anticorruzione.it/cig/B1064BB20B)
- **Saw** 2024-08-09: COMUNE DI MARSALA, LAVORI DI MANUTENZIONE STRAORDINARIA DELL’IMPIANTO DI CLIMATIZZAZIONE PRESSO IL PALAZZO FICI DI VIA XI MAGGIO – CUP:B82B23001160004. APPROVAZIONE AMMINISTRATIVA PROGETTO ESECUTIVO (B82B23001160004). [source](https://www.opendata.maggioli.cloud/dataset/36a087c6-cc79-4274-8761-7284a1684da1/resource/a422efd9-451a-4f42-b016-628a7d0b8cae/download/comune-di-marsala-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2025-08-09.  
  **Happened** 2024-08-20, 11 days later: COMUNE DI MARSALA, LAVORI DI MANUTENZIONE STRAORDINARIA DELL' IMPIANTO DI CLIMATIZZAZIONE PRESSO IL PALAZZO FICI DI VIA XI MAGGIO. [anac:B2CB5A611C](https://dettaglio-cig.anticorruzione.it/cig/B2CB5A611C)
- **Saw** 2025-01-09: COMUNE DI DESENZANO DEL GARDA, APPROVAZIONE PROGETTO ESECUTIVO AMPLIAMENTO SPOGLIATOI CENTRO SPORTIVO DAL MOLIN - CUP I18E22000080004 (I18E22000080004). [source](https://www.opendata.maggioli.cloud/dataset/2e421e4b-abc6-45bc-b08e-ce455f3ccd44/resource/fd81614c-e40b-4f77-ae01-4c858ffe7740/download/comune-di-desenzano-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2026-01-09.  
  **Happened** 2025-03-18, 68 days later: COMUNE DI DESENZANO DEL GARDA, AMPLIAMENTO SPOGLIATOI CENTRO SPORTIVO T. DAL MOLIN | AMPLIAMENTO SPOGLIATO CENTRO SPORTIVO T. DAL MOLIN . [anac:B61B201A1F](https://dettaglio-cig.anticorruzione.it/cig/B61B201A1F)
- **Saw** 2025-01-29: COMUNE DI CAROVIGNO, PROGETTO PER OPERE DI COMPLETAMENTO DELLA PALESTRA DELLA SCUOLA PRIMARIA "FRANCESCO LANZILOTTI" SITA IN VIA SALVATORE QUASIMODO. APPROVAZIONE PROGETTO ESECUTIVO - CUP B91I24000740004 (B91I24000740004). [source](https://www.opendata.maggioli.cloud/dataset/4e2a7dc4-ea1b-4d22-8a1a-cb684b3eb2f2/resource/667ee310-d119-4bff-b065-a8914ab5309a/download/comune-di-carovigno-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2026-01-29.  
  **Happened** 2025-02-20, 22 days later: COMUNE DI CAROVIGNO, AFFIDAMENTO DEI LAVORI DI COMPLETAMENTO DELLA PALESTRA DELLA SCUOLA PRIMARIA FRANCESCO LANZILOTTI SITA IN CAROVIGNO (BR), ALLA VIA SALVATORE QUASIMODO  | LAVORI DI COMPLETAMENTO DELLA PALESTRA DELLA SCUOLA PRIMARIA FRANCESCO LANZILOTTI SITA IN CAROVIGNO (BR), ALLA VIA SALVATORE QUASIMODO. [anac:B5BDE093F8](https://dettaglio-cig.anticorruzione.it/cig/B5BDE093F8)
- **Saw** 2025-05-15: COMUNE DI MARSALA, PN METRO PLUS E CITTÀ MEDIE SUD 2021/2027 - APPROVAZIONE PROGETTO PRELIMINARE DENOMINATO MA_5.4.8.1A “SERVIZI DI ACCOMPAGNAMENTO E FORMAZIONE ON THE JOB NELL’AMBITO DI PROGRAMMI DI VALORIZZAZIONE DEL PATRIMONIO STORICO-CULTURALE E AMBIENTALE DELLA CITTÀ DI MARSALA”. CUP: B82C24000200006 (B82C24000200006). [source](https://www.opendata.maggioli.cloud/dataset/36a087c6-cc79-4274-8761-7284a1684da1/resource/a422efd9-451a-4f42-b016-628a7d0b8cae/download/comune-di-marsala-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2026-05-15.  
  **Happened** 2026-01-27, 257 days later: COMUNE DI MARSALA, COPROGETTAZIONE PROGETTO CODICE MA_5481.A SERVIZI DI ACCOMPAGNAMENTO E FORMAZIONE ON THE JOB NELL'AMBITO DI PROGRAMMI DI VALORIZZAZIONE DEL PATRIMONIO STORICO CULTURALE ED AMBIENTALE DELLA CITTÀ DI MARSALA. [anac:BA225794F8](https://dettaglio-cig.anticorruzione.it/cig/BA225794F8)

Signals with no tender (false alarms): 2023-06-30 COMUNE DI VALMADRERA (G67I21000010006); 2023-07-24 COMUNE DI ACQUAPENDENTE (F43I22000180006); 2023-07-31 COMUNE DI PRIGNANO SULLA SECCHIA (G12F23000100004).
Tenders with no signal (misses): [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
