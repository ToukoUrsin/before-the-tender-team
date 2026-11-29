# PARTIAL: Italy: officer approves the final or executive design (CUP quoted), then the works tender

**Idea.** The officer approves the executive design of a work and quotes its CUP: the works tender with that CUP is next.
**Rule.** If an officer's decision approves a definitive or executive design and quotes a CUP, expect a competitive procedure quoting that CUP in the national contract register (ANAC) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Maggioli open-data portal: registers of officers' decisions (Provvedimenti dei dirigenti) of 103 Italian municipalities and provinces

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (103 of 178 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.96 (95% interval 0.91 to 1.01) over a baseline of 93%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (47% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 366 in the file, 325 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 72 of 325 (95% interval 18% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 89%; n=325) |
| Baseline 2: matched organisations without the signal | 81% (125 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 0.96 (95% interval 0.91 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.09 (95% interval 1.02 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 248 of 319 codes ever seen in a notice |
| Lead time (signal to tender) | median 43.0 days; middle half 11.5 to 91.2; 60% at least 30 days ahead (n=72) |
| Real tenders in scope | 2797; caught 64 (2.3%); missed 2733 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 351 | 16% (55) | 1.6% (45 of 2797) | 0.95 |
| balanced | 180 | 325 | 22% (72) | 2.3% (64 of 2797) | 0.96 |
| wide | 365 | 273 | 27% (73) | 2.6% (72 of 2797) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 325 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 18% to 27% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 103 of 178 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.96 (95% interval 0.91 to 1.01) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 366 of 366 dates are estimates; scored 7 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 47% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-12: before 25% (57 of 227), after 15% (15 of 98)

## Leakage
- Signals with any linked tender: 178. Tender on or before the signal (and none after): 84. Same procedure as the signal: 0. Share not ahead: 47%.
- Hits inside 7 days: 13 (18%). Signals dated by an archive copy or an estimate: 366. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 319; already in a notice on or before the signal date: 248; only ever in awards, direct awards or prior notices (no call): 141.

## Out of time
- cut 2025-05-12: before 25% (57 of 227), after 15% (15 of 98). Holds.

## Organisations
- 48 organisations in the signals, 48 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 28 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-14: PROVINCIA DI FOGGIA, PNRR - “FINANZIATO DALL’UNIONE EUROPEA – NEXT GENERATION EU” MISSIONE 4. - COMPONENTE 1 - INTERVENTO 3.3 - LAVORI DI MANUTENZIONE STRAORDINARIA E EFFICIENTEMENTE ENERGETICO DELL’ISTITUTO “FERMI – ROTUNDI” DI MANFREDONIA. CUP: F37H21005340001. APPROVAZIONE PROGETTO DEFINITIVO (F37H21005340001). [source](https://www.opendata.maggioli.cloud/dataset/197e56ac-ed8f-4e34-9e27-cc29555ec2d4/resource/a3f2645f-0ad0-4900-a513-9d30921e6057/download/provincia-di-foggia-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP, expect a competitive procedure quoting that CUP in the national contract register (ANAC) within 180 days. Window closes 2023-08-13.  
  **Happened** 2023-03-29, 43 days later: PROVINCIA DI FOGGIA, GARA G01298/2022 PROVINCIA DI FOGGIA AFFIDAMENTO DEI LAVORI DI MANUTENZIONE STRAORDINARIA E EFFICIENTEMENTE ENERGETICO DELL'ISTITUTO FERMI - ROTUNDI DI MANFREDONIA (FG) - PNRR M4-C1-3.3 - INTERVENTO FINANZIATO DALL'UNIONE EUROPEA NEXT GENERATION EU . [anac:9745997B24](https://dettaglio-cig.anticorruzione.it/cig/9745997B24)
- **Saw** 2023-06-30: COMUNE DI ORISTANO, PROGRAMMA DI RIGENERAZIONE URBANA ORISTANO – LAVORI DI REALIZZAZIONE PISTA CICLABILE E SERVIZI ANNESSI NELLA BORGATA DI TORREGRANDE. APPROVAZIONE PROGETTO ESECUTIVO REDATO DAL RTP ING. [name removed] - ING. [name removed] - ARCH. [name removed] - GEOL. [name removed] - AGR. [name removed] . CUP: H11 (H11B21002690001). [source](https://www.opendata.maggioli.cloud/dataset/b13ba623-d401-4e9e-8ba7-eedc8645101b/resource/bbf32677-ef07-4f72-922a-0f9b1264ca13/download/comune-di-oristano-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP, expect a competitive procedure quoting that CUP in the national contract register (ANAC) within 180 days. Window closes 2023-12-27.  
  **Happened** 2023-07-04, 4 days later: COMUNE DI ORISTANO, PNRR - PROGRAMMA DI RIGENERAZIONE URBANA ORISTANO - AFFIDAMENTO LAVORI DI REALIZZAZIONE PISTA CICLABILE E SERVIZI ANNESSI NELLA BORGATA DI TORREGRANDE. [anac:9926405889](https://dettaglio-cig.anticorruzione.it/cig/9926405889)
- **Saw** 2024-05-07: COMUNE DI ALGHERO, DETERMINAZIONE MOTIVATA DI CONCLUSIONE POSITIVA DELLA CONFERENZA DI SERVIZI DECISORIA. APPROVAZIONE DEL PROGETTO ESECUTIVO RELATIVO AL PROGETTO DI REALIZZAZIONE DI UNA PALESTRA CON STRUTTURA GEODETICA PRESSO LA SCUOLA SECONDARIA “GIOVANNI PAOLO II” IN VIA XX SETTEMBRE NEL COMUNE DI ALGHERO. CUP: G11 (G11B21008370004). [source](https://www.opendata.maggioli.cloud/dataset/e7c2981b-4aa2-4035-af8f-1da8806ccbaa/resource/427df2e1-9585-4271-91ed-162534542484/download/comune-di-alghero-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP, expect a competitive procedure quoting that CUP in the national contract register (ANAC) within 180 days. Window closes 2024-11-03.  
  **Happened** 2024-08-06, 91 days later: GARE E CONTRATTI - C.U.C. COMUNI ALGHERO E STINTINO, REALIZZAZIONE DI UNA PALESTRA CON STRUTTURA GEODETICA PRESSO LA SCUOLA SECONDARIA GIOVANNI PAOLO II IN VIA XX SETTEMBRE NEL COMUNE DI ALGHERO. [anac:B2B8809AEA](https://dettaglio-cig.anticorruzione.it/cig/B2B8809AEA)
- **Saw** 2025-12-29: PROVINCIA DI FOGGIA, CONVENZIONE TRA RETE FERROVIARIA ITALIANA S.P.A. E PROVINCIA DI FOGGIA PER REGOLARE I RAPPORTI DERIVANTI DALLA REALIZZAZIONE DELLE OPERE STRADALI, CAVALCAFERROVIA ALLA PROGRESSIVA KM 14+313 (IV04) E VIABILITÀ CONNESSA (NV05), NECESSARIE PER LA RISOLUZIONE DELLE INTERFERENZE TRA I LAVORI DI POTENZIAM (F77H24004040007). [source](https://www.opendata.maggioli.cloud/dataset/197e56ac-ed8f-4e34-9e27-cc29555ec2d4/resource/a3f2645f-0ad0-4900-a513-9d30921e6057/download/provincia-di-foggia-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP, expect a competitive procedure quoting that CUP in the national contract register (ANAC) within 180 days. Window closes 2026-06-27.  
  **Happened** 2026-01-08, 10 days later: PROVINCIA DI FOGGIA, GARA N. 2603/2026 - PROVINCIA DI FOGGIA- PROCEDURA APERTA, AI SENSI DELLART.71 DEL D. LGS N. 36/2023, PER L'AFFIDAMENTO DELL' APPALTO AVENTE AD OGGETTO L'ESECUZIONE DEI LAVORI RIGUARDANTI IL RIPRISTINO STRUTTURALE DEL PONTE CERVARO E LA REALIZZAZIONE DI UNA NUOVA INTERSEZIONE PER L'EMISSIONE IN SICUREZZA SULLA VIABILITA' TRA LA SP105 E LA SP106. [anac:B9E16C5ABD](https://dettaglio-cig.anticorruzione.it/cig/B9E16C5ABD)
- **Saw** 2026-01-26: COMUNE DI ALGHERO, APPROVAZIONE DEL PROGETTO ESECUTIVO RELATIVO AI LAVORI DI LAVORI DI COMPLETAMENTO DELLE OPERE DI URBANIZZAZIONE DEL COMPARTO N°1 DEL P.I.P. LOC. UNGIAS GALANTÈ. CUP: G11B20000200006 (G11B20000200006). [source](https://www.opendata.maggioli.cloud/dataset/e7c2981b-4aa2-4035-af8f-1da8806ccbaa/resource/427df2e1-9585-4271-91ed-162534542484/download/comune-di-alghero-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If an officer's decision approves a definitive or executive design and quotes a CUP, expect a competitive procedure quoting that CUP in the national contract register (ANAC) within 180 days. Window closes 2026-07-25.  
  **Happened** 2026-05-29, 123 days later: COMUNE DI ALGHERO, COMPLETAMENTO DELLE OPERE DI URBANIZZAZIONE DEL COMPARTO N°1 DEL P.I.P. LOC. UNGIAS GALANTÈ. [anac:BBDA681653](https://dettaglio-cig.anticorruzione.it/cig/BBDA681653)

Signals with no tender (false alarms): 2023-12-07 COMUNE DI VALMADRERA (G65E22000030006); 2024-09-03 PROVINCIA DI FOGGIA (F81B22001400003); 2023-07-19 COMUNE DI ORISTANO (H17H21001530001).
Tenders with no signal (misses): [anac:BD95676121](https://dettaglio-cig.anticorruzione.it/cig/BD95676121) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29; [ted:750795-2026](https://ted.europa.eu/en/notice/-/detail/750795-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
