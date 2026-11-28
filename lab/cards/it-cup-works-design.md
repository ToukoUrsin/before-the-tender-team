# PROVEN: Italy: project code (CUP) registered for a works project of EUR 2.16m to 5.404m (design-services tender expected)

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5762 in the file, 5762 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 809 of 5762 (95% interval 13% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 76%; n=5160) |
| Baseline 2: matched organisations without the signal | 50% (740 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 2.29 (95% interval 2.20 to 2.39) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.53 (95% interval 1.48 to 1.58) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 239 of 2191 codes ever seen in a notice |
| Lead time (signal to tender) | median 231.0 days; middle half 85.0 to 378.0; 88% at least 30 days ahead (n=809) |
| Real tenders in scope | 22903; caught 664 (2.9%); missed 22239 |
| Of those in Viran's dataset | 152 in scope, 0 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 5762 | 13% (721) | 2.6% (559 of 21402) | 2.20 |
| balanced | 40000.0 | 5762 | 14% (809) | 2.9% (664 of 22903) | 2.29 |
| wide | 0.0 | 5762 | 14% (826) | 2.9% (707 of 24019) | 2.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5762 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 13% to 15% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 91 of 1175 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.29 (95% interval 2.20 to 2.39) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5762 of 5762 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 6.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 231.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-18: before 16% (637 of 4046), after 10% (172 of 1716)

## Leakage
- Signals with any linked tender: 1175. Tender on or before the signal (and none after): 78. Same procedure as the signal: 0. Share not ahead: 6.6%.
- Hits inside 7 days: 13 (1.6%). Signals dated by an archive copy or an estimate: 5762. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2191; already in a notice on or before the signal date: 239; only ever in awards, direct awards or prior notices (no call): 1016.

## Out of time
- cut 2025-01-18: before 16% (637 of 4046), after 10% (172 of 1716). Holds.

## Organisations
- 5448 organisations in the signals, 4854 found as buyers in the corpus (884 exact name, 1191 by name inside name, 122 by key words, 2657 by national id); 594 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-01: FIRENZE PARCHEGGI, AGGIORNAMENTO E UPGRADE MEDIANTE FORNITURA CON POSA IN OPERA PER LAMMODERNAMENTO COMPLETO SISTEMI DI ESAZIONE SKIDATA*PIAZZA ANNIGONI 4*AGGIORNAMENTO E UPGRADE MEDIANTE FORNITURA CON POSA IN OPERA PER LAMMODERNAMENTO C [INFRASTRUTTURE DI TRASPORTO] (G16F24000040005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G16F24000040005)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-23.  
  **Happened** 2024-07-25, 85 days later: FIRENZE PARCHEGGI S.P.A., SERVIZIO DI AGGIORNAMENTO E UPGRADE MEDIANTE FORNITURA CON POSA IN OPERA PER L'AMMODERNAMENTO COMPLETO SISTEMI DI ESAZIONE SKIDATA DA AFFIDARE MEDIANTE AFFIDAMENTO DIRETTO AI SENSI DEL D.LGS. 36/2023. [anac:B2975ABEA9:G16F24000040005](https://dettaglio-cig.anticorruzione.it/cig/B2975ABEA9)
- **Saw** 2024-05-01: COMUNE DI BRISIGHELLA - RAVENNA -, COMUNALE VALPIANA*VIA VALPIANA*SERIE DI MOVIMENTI FRANOSI SU VIA VALPIANA NEL COMUNE DI BRISIGHELLA CHE HANNO INTERESSATO QUASI TUTTA LA SEDE STRADALE. STRADA CON LIMITAZIONI DI PERCORRIBILITÀ - ALLUVIONE MAGGIO 2023 [INFRASTRUTTURE DI TRASPORTO] (H57H24001070002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H57H24001070002)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-23.  
  **Happened** 2025-08-08, 464 days later: CONSAP CONCESSIONARIA SERVIZI ASSICURATIVI PUBBLICI S.P.A., SERVIZI DI INGEGNERIA, AVENTE AD OGGETTO LE ATTIVITÀ PROGETTAZIONE E DIREZIONE DEI LAVORI NONCHÉ DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE , AI SENSI DELL' ART. 41 D. LGS. N. 36/2023 E RE. [anac:B7F27D1D76:H57H24001070002](https://dettaglio-cig.anticorruzione.it/cig/B7F27D1D76)
- **Saw** 2024-05-22: soggetto privato, RIPRISTINO AMBIENTALE VASCHE I  II  III  DISCARICA PER RIFIUTI NON PERICOLOSI DI MASSERANO*VIA XXV APRILE*RIPRISTINO AMBIENTALE VASCHE I  II  III  DISCARICA PER RIFIUTI NON PERICOLOSI DI MASSERANO [INFRASTRUTTURE AMBIENTALI E RISORSE IDRICHE] (G51I24000060005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G51I24000060005)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-11-13.  
  **Happened** 2024-06-18, 27 days later: AMMINISTRAZIONE PROVINCIALE DI BIELLA, RIPRISTINO AMBIENTALE STRALCIO I II III VASCA PER SEAB SPA. [anac:B21F2618B1:G51I24000060005](https://dettaglio-cig.anticorruzione.it/cig/B21F2618B1)
- **Saw** 2024-12-11: COMUNE DI MERCATO SAN SEVERINO - SALERNO -, INTERVENTO DI AMPLIAMENTO DEL CIVICO CIMITERO PRESSO LOCALITA' COSTA NEL COMUNE DI MERCATO SAN SEVERINO (SA)*VIA CIMITERO N. 35*INTERVENTO DI AMPLIAMENTO DEL CIVICO CIMITERO PRESSO LOCALITA' COSTA NEL COMUNE DI MERCATO S [INFRASTRUTTURE SOCIALI] (J18C24001240004). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J18C24001240004)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-06-04.  
  **Happened** 2025-07-30, 231 days later: CENTRALE UNICA DI COMMITTENZA TRA I COMUNI DI NOCERA INFERIORE, ANGRI, MERCATO SAN SEVERINO E CASTEL SAN GIORGIO, PROCEDURA APERTA PER L'APPALTO INTEGRATO PER LA PROGETTAZIONE ESECUTIVA E REALIZZAZIONE DELLE OPERE DI: AMPLIAMENTO DEL CIVICO CIMITERO PRESSO LOCALITÀ COSTA – 1° LOTTO FUNZIONALE. CUP: J18C2400124000. [anac:B7CF3AC17F:J18C24001240004](https://dettaglio-cig.anticorruzione.it/cig/B7CF3AC17F)
- **Saw** 2025-02-07: COMUNE DI TORELLA DEI LOMBARDI - AVELLINO -, ADEGUAMENTO ANTISISMICO DELL'EDIFICIO SCOLASTICO DI PROPRIETÀ DEL COMUNE*VIA A. RISI*ADEGUAMENTO ANTISISMICO DELL'EDIFICIO SCOLASTICO DI PROPRIETÀ DEL COMUNE [INFRASTRUTTURE SOCIALI] (B55E24001150001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B55E24001150001)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-08-01.  
  **Happened** 2026-02-20, 378 days later: COMUNE DI TORELLA DEI LOMBARDI, ADEGUAMENTO ANTISISMICO DELL'EDIFICIO SCOLASTICO DI PROPRIETÀ DEL COMUNE. [anac:BA79B9CC5D:B55E24001150001](https://dettaglio-cig.anticorruzione.it/cig/BA79B9CC5D)

Signals with no tender (false alarms): 2024-01-10 soggetto privato (C25H22003670005); 2024-07-02 CONSORZIO DI BONIFICA DELLE MARCHE (B18H24000800002); 2025-01-17 COMUNE DI BISACCIA - AVELLINO - (D68H24001750001).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

## Earlier claim
- {"where": "first-build/out/backtest.md table A; WRITEUP.md section 2 (Italian project codes); AUDIT.md sections 0 and 3", "n_signals": 5762, "hit_rate": 0.18, "median_lead_days": 323, "baseline": null, "verdict": "PROVEN", "text": "CUP-D1: 5,762 signals; any 2,135 (37%); competitive 1,161 (20%); big competitive 1,044 (18%), 570 within 12 months (10%), median 323 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-10-30; plus lab/corpus_extra/it-anac-cig-cup.jsonl (56896 tenders). Thresholds: lab/bench.py, top of file.
