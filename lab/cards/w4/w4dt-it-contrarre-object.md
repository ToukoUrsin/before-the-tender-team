# PARTIAL: Italy: decision to contract (determina a contrarre) in the officers' register, then the tender

**Idea.** When an Italian town or province signs the decision to contract for a purchase and names no supplier, the competitive procedure for that object follows within weeks.
**Rule.** If a body's register shows a decision to contract (determina a contrarre) that names no supplier, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Maggioli open-data portal: registers of officers' decisions (Provvedimenti dei dirigenti) of 103 Italian municipalities and provinces

**Verdict: PARTIAL.** fails: hit rate (7.6%, 95% interval 7.0% to 8.3% (lower end must reach 10%)); fails: lead time (median 13.0 days (need 30))

| | |
|---|---|
| Signals | 6678 in the file, 6457 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.6%: 493 of 6457 (95% interval 7.0% to 8.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.3% (organisation level; after the signal: 7.6%; n=6457) |
| Baseline 2: matched organisations without the signal | 0.3% (201 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 6.05 (95% interval 4.80 to 7.63) |
| Lift over matched organisations | 26.39 (95% interval 16.65 to 41.82) |
| Lead time (signal to tender) | median 13.0 days; middle half 5.0 to 28.0; 23% at least 30 days ahead (n=493) |
| Real tenders in scope | 5076; caught 596 (12%); missed 4480 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 6552 | 6.0% (396) | 9.1% (461 of 5076) | 8.36 |
| balanced | 60 | 6457 | 7.6% (493) | 12% (596 of 5076) | 6.05 |
| wide | 120 | 6266 | 9.0% (567) | 14% (720 of 5076) | 4.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6457 scoreable signals (need 30)
- FAIL **hit rate**: 7.6%, 95% interval 7.0% to 8.3% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.05 (95% interval 4.80 to 7.63) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.39 (95% interval 16.65 to 41.82) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 6627 of 6678 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 13.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-20: before 7.5% (338 of 4524), after 8.0% (155 of 1933)

## Leakage
- Signals with any linked tender: 666. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 153 (31%). Signals dated by an archive copy or an estimate: 6627. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-20: before 7.5% (338 of 4524), after 8.0% (155 of 1933). Holds.

## Organisations
- 100 organisations in the signals, 100 found as buyers in the corpus (47 exact name, 0 by name inside name, 0 by key words, 53 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-21: COMUNE DI GARBAGNATE MILANESE, INDIZIONE GARA EUROPEA A PROCEDURA APERTA PER L’AFFIDAMENTO IN CONCESSIONE DELLA COMUNITÀ RESIDENZA INTEGRATA CASA LE SCIE - ANNI 2024, 2025, 2026, 2027, 2028 – N. DI GARA 9089930 //COD. CIG 9816907FEB - DETERMINA A CONTRARRE (9816907FEB). [source](https://www.opendata.maggioli.cloud/dataset/f8856e07-ebfe-4d29-971e-ce09f7e517b5/resource/e93c9e4f-1ab4-40a7-9a24-b93d8328d664/download/comune-di-garbagnate-milanese-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If a body's register shows a decision to contract (determina a contrarre) that names no supplier, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2023-08-20.  
  **Happened** 2023-06-26, 5 days later: COMUNE DI GARBAGNATE MILANESE, GARA EUROPEA A PROCEDURA APERTA PER L'AFFIDAMENTO IN CONCESSIONE DELLA COMUNITÀ RESIDENZA INTEGRATA CASA LE SCIE ANNI 2024, 2025, 2026, 2027, 2028 . [anac:9816907FEB](https://dettaglio-cig.anticorruzione.it/cig/9816907FEB)
- **Saw** 2024-12-30: COMUNE DI LIVIGNO, LAVORI DI RIQUALIFICAZIONE CIMITERO SANT’ANNA LOCALITA’ TREPALLE. LOTTO 1. DECISIONE A CONTRATTARE PER AFFIDAMENTO DEI SERVIZI MEDIANTE PROCEDURA APERTA E PROVVEDIMENTI CONSEGUENTI.. [source](https://www.opendata.maggioli.cloud/dataset/1caeff40-f28c-483a-bd79-2dd64fccb6b7/resource/d4ee873b-4b2a-4f8c-a43f-4b4a624e2364/download/comune-di-livigno-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a body's register shows a decision to contract (determina a contrarre) that names no supplier, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2025-02-28.  
  **Happened** 2025-02-13, 45 days later: COMUNE DI LIVIGNO, SERVIZI DI ESUMAZIONE, CREMAZIONE,SMALTIMENTO RIFIUTI DELL'OPERA PUBBLICADENOMINATA RIQUALIFICAZIONE DEL CIMITERO INLOCALITA' SANT'ANNA DI TREPALLE – 1° LOTTO. [anac:B50B9C0C3C](https://dettaglio-cig.anticorruzione.it/cig/B50B9C0C3C)
- **Saw** 2025-11-07: COMUNE DI CASCINA, DECISIONE A CONTRARRE - PROCEDURA DI GARA APERTA EX ART. 71, D.LGS. 36/2023 - SERVIZIO DI RIMOZIONE, AVVIO A RECUPERO/SMALTIMENTO DEI RIFIUTI - AREA VIA DI PETTORI 100 (FOGLIO 3, PARTICELLE 46, 94, 98, 99 E 106).. [source](https://www.opendata.maggioli.cloud/dataset/d89916c3-b1d5-4081-a4c7-63e5ca5bae55/resource/ca5e400b-bf87-46fe-898f-9fc2277bcf33/download/comune-di-cascina-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a body's register shows a decision to contract (determina a contrarre) that names no supplier, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2026-01-06.  
  **Happened** 2025-11-20, 13 days later: COMUNE DI CASCINA, SERVIZIO DI RIMOZIONE, AVVIO A RECUPERO SMALTIMENTO DEI RIFIUTI. [ted:769428-2025](https://ted.europa.eu/en/notice/-/detail/769428-2025)
- **Saw** 2026-03-24: COMUNE DI MARANELLO, AFFIDAMENTO DEL SERVIZIO DI GESTIONE DEI CENTRI ESTIVI RICREATIVI DEL COMUNE DI MARANELLO ANNI 2026-2027-2028: APPROVAZIONE DELLA PROGETTAZIONE E DETERMINAZIONE A CONTRARRE.. [source](https://www.opendata.maggioli.cloud/dataset/0dc3d2f8-0cb2-40fc-ba48-2d4a8038e4e1/resource/b5731a0a-b24b-4272-9b7f-61da1b049df0/download/comune-di-maranello-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a body's register shows a decision to contract (determina a contrarre) that names no supplier, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2026-05-23.  
  **Happened** 2026-03-26, 2 days later: COMUNE DI MARANELLO, GARA EUROPEA A PROCEDURA TELEMATICA APERTA PER L'APPALTO DEL SERVIZIO DI GESTIONE DEI CENTRI ESTIVI RICREATIVI DEL COMUNEDI MARANELLO, ANNI 2026/2028.  | GESTIONE CENTRI ESTIVI RICREATIVI DEL COMUNE DI MARANELLO. [anac:BAFB7298D5](https://dettaglio-cig.anticorruzione.it/cig/BAFB7298D5)
- **Saw** 2026-08-10: COMUNE DI CASTELLARANO, DETERMINAZIONE A CONTRATTARE (ART. 192 TUEL) MUTUO PER LAVORI DI MANUTENZIONE STRAORDINARIA STRADE COMUNALI – PRESTITO ORDINARIO. [source](https://www.opendata.maggioli.cloud/dataset/1e0c984c-3375-477f-8960-434247fb6220/resource/1f6f4a64-84db-411e-995c-9bd6c7f03465/download/comune-di-castellarano-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a body's register shows a decision to contract (determina a contrarre) that names no supplier, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 60 days. Window closes 2026-10-09.  
  **Happened** 2026-09-07, 28 days later: COMUNE DI CASTELLARANO, PROCEDURA TELEMATICA NEGOZIATA, AI SENSI DELL'ARTICOLO 50, COMMA 1, LETTERA C) DEL DECRETO LEGISLATIVO 31 MARZO 2023, N. 36, PER L'AFFIDAMENTO DELLA MANUTENZIONE STRAORDINARIA DELLE STRADE COMUNALI DEL COMUNE DI CASTELLARANO (RE) – 2° SEMESTRE 2026 | CPV 45233141-9 LAVORI DI MANUTENZIONE STRADALE. [anac:BCE19A7C9F](https://dettaglio-cig.anticorruzione.it/cig/BCE19A7C9F)

Signals with no tender (false alarms): 2023-03-06 COMUNE DI VALMADRERA; 2024-05-13 COMUNE DI BUSSOLENGO; 2024-08-02 COMUNE DI CHIAVARI.
Tenders with no signal (misses): [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
