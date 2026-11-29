# PARTIAL: Italy: works lot for a public building -> furniture or equipment supply lot quoting the same project code (CUP)

**Idea.** After the works tender for a building, the furniture and equipment are bought as a supply lot; if it is charged to the same project code it must quote it.
**Rule.** If a works lot for a public building quotes a project code, expect a supply lot for furniture or equipment (CPV 39, 33, 38, 30, 37 or the words arredi / attrezzature) quoting the same code within 730 days, any procedure.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: PARTIAL.** fails: hit rate (4.6%, 95% interval 4.2% to 4.9% (lower end must reach 10%)); fails: the code is not in tenders before the signal (276 of 2212 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.29 (95% interval 1.27 to 1.31) over a baseline of 62%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 23436 in the file, 15236 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.6%: 694 of 15236 (95% interval 4.2% to 4.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 62% (organisation level; after the signal: 80%; n=10949) |
| Baseline 2: matched organisations without the signal | 72% (685 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 1.29 (95% interval 1.27 to 1.31) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.11 (95% interval 1.10 to 1.13) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 276 of 2212 codes ever seen in a notice |
| Lead time (signal to tender) | median 457.5 days; middle half 239.0 to 621.8; 93% at least 30 days ahead (n=694) |
| Real tenders in scope | 134133; caught 2497 (1.9%); missed 131636 |
| Of those in Viran's dataset | 202 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 19196 | 2.7% (521) | 0.9% (1189 of 134133) | 1.30 |
| balanced | 730 | 15236 | 4.6% (694) | 1.9% (2497 of 134133) | 1.29 |
| wide | 1095 | 11458 | 7.8% (893) | 4.3% (5785 of 134133) | 1.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 15236 scoreable signals (need 30)
- FAIL **hit rate**: 4.6%, 95% interval 4.2% to 4.9% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 276 of 2212 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.29 (95% interval 1.27 to 1.31) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 23436 of 23436 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 7.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 457.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-06: before 3.5% (369 of 10681), after 7.1% (325 of 4555)

## Leakage
- Signals with any linked tender: 2212. Tender on or before the signal (and none after): 160. Same procedure as the signal: 0. Share not ahead: 7.2%.
- Hits inside 7 days: 21 (3.0%). Signals dated by an archive copy or an estimate: 23436. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2212; already in a notice on or before the signal date: 276; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-09-06: before 3.5% (369 of 10681), after 7.1% (325 of 4555). Holds.

## Organisations
- 6754 organisations in the signals, 5734 found as buyers in the corpus (3296 exact name, 164 by name inside name, 198 by key words, 2076 by national id); 1020 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-14: AZIENDA SANITARIA PROVINCIALE DI CATANZARO, [community health house] works lot CIG 9611736F74 (procedura negoziata per affidamenti sotto soglia): INTERVENTO DI RIQUALIFICAZIONE DEL PST DI VIA DANIELE -CZ DA ADIBIRSI A CENTRALE OPERATIVA TERRITORIALE (COT) RICADENTE NELLA MISSIONE M6 - SALUTE DEL PIANO NAZIONALE DI RIPRESA E RESILIENZA (PNRR), (E65F22000520006:FITOUT). [source](https://dettaglio-cig.anticorruzione.it/cig/9611736F74)  
  **Predicted** If a works lot for a public building quotes a project code, expect a supply lot for furniture or equipment (CPV 39, 33, 38, 30, 37 or the words arredi / attrezzature) quoting the same code within 730 days, any procedure. Window closes 2025-02-13.  
  **Happened** 2023-10-10, 238 days later: AZIENDA SANITARIA PROVINCIALE DI CATANZARO, : LAVORI PER INTERVENTO DI RIQUALIFICAZIONE DEL PST DI VIA DANIELE - CZ DA ADIBIRSI A CENTRALE OPERATIVA TERRITORIALE (COT) RICADENTE NELLA MISSIONE M6 - SALUTE. [anac:A0482DC5F7](https://dettaglio-cig.anticorruzione.it/cig/A0482DC5F7)
- **Saw** 2023-06-28: AZIENDA UNITA' SANITARIA LOCALE DI MODENA, [hospital] works lot CIG 99311758DD (procedura negoziata per affidamenti sotto soglia): TP/59/23 - LAVORI DI RISTRUTTURAZIONE SEDE ATTIVITÀ DISTRETTUALI PRESSO EX OSPEDALE ESTENSE DI MODENA (J92C19000090008:FITOUT). [source](https://dettaglio-cig.anticorruzione.it/cig/99311758DD)  
  **Predicted** If a works lot for a public building quotes a project code, expect a supply lot for furniture or equipment (CPV 39, 33, 38, 30, 37 or the words arredi / attrezzature) quoting the same code within 730 days, any procedure. Window closes 2025-06-27.  
  **Happened** 2025-05-14, 686 days later: AZIENDA UNITA SANITARIA LOCALE DI MODENA, PROGETTO ARREDO - FORNITURA DI MOBILI E ARREDI. [anac:B6D74B2A6A](https://dettaglio-cig.anticorruzione.it/cig/B6D74B2A6A)
- **Saw** 2023-08-11: COMUNE DI FORENZA, [nursery] works lot CIG A0049041F3 (procedura negoziata per affidamenti sotto soglia): PNRR - MISSIONE 4 : ISTRUZIONE E RICERCA - COMPONENTE 1 : POTENZIAMENTO DELL'OFFERTA DEI SERVIZI DI ISTRUZIONE: DAGLI ASILI NIDO ALLE UNIVERSITÀ - INVESTIMENTO 1.2: 'PIANO DI ESTENSIONE DEL TEMPO PIENO E MENSE' -  (C95E22000580006:FITOUT). [source](https://dettaglio-cig.anticorruzione.it/cig/A0049041F3)  
  **Predicted** If a works lot for a public building quotes a project code, expect a supply lot for furniture or equipment (CPV 39, 33, 38, 30, 37 or the words arredi / attrezzature) quoting the same code within 730 days, any procedure. Window closes 2025-08-10.  
  **Happened** 2025-04-23, 621 days later: COMUNE DI FORENZA, P.N.R.R. MISSIONE 4 ISTRUZIONE E RICERCA COMPONENTE 1 POTENZIAMENTO DELL'OFFERTA DEI SERVIZI DI ISTRUZIONE: DAGLI ASILI NIDO ALLE UNIVERSITÀ INVESTIMENTO 1.2: P. [anac:B695F5E89C](https://dettaglio-cig.anticorruzione.it/cig/B695F5E89C)
- **Saw** 2023-08-23: GEMEINDE ST. MARTIN IN PASSEIER, [gym/sport] works lot CIG A001D6C86B (procedura negoziata per affidamenti sotto soglia): DEMOLIZIONE E NUOVA COSTRUZIONE DEGLI SPOGLIATOI E DEI LOCALI ACCESSORI PRESSO LA PISCINA PUBBLICA A SAN MARTINO I.P - LAVORI EDILI (B82H22008760004:FITOUT). [source](https://dettaglio-cig.anticorruzione.it/cig/A001D6C86B)  
  **Predicted** If a works lot for a public building quotes a project code, expect a supply lot for furniture or equipment (CPV 39, 33, 38, 30, 37 or the words arredi / attrezzature) quoting the same code within 730 days, any procedure. Window closes 2025-08-22.  
  **Happened** 2024-11-19, 454 days later: GEMEINDE ST. MARTIN IN PASSEIER, DEMOLIZIONE E NUOVA COSTRUZIONE DEGLI SPOGLIATOI E DEI LOCALI ACCESSORI PRESSO LA PISCINA PUBBLICA A SAN MARTINO I.P.. [anac:B42CE1DDE2](https://dettaglio-cig.anticorruzione.it/cig/B42CE1DDE2)
- **Saw** 2024-07-15: ISTITUTO TECNICO SUPERIORE PEGASUS, [university] works lot CIG B274130BB7 (affidamento diretto): LAVORI DI ADEGUAMENTO DEI LOCALI DELL'IMBARCAZIONE DESTINATA A LABORATORIO/STUDENTATO ITS (D44D23001100006:FITOUT). [source](https://dettaglio-cig.anticorruzione.it/cig/B274130BB7)  
  **Predicted** If a works lot for a public building quotes a project code, expect a supply lot for furniture or equipment (CPV 39, 33, 38, 30, 37 or the words arredi / attrezzature) quoting the same code within 730 days, any procedure. Window closes 2026-07-15.  
  **Happened** 2024-09-11, 58 days later: ISTITUTO TECNICO SUPERIORE PEGASUS, ACQUISTO ATTREZZATURA LABORATORIO IMMERSIVO. [anac:B2FE7621F1](https://dettaglio-cig.anticorruzione.it/cig/B2FE7621F1)

Signals with no tender (false alarms): 2019-01-28 ASUR MARCHE (F92C18000160005:FITOUT); 2023-01-10 AMMINISTRAZIONE PROVINCIALE CZ (C31D20000240001:FITOUT); 2023-08-24 COMUNE DI CANDELO (B34D22004480006:FITOUT).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:670764-2026](https://ted.europa.eu/en/notice/-/detail/670764-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-fitout-lots.jsonl (172164 tenders). Thresholds: lab/bench.py, top of file.
