# DEAD: Italy: the town executive gives the direction to procure (atto di indirizzo), then the tender

**Idea.** Before the officer can sign the decision to contract, the executive often votes a direction: "tender the school canteen service". That vote is public weeks earlier.
**Rule.** If a giunta or council decision gives a direction or authorisation to procure (atto di indirizzo, indirizzi, autorizzazione) for a named service, supply or work, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Maggioli open-data portal: registers of the decisions of the political bodies (giunta and council: Provvedimenti organi indirizzo politico) of Italian municipalities and provinces

**Verdict: DEAD.** almost never followed by a tender: 2.4% of 426, interval tops out at 4.3%

| | |
|---|---|
| Signals | 489 in the file, 426 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.4%: 10 of 426 (95% interval 1.3% to 4.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.0% (organisation level; after the signal: 2.4%; n=426) |
| Baseline 2: matched organisations without the signal | 0.1% (185 control organisations) |
| Same organisations, same length of time just before the signal | 1.9% |
| Lift over random days | 2.21 (95% interval 0.75 to 6.46) |
| Lift over matched organisations | 9.55 (95% interval 1.35 to 67.74) |
| Lead time (signal to tender) | median 51.5 days; middle half 20.2 to 100.0; 50% at least 30 days ahead (n=10) |
| Real tenders in scope | 4372; caught 21 (0.5%); missed 4351 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 459 | 2.0% (9) | 0.3% (14 of 4372) | 3.33 |
| balanced | 180 | 426 | 2.4% (10) | 0.5% (21 of 4372) | 2.21 |
| wide | 365 | 352 | 5.1% (18) | 0.6% (26 of 4372) | 4.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 426 scoreable signals (need 30)
- FAIL **hit rate**: 2.4%, 95% interval 1.3% to 4.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.21 (95% interval 0.75 to 6.46) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.55 (95% interval 1.35 to 67.74) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 489 of 489 dates are estimates; scored 15 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 51.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-01: before 2.0% (6 of 298), after 3.1% (4 of 128)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (20%). Signals dated by an archive copy or an estimate: 489. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-01: before 2.0% (6 of 298), after 3.1% (4 of 128). Holds.

## Organisations
- 83 organisations in the signals, 83 found as buyers in the corpus (39 exact name, 0 by name inside name, 0 by key words, 44 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-25: COMUNE DI TEGGIANO, SERVIZIO DI RACCOLTA DIFFERENZIATA E TRASPORTO DEI RIFIUTI SOLIDI URBANI, SERVIZI COMPLEMENTARI DI IGIENE URBANA E GESTIONE CENTRO RACCOLTA COMUNALE. DIRETTIVE ED INDIRIZZI GARA DI APPALTO.. [source](https://www.opendata.maggioli.cloud/dataset/4c0fb665-e57f-499f-8b94-ba05f682a3fa/resource/17d234a5-339c-4e16-a960-fef9b50325f4/download/comune-di-teggiano-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision gives a direction or authorisation to procure (atto di indirizzo, indirizzi, autorizzazione) for a named service, supply or work, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 180 days. Window closes 2023-07-24.  
  **Happened** 2023-04-26, 91 days later: COMUNE DI TEGGIANO, SERVIZIO DI RACCOLTA DIFFERENZIATA E TRASPORTO DEI RIFIUTI SOLIDI URBANI, SERVIZI COMPLEMENTARI DI IGIENE URBANA E GESTIONE CENTRO RACCOLTA COMUNALE. [anac:96382149CC](https://dettaglio-cig.anticorruzione.it/cig/96382149CC)
- **Saw** 2023-02-10: COMUNE DI FORMIGINE, CONCESSIONE DEL SERVIZIO DI SOMMINISTRAZIONE DI BEVANDE E ALIMENTI (PICCOLA RISTORAZIONE) E ORGANIZZAZIONE DI ATTIVITÀ SOCIO-AGGREGATIVE PRESSO I LOCALI DENOMINATI “EX BAR DEI TIGLI”. LINEE DI INDIRIZZO AL FINE DI PROCEDERE AI SENSI DELL’ARTICOLO 63, COMMA 2 DEL D.LGS. 50/2016.. [source](https://www.opendata.maggioli.cloud/dataset/818f6cd9-26eb-4901-9b3d-829bd689347a/resource/bd7b7822-6245-4b6b-8880-7a45797678ed/download/comune-di-formigine-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision gives a direction or authorisation to procure (atto di indirizzo, indirizzi, autorizzazione) for a named service, supply or work, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 180 days. Window closes 2023-08-09.  
  **Happened** 2023-02-15, 5 days later: COMUNE DI FORMIGINE, CONCESSIONE DEI SERVIZIO DI SOMMINISTRAZIONE DI BEVANDE E ALIMENTI (PICCOLA RISTORAZIONE) E ORGANIZZAZIONE DI ATTIVITÀ SOCIO AGGREGATIVE PRESSO I LOCALI DENOMINATI 'EX BAR DEI TIGLI'.. [anac:964635257E](https://dettaglio-cig.anticorruzione.it/cig/964635257E)
- **Saw** 2024-02-07: COMUNE DI BUSSOLENGO, GESTIONE DELLA GARA D’APPALTO DEL SERVIZIO DI RISTORAZIONE DEL COMUNE DI BUSSOLENGO E DELL’IPAB CENTRO ANZIANI DI BUSSOLENGO. APPROVAZIONE ACCORDO. INDIRIZZI GESTIONALI.. [source](https://www.opendata.maggioli.cloud/dataset/76fef09e-b9c8-4f39-ae68-9daa02a3e360/resource/bebae63e-2572-43d9-b611-cd7d4ea1b9eb/download/comune-di-bussolengo-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision gives a direction or authorisation to procure (atto di indirizzo, indirizzi, autorizzazione) for a named service, supply or work, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 180 days. Window closes 2024-08-05.  
  **Happened** 2024-05-27, 110 days later: Centrale di Committenza di Bussolengo e Comuni Convenzionati, Servizio di refezione scolastica fornitura e distribuzione pasti CER fornitura pasti servizio assistenza domiciliare servizio ristorazione Ipab Centro Anziani di Bussolengo. [ted:310916-2024](https://ted.europa.eu/en/notice/-/detail/310916-2024)
- **Saw** 2024-11-01: COMUNE DI BESANA IN BRIANZA, ATTO DI INDIRIZZO PER L'INDIZIONE DI PROCEDURA DI GARA PER LA PULIZIA DEGLI IMMOBILI COMUNALI DAL 20/01/2025 AL 19/01/2027, RISERVATA ALLE COOPERATIVE SOCIALI DI TIPO “B”. [source](https://www.opendata.maggioli.cloud/dataset/71e6b91a-401c-4ffd-a3ac-1e400f61d7d0/resource/65715f68-4ff5-4de0-8373-1e3a918752e5/download/comune-di-besana-in-brianza-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision gives a direction or authorisation to procure (atto di indirizzo, indirizzi, autorizzazione) for a named service, supply or work, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 180 days. Window closes 2025-04-30.  
  **Happened** 2024-11-20, 19 days later: COMUNE DI BESANA IN BRIANZA, SERVIZIO DI PULIZIA DEGLI EDIFICI COMUNALI DAL 20/01/2025 AL 19/01/2027. PROCEDURA NEGOZIATA RISERVATA ALLE COOPERATIVE SOCIALI DI TIPO B AI SENSI DELL'ART 61 DEL D.LGS. 36/2023, DELLA L. 381/1991 . [anac:B4271CBE7D](https://dettaglio-cig.anticorruzione.it/cig/B4271CBE7D)
- **Saw** 2025-05-30: COMUNE DI ALBENGA, ATTIVAZIONE DELLA PROCEDURA PER L’AFFIDAMENTO DELL’APPALTO PER LA FORNITURA E POSA IN OPERA DI PARCOMETRI E DEI SERVIZI DI TELECONTROLLO, GESTIONE INCASSI E MANUTENZIONE ORDINARIA E STRAORDINARIA PER ANNI CINQUE, RINNOVABILE PER ANNI DUE - APPROVAZIONE ATTO DI INDIRIZZO.. [source](https://www.opendata.maggioli.cloud/dataset/74596c13-8227-4599-b82e-e9948fc88973/resource/8e104b70-347e-46ed-9370-0dfe0e73e041/download/comune-di-albenga-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision gives a direction or authorisation to procure (atto di indirizzo, indirizzi, autorizzazione) for a named service, supply or work, expect a competitive procedure of the same body with the same object words in the national contract register (ANAC) within 180 days. Window closes 2025-11-26.  
  **Happened** 2025-06-25, 26 days later: Comune di Albenga, AFFIDAMENTO DELLA FORNITURA E POSA IN OPERA DI PARCOMETRI E DEI SERVIZI DI TELECONTROLLO, GESTIONE INCASSI E MANUTENZIONE ORDINARIA E STRAORDINARIA. GARA ESPERITA MEDIANTE PROCEDURA APERTA AI SENSI DEGLI ARTT. 14 E 71 DEL D.LGS 36/2023 MEDIANTE AGGIUDICAZIONE CON IL CRITERIO DELL’OFFERTA ECONOMICAMENTE PIÙ VANTAGGIOSA, AI SENSI DELL’ART. 108 DEL CODICE DEI CONTRATTI. [ted:410122-2025](https://ted.europa.eu/en/notice/-/detail/410122-2025)

Signals with no tender (false alarms): 2023-01-26 COMUNE DI VALMADRERA; 2024-10-12 COMUNE DI LAVAGNA; 2024-08-08 COMUNE DI CHIAVARI.
Tenders with no signal (misses): [anac:BD95676121](https://dettaglio-cig.anticorruzione.it/cig/BD95676121) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29; [ted:750795-2026](https://ted.europa.eu/en/notice/-/detail/750795-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
