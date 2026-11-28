# PARTIAL: Italy: project code (CUP) registered for a services project of EUR 216,000 or more

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a services project of EUR 216,000 or more appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: hit rate (8.4%, 95% interval 8.0% to 8.7% (lower end must reach 10%)); fails: the code is not in tenders before the signal (306 of 2437 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.10 (95% interval 2.05 to 2.14) over a baseline of 37%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 21262 in the file, 21262 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.4%: 1777 of 21262 (95% interval 8.0% to 8.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 77%; n=18890) |
| Baseline 2: matched organisations without the signal | 52% (661 control organisations) |
| Same organisations, same length of time just before the signal | 71% |
| Lift over random days | 2.10 (95% interval 2.05 to 2.14) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.47 (95% interval 1.45 to 1.49) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 683 of 7614 codes ever seen in a notice |
| Lead time (signal to tender) | median 112.0 days; middle half 32.0 to 253.0; 76% at least 30 days ahead (n=1777) |
| Real tenders in scope | 31408; caught 2159 (6.9%); missed 29249 |
| Of those in Viran's dataset | 233 in scope, 1 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 21262 | 6.2% (1325) | 5.1% (1487 of 29070) | 2.03 |
| balanced | 40000.0 | 21262 | 8.4% (1777) | 6.9% (2159 of 31408) | 2.10 |
| wide | 0.0 | 21262 | 9.1% (1943) | 7.9% (2646 of 33333) | 2.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21262 scoreable signals (need 30)
- FAIL **hit rate**: 8.4%, 95% interval 8.0% to 8.7% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 306 of 2437 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.10 (95% interval 2.05 to 2.14) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 21262 of 21262 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 112.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-18: before 8.6% (1281 of 14927), after 7.8% (496 of 6335)

## Leakage
- Signals with any linked tender: 2437. Tender on or before the signal (and none after): 269. Same procedure as the signal: 0. Share not ahead: 11%.
- Hits inside 7 days: 112 (6.3%). Signals dated by an archive copy or an estimate: 21262. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 7614; already in a notice on or before the signal date: 683; only ever in awards, direct awards or prior notices (no call): 5177.

## Out of time
- cut 2024-12-18: before 8.6% (1281 of 14927), after 7.8% (496 of 6335). Holds.

## Organisations
- 13191 organisations in the signals, 11492 found as buyers in the corpus (2137 exact name, 3058 by name inside name, 515 by key words, 5782 by national id); 1699 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-17: COMUNE DI PENNAPIEDIMONTE - CHIETI -, MESSA IN SICUREZZA DEL TERRITORIO MOVIMENTO FRANOSO E CADUTA MASSI - LOCALITA' BALZOLO*BALZOLO*PROGETTO ESECUTIVO [INFRASTRUTTURE AMBIENTALI E RISORSE IDRICHE] (E44D23002770001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E44D23002770001)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-07-10.  
  **Happened** 2024-09-26, 253 days later: COMUNE DI PENNAPIEDIMONTE, REDAZIONE DEL PROGETTO DI FATTIBILIT&#224; TECNICA ED ECONOMICA, PROGETTO ESECUTIVO, COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE E RELAZIONE GEOLOGICA :MESSA IN SICUREZZA DEL TERRITORIO MOV. [anac:B32AEDC2F9:E44D23002770001](https://dettaglio-cig.anticorruzione.it/cig/B32AEDC2F9)
- **Saw** 2024-04-25: soggetto privato, COMUNE DI BAGHERIA (PA) - CAP 90011*TERRITORIO DEL COMUNE DI BAGHERIA*SERVIZIO DI TRATTAMENTO FINALIZZATO AL RECUPERO DI RIFIUTI BIODEGRADABILI CER 20.01.08 DERIVANTI DAL SERVIZIO DI RACCOLTA DIFFERENZIATA EFFETTUATO NEL [SERVIZI PER LA P.A. E PER LA COLLETTIVITA'] (G59I24000290004). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G59I24000290004)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-17.  
  **Happened** 2024-05-06, 11 days later: A.M.B. S.P.A. AZIENDA MULTISERVIZI COMUNE BAGHERIA, SERVIZIO DI PRELIEVO DEL/I CASSONE/I SCARRABILE/I - PIENO/I, COLLOCAZIONE DEL/I CASSONE/I SCARRABILE/I VUOTO/I UBICATI NEL/I C.C.R. DI A.M.B. S.P.A., TRASPORTO E CONFERIMENTO SECONDO LA NORMATIVA VIGE. [anac:B182016C7A:G59I24000290004](https://dettaglio-cig.anticorruzione.it/cig/B182016C7A)
- **Saw** 2024-12-26: REGIONE BASILICATA, FORMAZIONE FORESTALE*CORSO PER OPERATORE FORESTALE DIRETTO ALLE IMPRESE FORESTALI ISCRITTE ALL'ALBO REGIONALE*LE MODALITÀ SONO INDICATE NELLA DGR N.840 DEL 22.10.2021 APPROVAZIONE DEGLI STANDARD PROFESSIONALI E FORMATIVI [ISTRUZIONE, FORMAZIONE E SOSTEGNI PER IL MERCATO DEL LAVORO] (G44D24005470001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G44D24005470001)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-06-19.  
  **Happened** 2025-04-17, 112 days later: REGIONE BASILICATA, FORMAZIONE FORESTALE. [anac:B689B3BD2D:G44D24005470001](https://dettaglio-cig.anticorruzione.it/cig/B689B3BD2D)
- **Saw** 2025-02-13: COMUNE DI MINTURNO - LATINA -, GESTIONE IN CONCESSIONE  DELLASILO NIDO COMUNALE POLLINE  PER N. 3 ANNI EDUCATIVI*VIA P. DI PIEMONTE*GESTIONE IN CONCESSIONE  DELLASILO NIDO COMUNALE POLLINE  PER N. 3 ANNI EDUCATIVI [SERVIZI PER LA P.A. E PER LA COLLETTIVITA'] (F59I24001520007). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F59I24001520007)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-08-07.  
  **Happened** 2025-03-17, 32 days later: COMUNE DI MINTURNO, SERVIZIO IN CONCESSIONE ASILO NIDO COMUNALE &QUOT;POLLINE&QUOT;. [anac:B60B8C1A18:F59I24001520007](https://dettaglio-cig.anticorruzione.it/cig/B60B8C1A18)
- **Saw** 2025-03-11: SPORT E SALUTE S.P.A., REALIZZAZIONE PROGETTUALITÀ NUOVI GIOCHI DELLA  GIOVENTÙ, PER POTENZIAMENTO ATTIVITÀ MOTORIA SPORTIVA PER LE SCUOLE PRIMARIE E SECONDARIE*TUTTO IL TERRITORIO NAZIONALE*BENI  E SERVIZI DESTINATI ALLA PROMOZIONE DELLATTIV [SERVIZI PER LA P.A. E PER LA COLLETTIVITA'] (J59I25000250001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J59I25000250001)  
  **Predicted** If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-09-02.  
  **Happened** 2026-04-03, 388 days later: SPORT E SALUTE S.P.A., SERVIZIO DI SUPPORTO ALLE CERIMONIE DI APERTURA E CHIUSURA FASE NAZIONALE DEI NUOVI GIOCHI DELLA GIOVENTÙ. [anac:BB240878C5:J59I25000250001](https://dettaglio-cig.anticorruzione.it/cig/BB240878C5)

Signals with no tender (false alarms): 2024-01-10 PROVINCIA AUTONOMA DI BOLZANO (B53C24000000005); 2024-06-14 COMUNE DI LAGONEGRO - PZ - (G64D24002670007); 2024-12-06 AZIENDA UNITA' SANITARIA LOCALE ROMA F (H81H24000420002).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

## Earlier claim
- {"where": "first-build/out/backtest.md table A; WRITEUP.md section 2 (Italian project codes); AUDIT.md sections 0 and 3", "n_signals": 21262, "hit_rate": 0.08, "median_lead_days": 81, "baseline": null, "verdict": "PROVEN", "text": "CUP-V1: 21,262 signals; any 7,543 (35%); competitive 2,382 (11%); big competitive 1,607 (8%), 1,369 within 12 months (6%), median 81 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-10-30; plus lab/corpus_extra/it-anac-cig-cup.jsonl (56896 tenders). Thresholds: lab/bench.py, top of file.
