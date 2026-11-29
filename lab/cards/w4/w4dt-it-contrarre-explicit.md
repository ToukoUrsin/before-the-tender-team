# PARTIAL: Italy: decision to contract that names an open or negotiated procedure, then the tender

**Idea.** The decision to contract already says "open procedure" or "negotiated procedure": the call for that object follows.
**Rule.** If the decision to contract names a competitive procedure (aperta, negoziata, ristretta, RDO, gara), expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Maggioli open-data portal: registers of officers' decisions (Provvedimenti dei dirigenti) of 103 Italian municipalities and provinces

**Verdict: PARTIAL.** fails: lead time (median 13.0 days (need 30))

| | |
|---|---|
| Signals | 1711 in the file, 1641 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 251 of 1641 (95% interval 14% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.2% (organisation level; after the signal: 15%; n=1641) |
| Baseline 2: matched organisations without the signal | 0.3% (191 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 6.95 (95% interval 4.94 to 9.79) |
| Lift over matched organisations | 44.12 (95% interval 19.29 to 100.92) |
| Lead time (signal to tender) | median 13.0 days; middle half 5.0 to 27.0; 22% at least 30 days ahead (n=251) |
| Real tenders in scope | 4973; caught 330 (6.6%); missed 4643 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1672 | 12% (207) | 5.2% (259 of 4973) | 8.96 |
| balanced | 60 | 1641 | 15% (251) | 6.6% (330 of 4973) | 6.95 |
| wide | 120 | 1576 | 18% (282) | 8.1% (402 of 4973) | 4.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1641 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 14% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.95 (95% interval 4.94 to 9.79) over a baseline of 2.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 44.12 (95% interval 19.29 to 100.92) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1695 of 1711 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 13.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-24: before 15% (171 of 1150), after 16% (80 of 491)

## Leakage
- Signals with any linked tender: 333. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 83 (33%). Signals dated by an archive copy or an estimate: 1695. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-24: before 15% (171 of 1150), after 16% (80 of 491). Holds.

## Organisations
- 94 organisations in the signals, 94 found as buyers in the corpus (42 exact name, 0 by name inside name, 0 by key words, 52 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-03: COMUNE DI MARSALA, PROCEDURA NEGOZIATA SENZA PUBBLICAZIONE DI BANDO, AI SENSI DELL’ART. 76 DEL D.LGS. 36/2023, PER L’AFFIDAMENTO DEL SERVIZIO DI CONFERIMENTO NELL'AMBITO DEL TERRITORIO DELLA REGIONE SICILIA, DI RIFIUTI ORGANICI BIODEGRADABILI DI CUCINE E MENSE (UMIDO), (CER 20.01.08) PROVENIENTI DALLA RACCOLTA DIFFERE. [source](https://www.opendata.maggioli.cloud/dataset/16c62546-02a5-4610-8c4a-8dee4fb6d582/resource/9741a2b7-5fd6-4382-93a6-0913ea5d5f5a/download/comune-di-marsala-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If the decision to contract names a competitive procedure (aperta, negoziata, ristretta, RDO, gara), expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2024-06-02.  
  **Happened** 2024-04-30, 27 days later: COMUNE DI MARSALA, PROCEDURA NEGOZIATA SENZA PUBBLICAZIONE DI BANDO, AI SENSI DELL'AT. 76 DEL D.LGS. 36/2023, PER L'AFFIDAMENTO DEL SERVIZIO DI CONFERIMENTO NELL'AMBITO DEL TERRITORIO DELLAREGIONE SICILIA, DI RIFIUTI ORGANICI BIODEGRADABILI DI CUCINE E MENSECOD. CER 20.01.08 PROVENIENTI DALLA RACCOLTA DIFFERENZIATA PORTA APORTA DEL COMUNE DI MARSALA, COMPRESO LO SMALTIMENTO DEI SOVVALLIIN QUALSIASI PROPORZIONE ANNO 2024.. [anac:B177F456C0](https://dettaglio-cig.anticorruzione.it/cig/B177F456C0)
- **Saw** 2024-05-09: COMUNE DI SESTO FIORENTINO, PROCEDURA APERTA AI SENSI DELL’ART. 182 DEL D.LGS. N. 36/2023 IN MODALITÀ TELEMATICA PER L’AFFIDAMENTO IN CONCESSIONE QUINQUENNALE DEL SERVIZIO DI RIMOZIONE, BLOCCO, TRASPORTO, CUSTODIA E RESTITUZIONE DEI VEICOLI AI SENSI DELL’ARTICOLO 159 DEL D.LGS 285/1992 “CODICE DELLA STRADA” NEL TERRITORIO DEL . [source](https://www.opendata.maggioli.cloud/dataset/1eb85812-f486-4bed-b171-44ecc9b8bdab/resource/bfe3f82b-6371-421e-bdf8-0550fc3d6015/download/comune-sesto-fiorentino-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If the decision to contract names a competitive procedure (aperta, negoziata, ristretta, RDO, gara), expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2024-07-08.  
  **Happened** 2024-05-14, 5 days later: COMUNE DI SESTO FIORENTINO - Polizia Municipale, Concessione quinquennale del servizio di rimozione, blocco, trasporto, custodia e restituzione dei veicoli ai sensi dell’articolo 159 del D. Lgs. 285 1992 “Codice della strada” nel territorio del Comune di Sesto Fiorentino. [ted:283579-2024](https://ted.europa.eu/en/notice/-/detail/283579-2024)
- **Saw** 2026-05-14: COMUNE DI CHIAVARI, PROCEDURA APERTA TELEMATICA PER L’AFFIDAMENTO DI UN ACCORDO QUADRO PER SERVIZI SOCIOEDUCATIVI, RICREATIVI E ASSISTENZIALI, PER UN PERIODO DI VALIDITÀ DI 48 MESI. APPROVAZIONE ATTI DI GARA E AVVIO PROCEDURA. [source](https://www.opendata.maggioli.cloud/dataset/548856b4-da02-494f-a5f7-687f219634ce/resource/d48df374-b116-4ebb-825e-bc43e78a985e/download/open-data-comune-di-chiavari-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If the decision to contract names a competitive procedure (aperta, negoziata, ristretta, RDO, gara), expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2026-07-13.  
  **Happened** 2026-05-27, 13 days later: COMUNE DI CHIAVARI, PROCEDURA APERTA TELEMATICA PER L'AFFIDAMENTO DI UN ACCORDO QUADRO PER LO SVOLGIMENTO DEL SERVIZIO INTEGRATO DI ASSISTENZA DOMICILIARE, FORNITURA PASTI A DOMICILIO E TELEASSISTENZA A FAVORE DI PERSONE ANZIANE E SOGGETTI IN CONDIZIONE DI FRAGILITÀ DELL' AMBITO TERRITORIALE SOCIALE N.15 PER UN PERIODO DI VALIDITÀ DI 48 MESI. [anac:BBC99663AD](https://dettaglio-cig.anticorruzione.it/cig/BBC99663AD)
- **Saw** 2026-06-25: COMUNE DI FORMIGINE, AFFIDAMENTO SOTTO SOGLIA COMUNITARIA DELLA FORNITURA E POSA DI N.1 CASA DELL’ACQUA E DI N.6 EROGATORI PER LE SEDI COMUNALI E SUCCESSIVE MANUTENZIONI E MANUTENZIONE DI N. 27 EROGATORI GIA’ INSTALLATI PRESSO LE SCUOLE DEL TERRITORIO COMUNALE - DETERMINA INDIZIONE PROCEDURA NEGOZIATA SENZA BANDO. [source](https://www.opendata.maggioli.cloud/dataset/28d1a72e-60cd-435e-a4ae-2448809fe27e/resource/5324fe28-952f-4a03-b860-a0687efc7fec/download/comune-di-formigine-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If the decision to contract names a competitive procedure (aperta, negoziata, ristretta, RDO, gara), expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2026-08-24.  
  **Happened** 2026-08-04, 40 days later: COMUNE DI FORMIGINE, FORNITURA E POSA DI N.1 CASA DELL'ACQUA E DI N.6 EROGATORI PER LE SEDI COMUNALI E SUCCESSIVE MANUTENZIONI E MANUTENZIONE DI N. 27 EROGATORI GIA' INSTALLATI PRESSO LE SCUOLE DEL TERRITORIO COMUNALE | FORNITURA, POSA E MANUTENZIONE EROGATORI ACQUA. [anac:BC9D30BFC2](https://dettaglio-cig.anticorruzione.it/cig/BC9D30BFC2)
- **Saw** 2026-07-22: COMUNE DI SESTO FIORENTINO, ACCORDO QUADRO PER LA SOMMINISTRAZIONE DI PERSONALE EDUCATIVO A TEMPO DETERMINATO PRESSO I NIDI D’INFANZIA COMUNALI A GESTIONE DIRETTA - DETERMINA A CONTRATTARE. [source](https://www.opendata.maggioli.cloud/dataset/1eb85812-f486-4bed-b171-44ecc9b8bdab/resource/bfe3f82b-6371-421e-bdf8-0550fc3d6015/download/comune-sesto-fiorentino-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If the decision to contract names a competitive procedure (aperta, negoziata, ristretta, RDO, gara), expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2026-09-20.  
  **Happened** 2026-07-24, 2 days later: COMUNE DI SESTO FIORENTINO - Servizi Demografici e alla Persona, Gara europea a procedura aperta per l’affidamento di accordo quadro per la fornitura di personale educativo con contratto di somministrazione di lavoro a tempo determinato per sostituzioni presso gli asili nido comunali a gestione diretta. [ted:512952-2026](https://ted.europa.eu/en/notice/-/detail/512952-2026)

Signals with no tender (false alarms): 2023-07-07 COMUNE DI VALMADRERA; 2024-12-24 UNIONE TRESINARO SECCHIA; 2023-09-15 COMUNE DI MARSALA (A00C9EE40F).
Tenders with no signal (misses): [anac:BD95676121](https://dettaglio-cig.anticorruzione.it/cig/BD95676121) 2026-10-30; [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
