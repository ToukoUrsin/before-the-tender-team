# PARTIAL: Italy: the town executive approves a design (CUP quoted), then the works tender with that code

**Idea.** The town executive (giunta) approves the feasibility, final or executive design of a work and quotes its CUP project code: the tender carrying that CUP follows.
**Rule.** If a giunta or council decision approves a design and quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Maggioli open-data portal: registers of the decisions of the political bodies (giunta and council: Provvedimenti organi indirizzo politico) of Italian municipalities and provinces

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (415 of 1066 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 95%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (30% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 2776 in the file, 2076 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 509 of 2076 (95% interval 23% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 95%; n=2074) |
| Baseline 2: matched organisations without the signal | 83% (186 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 1.13 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1196 of 2081 codes ever seen in a notice |
| Lead time (signal to tender) | median 56.0 days; middle half 22.0 to 129.0; 68% at least 30 days ahead (n=509) |
| Real tenders in scope | 4698; caught 545 (12%); missed 4153 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2434 | 21% (503) | 9.7% (457 of 4698) | 1.00 |
| balanced | 365 | 2076 | 25% (509) | 12% (545 of 4698) | 1.00 |
| wide | 540 | 1671 | 28% (460) | 12% (579 of 4698) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2076 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 23% to 26% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 415 of 1066 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2776 of 2776 dates are estimates; scored 15 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 30% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 56.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-28: before 25% (365 of 1459), after 23% (144 of 617)

## Leakage
- Signals with any linked tender: 1066. Tender on or before the signal (and none after): 316. Same procedure as the signal: 0. Share not ahead: 30%.
- Hits inside 7 days: 45 (8.8%). Signals dated by an archive copy or an estimate: 2776. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2081; already in a notice on or before the signal date: 1196; only ever in awards, direct awards or prior notices (no call): 1015.

## Out of time
- cut 2024-12-28: before 25% (365 of 1459), after 23% (144 of 617). Holds.

## Organisations
- 92 organisations in the signals, 92 found as buyers in the corpus (44 exact name, 0 by name inside name, 0 by key words, 48 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-12: COMUNE DI ORISTANO, PROGRAMMA DI RIGENERAZIONE URBANA ORISTANO - "RIQUALIFICAZIONE NEL COMPENDIO EX ASILO SANCTI ANTONII" - LAVORI DI "INTERVENTI VOLTI ALL’OTTENIMENTO DEL C.P.I. E PER LA SICUREZZA DEL COMPENDIO EX ASILO SANCTI ANTONII – 2° LOTTO FUNZIONALE". APPROVAZIONE DEL PROGETTO DI FATTIBILITA’ TECNICA ECONOMICA- (H19J21002370001). [source](https://www.opendata.maggioli.cloud/dataset/89206bbe-21e9-4846-9655-379875c4d979/resource/6de013b3-9713-434f-8e72-69e8cd7ab617/download/comune-di-oristano-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 365 days. Window closes 2024-05-11.  
  **Happened** 2023-07-07, 56 days later: COMUNE DI ORISTANO, AFFIDAMENTO DEI LAVORI DI RIQUALIFICAZIONE NEL COMPENDIO EX ASILO SANCTI ANTONII IN ORISTANO | AFFIDAMENTO LAVORI DI RIQUALIFICAZIONE NEL COMPENDIO EX ASILO SANCTI ANTONII - LOTTO 1. [anac:99498392E4](https://dettaglio-cig.anticorruzione.it/cig/99498392E4)
- **Saw** 2023-08-15: COMUNE DI CASCINA, PNRR MISSIONE M5C2I2.3 - PINQUA REGIONE TOSCANA – PROGETTO FINANZIATO DALL’UNIONE EUROPEA NEXTGENERATIONEU- PROGETTO C.A.S.C.I.N.A. – “COMUNITÀ D’AREA E SERVIZI DI COOPERAZIONE INTERCOMUNALE PER UN NUOVO ABITARE” - PINQUA 2° LOTTO: MANUTENZIONE N. 6 APPARTAMENTI VIA NAZARIO SAURO 12 - CUP: C53D21001 (C53D21001060001). [source](https://www.opendata.maggioli.cloud/dataset/411ab3a9-e6ff-4730-806f-a5eeb66f04eb/resource/79eb5677-ec04-469a-b79f-1531451756f6/download/comune-di-cascina-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 365 days. Window closes 2024-08-14.  
  **Happened** 2023-12-22, 129 days later: COMUNE DI CASCINA, PINQUA 9^ LOTTO: RECUPERO E RIFUNZIONALIZZAZIONE APPARTAMENTI VIALE II GIUGNO, 1. [anac:A01A3A1ABA](https://dettaglio-cig.anticorruzione.it/cig/A01A3A1ABA)
- **Saw** 2023-10-11: COMUNE DI DESENZANO DEL GARDA, APPROVAZIONE DEL PROGETTO DEFINITIVO DELL'OPERA PUBBLICA "LAVORI DI AMPLIAMENTO PASSEGGIATA A LAGO PROSPICIENTE VIA C. BATTISTI (TRATTO DA VIA RIVE A VIALE GRAMSCI)" CUP C17H22001540006 (C17H22001540006). [source](https://www.opendata.maggioli.cloud/dataset/e9aa2cf6-3c34-46ce-bb96-330a7f6d2030/resource/7bbd81e2-0e84-4eac-8f35-c4227f397cba/download/comune-di-desenzano-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 365 days. Window closes 2024-10-10.  
  **Happened** 2024-06-10, 243 days later: AUTORITA DI BACINO LAGHI GARDA E IDRO, LAVORI DI AMPLIAMENTO PASSEGGIATA A LAGO PROSPICIENTEVIA C. BATTISTI (TRATTO DA VIA RIVE A VIA GRAMSCI). [anac:B20847E83D](https://dettaglio-cig.anticorruzione.it/cig/B20847E83D)
- **Saw** 2024-07-11: COMUNE DI MARANO PRINCIPATO, APPROVAZIONE PROGETTO PER “SERVIZI INTEGRATI DI RACCOLTA DIFFERENZIATA DEI RIFIUTI CON SISTEMA "PORTA A PORTA'' E DEI SERVIZI COMPLEMENTARI RELATIVI ALL’IGIENE AMBIENTALE NEL TERRITORIO DEL COMUNE DI MARANO PRINCIPATO (CS) - CUP: E49I12000360004 (E49I12000360004). [source](https://www.opendata.maggioli.cloud/dataset/6f3bd7b2-440b-418b-8ffe-3b49a90759fb/resource/4107c9f4-80c0-4e53-9d9f-ab635a390c1f/download/comune-di-marano-principato-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 365 days. Window closes 2025-07-11.  
  **Happened** 2024-08-02, 22 days later: COMUNE DI MARANO PRINCIPATO, SERVIZI INTEGRATI DI RACCOLTA DIFFERENZIATA DEI RIFIUTI CON SISTEMA PORTA A PORTA E DEI SERVIZI COMPLEMENTARI RELATIVI ALL'IGIENE AMBIENTALE NEL TERRITORIO DEL COMUNE DI MARANO PRINCIPATO (CS). [anac:B2AA9F3584](https://dettaglio-cig.anticorruzione.it/cig/B2AA9F3584)
- **Saw** 2024-09-19: COMUNE DI OSIO SOTTO, PNRR – M4C1 - INV. 1.1: "PIANO PER ASILI NIDO E SCUOLE DELL’INFANZIA E SERVIZI DI EDUCAZIONE E CURA PER LA PRIMA INFANZIA" - REALIZZAZIONE DI UN ASILO NIDO ALL'INTERNO DEGLI SPAZI DEL CENTRO SOCIALE – APPROVAZIONE PROGETTO DEFINITIVO-ESECUTIVO – CUP: J45E24000040001 . (J45E24000040001). [source](https://www.opendata.maggioli.cloud/dataset/f5cf9ff7-3886-4bc0-81c3-2d571121f0e1/resource/42a16db9-ba6e-476c-843c-f67bfea818fd/download/comune-di-osio-sotto-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 365 days. Window closes 2025-09-19.  
  **Happened** 2024-09-26, 7 days later: PROVINCIA DI BERGAMO, REALIZZAZIONE DI UN ASILO NIDO ALL'INTERNO DEGLI SPAZI DEL CENTRO SOCIALE IN VIA LIBERTÀ. CODICE CUP J45E24000040001  | REALIZZAZIONE DI UN ASILO NIDO ALL'INTERNO DEGLI SPAZI DEL CENTRO SOCIALE IN VIA LIBERTÀ.. [anac:B33334EF13](https://dettaglio-cig.anticorruzione.it/cig/B33334EF13)

Signals with no tender (false alarms): 2023-06-15 COMUNE DI VALMADRERA (G67I21000010006); 2023-04-08 COMUNE DI LAVAGNA (E88D22000050003); 2023-11-12 COMUNE DI PRIGNANO SULLA SECCHIA (G15F23000300004).
Tenders with no signal (misses): [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
