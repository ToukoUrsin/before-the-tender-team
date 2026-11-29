# PROVEN: Italy: an officer approves a design for a CUP not yet tendered, then the tender with that code

**Idea.** Same as the officers design-approval rule, but only for project codes that have not appeared in any competitive procedure up to the signal day.
**Rule.** If an officer's decision approves a definitive or executive design and quotes a CUP that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that CUP within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Maggioli open-data portal: registers of officers' decisions (Provvedimenti dei dirigenti) of 103 Italian municipalities and provinces

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 233 in the file, 200 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 51 of 200 (95% interval 20% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 88%; n=200) |
| Baseline 2: matched organisations without the signal | 79% (119 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 0.99 (95% interval 0.93 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.12 (95% interval 1.02 to 1.22) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 131 of 195 codes ever seen in a notice |
| Lead time (signal to tender) | median 43.0 days; middle half 11.5 to 84.0; 61% at least 30 days ahead (n=51) |
| Real tenders in scope | 2637; caught 45 (1.7%); missed 2592 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 219 | 19% (41) | 1.3% (34 of 2637) | 0.98 |
| balanced | 180 | 200 | 26% (51) | 1.7% (45 of 2637) | 0.99 |
| wide | 365 | 162 | 31% (50) | 1.9% (51 of 2637) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 200 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 20% to 32% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 68 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.93 to 1.07) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 233 of 233 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-27: before 29% (41 of 141), after 17% (10 of 59)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 2.9%.
- Hits inside 7 days: 8 (16%). Signals dated by an archive copy or an estimate: 233. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 195; already in a notice on or before the signal date: 131; only ever in awards, direct awards or prior notices (no call): 127.

## Out of time
- cut 2025-06-27: before 29% (41 of 141), after 17% (10 of 59). Holds.

## Organisations
- 44 organisations in the signals, 44 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 26 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-29: COMUNE DI ORISTANO, PROGRAMMA DI RIGENERAZIONE URBANA - PROGETTO DI RIQUALIFICAZIONE URBANA CENTRO STORICO ORISTANO - APPROVAZIONE PROGETTO ESECUTIVO REDATO DAL RTP ING. [name removed] – GEOL. [name removed] . CUP: H17H21001540001 - CIG: 9477619A9C (H17H21001540001). [source](https://www.opendata.maggioli.cloud/dataset/b13ba623-d401-4e9e-8ba7-eedc8645101b/resource/bbf32677-ef07-4f72-922a-0f9b1264ca13/download/comune-di-oristano-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that CUP within 180 days. Window closes 2023-12-26.  
  **Happened** 2023-07-04, 5 days later: COMUNE DI ORISTANO, PNRR - PROGRAMMA DI RIGENERAZIONE URBANA ORISTANO - AFFIDAMENTO LAVORI DI RIQUALIFICAZIONE URBANA CENTRO STORICO ORISTANO. [anac:9928580B66](https://dettaglio-cig.anticorruzione.it/cig/9928580B66)
- **Saw** 2024-12-25: COMUNE DI BITONTO, PNRR – M5C2I2.3 – “PROGRAMMA INNOVATIVO QUALITÀ DELL’ABITARE” (PINQUA) – PROGETTO DEL COMUNE DI BITONTO “VIVERE DI CITTÀ: DALLA SCUOLA MATERNA PUBBLICA AL VERDE URBANO - COSTRUZIONE DI NUOVA SCUOLA PER L’INFANZIA IN VIA MICHELANGELO E REALIZZAZIONE DI PARCO URBANO IN VIA TRAIANA” – CUP D51B180011300 (D51B18001130004). [source](https://www.opendata.maggioli.cloud/dataset/82696da4-c7fb-4a7d-9706-ad07115d39d8/resource/d9c2700a-6ac5-48f1-86e8-b949495048ad/download/comune-di-bitonto-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that CUP within 180 days. Window closes 2025-06-23.  
  **Happened** 2025-02-06, 43 days later: COMUNE DI BITONTO, PROCEDURA APERTA AI SENSI DELL'ART. 71 DEL D. LGS. N. 36/2023 CON IL CRITERIO DELL'OFFERTA ECONOMICAMENTE PIÙ VANTAGGIOSA PER L'AFFIDAMENTO DEL SERVIZIO DI DIREZIONE DEI LAVORI E COORDINAMENTO DELLA SICUREZZA IN FASE DI ESECUZIONE NELL'AMBITO DEL PNRR – M5C2I2.3 – PROGRAMMA INNOVATIVO QUALITÀ DELL'ABITARE (PINQUA) – PROGETTO DEL COMUNE DI BITONTO VIVERE DI CITTÀ: DALLA SCUOLA MATERNA PUBBLICA AL VERDE URBANO – FINANZIATO DALL'UNIONE EUROPEA – NEXT GENERATION EU – COSTRUZIONE DI NUOVA SCUOLA PER L'INFANZIA IN VIA MICHELANGELO | OFFERTA ECONOMICA. [anac:B58002A5E5](https://dettaglio-cig.anticorruzione.it/cig/B58002A5E5)
- **Saw** 2025-10-24: COMUNE DI COMACCHIO, COSTRUZIONE NUOVO POLO PER L'INFANZIA DI COMACCHIO – II° STRALCIO FUNZIONALE – CUP MASTER: D51B22001360006 – CUP DELL'OPERA: D55E24000250004 – APPROVAZIONE DEL PROGETTO ESECUTIVO IN LINEA TECNICA. (D55E24000250004). [source](https://www.opendata.maggioli.cloud/dataset/c7671890-0292-4e06-aa74-fe36c6a5cf09/resource/8ff0041c-b206-468c-a95c-e2cb3a106efb/download/comune-di-comacchio-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that CUP within 180 days. Window closes 2026-04-22.  
  **Happened** 2026-02-10, 109 days later: COMUNE DI COMACCHIO, INDAGINE DI MERCATO PER L'INDIVIDUAZIONE DEGLI OPERATORI ECONOMICI DA INVITARE ALLA PROCEDURA NEGOZIATA AI SENSI DELL' ART. 50, COMMA 1, LETT. D), DEL D. LGS. N. 36/2023 E S.M.I., PER L'APPALTO DEI LAVORI DI COSTRUZIONE NUOVO POLO PER L'INFANZIA DI COMACCHIO – II STRALCIO FUNZIONALE | COSTRUZIONE NUOVO POLO INFANZIA COMACCHIO II STRALCIO. [anac:BA522ED0FB](https://dettaglio-cig.anticorruzione.it/cig/BA522ED0FB)
- **Saw** 2025-12-22: COMUNE DI ALGHERO, LAVORI DI REALIZZAZIONE DI UNA PALESTRA CON STRUTTURA GEODETICA PRESSO LA SCUOLA SECONDARIA “GIOVANNI PAOLO II” IN VIA XX SETTEMBRE NEL COMUNE DI ALGHERO – LOTTO B COMPLETAMENTO” - APPROVAZIONE DEL PROGETTO ESECUTIVO. CUP: G15B25000140004 (G15B25000140004). [source](https://www.opendata.maggioli.cloud/dataset/e7c2981b-4aa2-4035-af8f-1da8806ccbaa/resource/427df2e1-9585-4271-91ed-162534542484/download/comune-di-alghero-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that CUP within 180 days. Window closes 2026-06-20.  
  **Happened** 2026-03-13, 81 days later: COMUNE DI ALGHERO, REALIZZAZIONE DI UNA PALESTRA CON STRUTTURA GEODETICA PRESSO LA SCUOLA SECONDARIA GIOVANNI PAOLO II IN VIA XX SETTEMBRE NEL COMUNE DI ALGHERO LOTTO B COMPLETAMENTO. [anac:BAC831DF75](https://dettaglio-cig.anticorruzione.it/cig/BAC831DF75)
- **Saw** 2025-12-29: PROVINCIA DI FOGGIA, CONVENZIONE TRA RETE FERROVIARIA ITALIANA S.P.A. E PROVINCIA DI FOGGIA PER REGOLARE I RAPPORTI DERIVANTI DALLA REALIZZAZIONE DELLE OPERE STRADALI, CAVALCAFERROVIA ALLA PROGRESSIVA KM 14+313 (IV04) E VIABILITÀ CONNESSA (NV05), NECESSARIE PER LA RISOLUZIONE DELLE INTERFERENZE TRA I LAVORI DI POTENZIAM (F77H24004040007). [source](https://www.opendata.maggioli.cloud/dataset/197e56ac-ed8f-4e34-9e27-cc29555ec2d4/resource/a3f2645f-0ad0-4900-a513-9d30921e6057/download/provincia-di-foggia-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that CUP within 180 days. Window closes 2026-06-27.  
  **Happened** 2026-01-08, 10 days later: PROVINCIA DI FOGGIA, GARA N. 2603/2026 - PROVINCIA DI FOGGIA- PROCEDURA APERTA, AI SENSI DELLART.71 DEL D. LGS N. 36/2023, PER L'AFFIDAMENTO DELL' APPALTO AVENTE AD OGGETTO L'ESECUZIONE DEI LAVORI RIGUARDANTI IL RIPRISTINO STRUTTURALE DEL PONTE CERVARO E LA REALIZZAZIONE DI UNA NUOVA INTERSEZIONE PER L'EMISSIONE IN SICUREZZA SULLA VIABILITA' TRA LA SP105 E LA SP106. [anac:B9E16C5ABD](https://dettaglio-cig.anticorruzione.it/cig/B9E16C5ABD)

Signals with no tender (false alarms): 2023-12-07 COMUNE DI VALMADRERA (G65E22000030006); 2025-08-08 COMUNE DI QUALIANO (G12B25004540002); 2025-02-18 COMUNE DI COMACCHIO (D55F22001260001).
Tenders with no signal (misses): [anac:BD95676121](https://dettaglio-cig.anticorruzione.it/cig/BD95676121) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29; [ted:750795-2026](https://ted.europa.eu/en/notice/-/detail/750795-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
