# PARTIAL: Italy: project code (CUP) registered for a services project of EUR 216,000 or more (all codes to 2026-11-14)

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a services project of EUR 216,000 or more appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: hit rate (8.7%, 95% interval 8.3% to 9.1% (lower end must reach 10%)); fails: the code is not in tenders before the signal (756 of 4618 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.12 (95% interval 2.08 to 2.16) over a baseline of 37%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 46900 in the file, 22208 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.7%: 1934 of 22208 (95% interval 8.3% to 9.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 78%; n=19625) |
| Baseline 2: matched organisations without the signal | 53% (639 control organisations) |
| Same organisations, same length of time just before the signal | 71% |
| Lift over random days | 2.12 (95% interval 2.08 to 2.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.47 (95% interval 1.45 to 1.49) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1641 of 13231 codes ever seen in a notice |
| Lead time (signal to tender) | median 113.0 days; middle half 33.0 to 253.8; 76% at least 30 days ahead (n=1934) |
| Real tenders in scope | 42142; caught 4162 (9.9%); missed 37980 |
| Of those in Viran's dataset | 297 in scope, 15 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 22208 | 6.5% (1449) | 7.9% (3009 of 38148) | 2.04 |
| balanced | 40000.0 | 22208 | 8.7% (1934) | 9.9% (4162 of 42142) | 2.12 |
| wide | 0.0 | 22208 | 9.5% (2116) | 11% (4945 of 44903) | 2.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 22208 scoreable signals (need 30)
- FAIL **hit rate**: 8.7%, 95% interval 8.3% to 9.1% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 756 of 4618 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.12 (95% interval 2.08 to 2.16) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 46900 of 46900 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-25: before 8.6% (1359 of 15828), after 9.0% (575 of 6380)

## Leakage
- Signals with any linked tender: 4618. Tender on or before the signal (and none after): 686. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 119 (6.2%). Signals dated by an archive copy or an estimate: 46900. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 13231; already in a notice on or before the signal date: 1641; only ever in awards, direct awards or prior notices (no call): 8613.

## Out of time
- cut 2024-12-25: before 8.6% (1359 of 15828), after 9.0% (575 of 6380). Holds.

## Organisations
- 26830 organisations in the signals, 23686 found as buyers in the corpus (4190 exact name, 6403 by name inside name, 1082 by key words, 12011 by national id); 3144 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-17: COMUNE DI PENNAPIEDIMONTE - CHIETI -, MESSA IN SICUREZZA DEL TERRITORIO MOVIMENTO FRANOSO E CADUTA MASSI - LOCALITA' BALZOLO*BALZOLO*PROGETTO ESECUTIVO [INFRASTRUTTURE AMBIENTALI E RISORSE IDRICHE / DIFESA DEL SUOLO] (E44D23002770001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E44D23002770001)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-07-10.  
  **Happened** 2024-09-26, 253 days later: COMUNE DI PENNAPIEDIMONTE, REDAZIONE DEL PROGETTO DI FATTIBILIT&#224; TECNICA ED ECONOMICA, PROGETTO ESECUTIVO, COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE E RELAZIONE GEOLOGICA :MESSA IN SICUREZZA DEL TERRITORIO MOV. [anac:B32AEDC2F9:E44D23002770001](https://dettaglio-cig.anticorruzione.it/cig/B32AEDC2F9)
- **Saw** 2024-02-14: IRCCS - ISTITUTI FISIOTERAPICI OSPITALIERI - ROMA, ISTITUTI FISIOTERAPICI OSPITALIERI (IFO) ISTITUTO NAZIONALE TUMORI REGINA ELENA (IRE) I.R.C.C.S.*CONTRIBUTO PREVENTIVO RICERCA CORRENTE ANNO 2024 ISTITUTO NAZIONALE TUMORI REGINA ELENA [RICERCA SVILUPPO TECNOLOGICO ED INNOVAZIONE / PROGETTI DI RICERCA PRESSO UNIVERSITA' E ISTITUTI DI RICERCA] (H83C24000170001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H83C24000170001)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-08-07.  
  **Happened** 2024-03-18, 33 days later: ISTITUTI FISIOTERAPICI OSPITALIERI, SERVIZIO DI ORGANIZZAZIONE EVENTO SCIENTIFICO 6TH INTERNATIONAL WORKSHOP IRE. [anac:B0DE4547FE:H83C24000170001](https://dettaglio-cig.anticorruzione.it/cig/B0DE4547FE)
- **Saw** 2024-04-02: COMUNE DI LAPIO - AVELLINO -, TERRITORIO COMUNALE*VIA CORSO UMBERTO I*SERVIZIO DI RACCOLTA E SMALTIMENTO DEI RIFIUTI SOLIDI URBANI [SERVIZI PER LA P.A. E PER LA COLLETTIVITA' / ALTRI SERVIZI PER LA COLLETTIVITA'] (I19I24000170004). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I19I24000170004)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-09-24.  
  **Happened** 2024-07-24, 113 days later: AMMINISTRAZIONE PROVINCIALE AVELLINO, SERVIZIO DI RACCOLTE E TRASPORTO DEI RIFUTI SOLIDI URBANI SUL TERRITORIO DEL COMUNE DI LAPIO (AV). [anac:B28F59D21D:I19I24000170004](https://dettaglio-cig.anticorruzione.it/cig/B28F59D21D)
- **Saw** 2024-04-19: REGIONE PIEMONTE, CON. I.S.A. VALLE DI SUSA - VAL SANGONE*STRADA STATALE 24, 14*PROGETTI NELL'AMBITO DELLA DIRETTIVA GENITORIALITA POSITIVA [SERVIZI PER LA P.A. E PER LA COLLETTIVITA' / ALTRI SERVIZI PER LA COLLETTIVITA'] (J86F24000200006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J86F24000200006)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-11.  
  **Happened** 2025-05-09, 385 days later: CON.I.S.A. VALLE DI SUSA, CONISA VALLE DI SUSA VAL SANGONE - AFFIDAMENTO DEL SERVIZIO DI PROMOZIONE DELLA GENITORIALITÀ POSITIVA E REALIZZAZIONE DEI PROGETTI EDUCATIVI FAMILIARI PER IL POTENZIAMENTO DELLE COMPETENZE GENITORIAL. [anac:B6C700C263:J86F24000200006](https://dettaglio-cig.anticorruzione.it/cig/B6C700C263)
- **Saw** 2024-04-25: soggetto privato, COMUNE DI BAGHERIA (PA) - CAP 90011*TERRITORIO DEL COMUNE DI BAGHERIA*SERVIZIO DI TRATTAMENTO FINALIZZATO AL RECUPERO DI RIFIUTI BIODEGRADABILI CER 20.01.08 DERIVANTI DAL SERVIZIO DI RACCOLTA DIFFERENZIATA EFFETTUATO NEL [SERVIZI PER LA P.A. E PER LA COLLETTIVITA' / ALTRI SERVIZI PER LA COLLETTIVITA (G59I24000290004). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G59I24000290004)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-17.  
  **Happened** 2024-05-06, 11 days later: A.M.B. S.P.A. AZIENDA MULTISERVIZI COMUNE BAGHERIA, SERVIZIO DI PRELIEVO DEL/I CASSONE/I SCARRABILE/I - PIENO/I, COLLOCAZIONE DEL/I CASSONE/I SCARRABILE/I VUOTO/I UBICATI NEL/I C.C.R. DI A.M.B. S.P.A., TRASPORTO E CONFERIMENTO SECONDO LA NORMATIVA VIGE. [anac:B182016C7A:G59I24000290004](https://dettaglio-cig.anticorruzione.it/cig/B182016C7A)

Signals with no tender (false alarms): 2024-01-10 PROVINCIA AUTONOMA DI BOLZANO (B53C24000000005); 2024-06-21 REGIONE EMILIA ROMAGNA (E94D24002720006); 2024-12-17 POLITECNICO DI TORINO (E13D24001010006).
Tenders with no signal (misses): [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27; [ted:824813-2026](https://ted.europa.eu/en/notice/-/detail/824813-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/it-cup-services.json (same rule, codes generated 2024-01-01..2025-04-30)", "text": "PARTIAL  it-cup-services                                  n=21262  hit=0.0836  random=0.3671  lift=2.1   lead=112.0  caught=0.0687"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-11-27; plus lab/corpus_extra/w4f-it-anac-cig-cup.jsonl (92227 tenders). Thresholds: lab/bench.py, top of file.
