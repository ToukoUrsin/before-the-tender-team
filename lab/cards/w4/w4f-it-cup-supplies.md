# PARTIAL: Italy: project code (CUP) registered for a supplies project of EUR 216,000 or more (all codes to 2026-11-14)

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a supplies project of EUR 216,000 or more appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (771 of 2559 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.44 (95% interval 2.32 to 2.56) over a baseline of 32%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (26% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 9178 in the file, 4225 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 955 of 4225 (95% interval 21% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 79%; n=3889) |
| Baseline 2: matched organisations without the signal | 57% (740 control organisations) |
| Same organisations, same length of time just before the signal | 70% |
| Lift over random days | 2.44 (95% interval 2.32 to 2.56) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.38 (95% interval 1.33 to 1.42) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1106 of 4074 codes ever seen in a notice |
| Lead time (signal to tender) | median 66.0 days; middle half 13.0 to 230.0; 62% at least 30 days ahead (n=955) |
| Real tenders in scope | 31668; caught 2255 (7.1%); missed 29413 |
| Of those in Viran's dataset | 230 in scope, 12 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 4225 | 14% (590) | 4.0% (1114 of 28176) | 2.27 |
| balanced | 40000.0 | 4225 | 23% (955) | 7.1% (2255 of 31668) | 2.44 |
| wide | 0.0 | 4225 | 23% (981) | 8.4% (2842 of 33831) | 2.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4225 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 21% to 24% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 771 of 2559 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.44 (95% interval 2.32 to 2.56) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 9178 of 9178 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 26% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-16: before 24% (718 of 2964), after 19% (237 of 1261)

## Leakage
- Signals with any linked tender: 2559. Tender on or before the signal (and none after): 677. Same procedure as the signal: 0. Share not ahead: 26%.
- Hits inside 7 days: 146 (15%). Signals dated by an archive copy or an estimate: 9178. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4074; already in a notice on or before the signal date: 1106; only ever in awards, direct awards or prior notices (no call): 1515.

## Out of time
- cut 2025-04-16: before 24% (718 of 2964), after 19% (237 of 1261). Holds.

## Organisations
- 7478 organisations in the signals, 6662 found as buyers in the corpus (985 exact name, 1967 by name inside name, 383 by key words, 3327 by national id); 816 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-13: COMUNE DI NAPOLI - NA -, PROGETTAZIONE, COSTRUZIONE FORNITURA E IMMISSIONE IN LINEA DI ROTABILI PER LA MANUTENZIONE DELLA LINEA 1 DELLA METROPOLITANA DI NAPOLI. LOTTO 1-LOCOMOTORE DI MANOVRA E SOCCORSO*VIA CERVATES 55/5*1 LOCOMOTORE DI MANOVRA E [INFRASTRUTTURE DI TRASPORTO / FERROVIE] (B60F20000000005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B60F20000000005)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-07-06.  
  **Happened** 2024-08-30, 230 days later: COMUNE DI NAPOLI, LOCOMOTORE DI MANOVRA E SOCCORSO. [anac:B2DF0D16D2:B60F20000000005](https://dettaglio-cig.anticorruzione.it/cig/B2DF0D16D2)
- **Saw** 2024-02-23: soggetto privato, CITTA' METROPOLITANA DI VENEZIA - PSNMS RINNOVO PARCO AUTOBUS TPL*CITTA' METROPOLITANA DI VENEZIA*ACQUISTO N°9 BUS 18MT CLASSE 1 - ALIMENTAZIONE METANO & ACQUISTO N°4 BUS 12MT CLASSE 2 - ALIMENTAZIONE METANO [INFRASTRUTTURE DI TRASPORTO / TRASPORTO URBANO] (I70I23000060008). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I70I23000060008)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-08-16.  
  **Happened** 2024-02-28, 5 days later: ACTV S.P.A., FORNITURA DI N. 4 AUTOBUS, CLASSE II, LUNGHEZZA 12 METRI, AD ALIMENTAZIONE A GAS NATURALE COMPRESSO CNG, A PIANALE PARZIALMENTE RIBASSATO LOW ENTRY. [anac:B0956C3CE5:I70I23000060008](https://dettaglio-cig.anticorruzione.it/cig/B0956C3CE5)
- **Saw** 2024-09-12: CITTA' METROPOLITANA DI TORINO, DIREZIONI VIABILITÀ DEL DIPARTIMENTO VIABILITA E TRASPORTI DELLA CITTÀ METROPOLITANA DI TORINO*TUTTI I COMUNI DELLA PROVINCIA TORINO*FORNITURA DI N. 2 MACCHINE OPERATRICI TERNA [SERVIZI PER LA P.A. E PER LA COLLETTIVITA' / ALTRI SERVIZI PER LA COLLETTIVITA'] (J79I24000800003). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J79I24000800003)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-03-06.  
  **Happened** 2024-09-25, 13 days later: CITTA METROPOLITANA DI TORINO, FORNITURA DI N. 2 MACCHINE OPERATRICI TERNA IN DOTAZIONE ALLE DIREZIONI VIABILITÀ DEL DIPARTIMENTO VIABILITA' E TRASPORTI DELLA CITTÀ METROPOLITANA DI TORINO. [anac:B3299AA54B:J79I24000800003](https://dettaglio-cig.anticorruzione.it/cig/B3299AA54B)
- **Saw** 2024-10-15: CONSERVATORIO STATALE DI MUSICA NICOLA SALA - BENEVENTO, ACQUISTO IMMOBILE (EX COMPLESSO ALBERGHIERO) IN VIA DEI MULINI BENEVENTO DA DESTINARE A SEDE PRINCIPALE DEL CONSERVATORIO DI MUSICA NICOLA SALA*VIA DEI MULINI*IMMOBILE (EX COMPLESSO ALBERGHIERO) IN VIA DEI MULINI BENEVEN [INFRASTRUTTURE SOCIALI / SOCIALI E SCOLASTICHE] (C84D24001500005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C84D24001500005)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-04-08.  
  **Happened** 2024-12-20, 66 days later: COMUNE DI SAN BARTOLOMEO IN GALDO, PROCEDURA APERTA PER LA CONTRAZIONE DI UN MUTUO IPOTECARIO PER ACQUISTO IMMOBILE (EX MULINO) BENEVENTO CONSERVATORIO STATALE DI MUSICA DI BENEVENTO NICOLA SALA PER UN CAPITALE DI EURO 2.200.000,00 . [anac:B4E9556B71:C84D24001500005](https://dettaglio-cig.anticorruzione.it/cig/B4E9556B71)
- **Saw** 2024-12-26: COMUNE DI RAVENNA - RA -, SALA OPERATIVA DELLA POLIZIA LOCALE ALL'INTERNO DEL FABBRICATO DI VIA ROCCA BRANCALEONE*VIA PIAZZA MAMELI N. 8*FORNITURA E POSA IN OPERA DI APPARATI TECNOLOGICI E DI SISTEMI PER IL POTENZIAMENTO [INFRASTRUTTURE SOCIALI / PUBBLICA SICUREZZA] (C62D24000210001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C62D24000210001)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-06-19.  
  **Happened** 2025-12-26, 365 days later: COMUNE DI RAVENNA, GARA EUROPEA A PROCEDURA APERTA PER LAPPALTO DI FORNITURA E POSA IN OPERA DI APPARATI TECNOLOGICI E DI SISTEMI PER IL POTENZIAMENTO DELLA SALA OPERATIVA DELLA POLIZIA LOCALE ALL'INTERNO DEL FABBRICATO. [anac:B9CA0DFDBE:C62D24000210001](https://dettaglio-cig.anticorruzione.it/cig/B9CA0DFDBE)

Signals with no tender (false alarms): 2024-01-10 COMUNITA' MONTANA VAL VENOSTA (I69C23000380007); 2024-09-24 MINISTERO DEL TURISMO (J95J23000110008); 2025-04-11 CONSIGLIO NAZIONALE DELLE RICERCHE (B97G22001000001).
Tenders with no signal (misses): [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824816-2026](https://ted.europa.eu/en/notice/-/detail/824816-2026) 2026-11-27; [ted:824922-2026](https://ted.europa.eu/en/notice/-/detail/824922-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/it-cup-supplies.json (same rule, codes generated 2024-01-01..2025-04-30)", "text": "PARTIAL  it-cup-supplies                                  n=3804   hit=0.2064  random=0.3294  lift=2.39  lead=58.0   caught=0.0541"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-11-27; plus lab/corpus_extra/w4f-it-anac-cig-cup.jsonl (92227 tenders). Thresholds: lab/bench.py, top of file.
