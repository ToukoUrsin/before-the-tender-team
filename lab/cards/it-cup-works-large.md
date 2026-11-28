# PROVEN: Italy: project code (CUP) registered for a works project of EUR 5,404,000 or more

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a works project of EUR 5,404,000 or more appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2901 in the file, 2901 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 562 of 2901 (95% interval 18% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 83%; n=2749) |
| Baseline 2: matched organisations without the signal | 65% (736 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 2.03 (95% interval 1.94 to 2.13) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.29 (95% interval 1.25 to 1.33) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 173 of 1222 codes ever seen in a notice |
| Lead time (signal to tender) | median 202.0 days; middle half 64.0 to 375.0; 86% at least 30 days ahead (n=562) |
| Real tenders in scope | 20113; caught 587 (2.9%); missed 19526 |
| Of those in Viran's dataset | 164 in scope, 0 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 2901 | 18% (512) | 2.6% (504 of 19036) | 1.99 |
| balanced | 40000.0 | 2901 | 19% (562) | 2.9% (587 of 20113) | 2.03 |
| wide | 0.0 | 2901 | 20% (580) | 3.1% (645 of 21027) | 2.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2901 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 21% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 63 of 751 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.03 (95% interval 1.94 to 2.13) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2901 of 2901 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 6.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 202.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-15: before 21% (434 of 2032), after 15% (128 of 869)

## Leakage
- Signals with any linked tender: 751. Tender on or before the signal (and none after): 46. Same procedure as the signal: 0. Share not ahead: 6.1%.
- Hits inside 7 days: 28 (5.0%). Signals dated by an archive copy or an estimate: 2901. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1222; already in a notice on or before the signal date: 173; only ever in awards, direct awards or prior notices (no call): 471.

## Out of time
- cut 2025-01-15: before 21% (434 of 2032), after 15% (128 of 869). Holds.

## Organisations
- 2752 organisations in the signals, 2602 found as buyers in the corpus (586 exact name, 379 by name inside name, 54 by key words, 1583 by national id); 150 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-18: COMUNE DI BUONALBERGO - BENEVENTO -, LAVORI DI DIFESA IDROGEOLOGICA E REGIMAZIONE DELLE ACQUE SUPERFICIALI DELLE ZONE RURALI DEL COMUNE DI BUONALBERGO (BN)*AREE RURALI*DIFESA IDROGEOLOGICA REGIMAZIONE ACQUE SUPERFICIALI [INFRASTRUTTURE AMBIENTALI E RISORSE IDRICHE] (D28H24000020005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D28H24000020005)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-07-11.  
  **Happened** 2024-08-06, 201 days later: AMMINISTRAZIONE PROVINCIALE AVELLINO, AFFIDAMENTO SERVIZI TECNICI DI ARCHITETTURA ED INGEGNERIA PER PROGETTAZIONE DI FATTIBILITA' TECNICA ED ECONOMICA PER LAVORI DI DIFESA IDROGEOLOGICA E REGIMAZIONE DELLE ACQUE SUPERFICIALI DELLE ZONE RU. [anac:B2B51FAE9B:D28H24000020005](https://dettaglio-cig.anticorruzione.it/cig/B2B51FAE9B)
- **Saw** 2024-02-24: AZIENDA STRADE LAZIO - ASTRAL S.P.A., FERROVIA ROMA-VITERBO - RINNOVO TE TRATTA EXTRAURBANA CATALANO - VITERBO*FERROVIA ROMA-VITERBO*FERROVIA ROMA-VITERBO - RINNOVO TE TRATTA EXTRAURBANA CATALANO - VITERBO [INFRASTRUTTURE DI TRASPORTO] (C87D24000040001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C87D24000040001)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-08-17.  
  **Happened** 2025-03-05, 375 days later: AZIENDA STRADE LAZIO - ASTRAL S.P.A, LOTTO 2 - RINNOVO DELLA LINEA AEREA NELLA TRATTA EXTRAURBANA TRA CATALANO E VITORCHIANO. [anac:B5E224DDA5:C87D24000040001](https://dettaglio-cig.anticorruzione.it/cig/B5E224DDA5)
- **Saw** 2024-09-17: AZIENDA SOCIO SANITARIA TERRITORIALE GRANDE OSPEDALE METROPOLITANO NIGUARDA - MILANO, LIVIGNO, BORMIO*VIA FREITA 1521/B*ADEGUAMENTO ATTIVITA' PER GIOCHI OLIMPICI INVERNALI - LIVIGNO [INFRASTRUTTURE SOCIALI] (H42C23000250002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H42C23000250002)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-03-11.  
  **Happened** 2024-11-20, 64 days later: AZIENDA SOCIO SANITARIA TERRITORIALE (ASST) GRANDE OSPEDALE METROPOLITANO NIGUARDA, AUTO ELETTRICA A TRAZIONE INTEGRALE 4X4. [anac:B4534D239A:H42C23000250002](https://dettaglio-cig.anticorruzione.it/cig/B4534D239A)
- **Saw** 2025-01-07: COMUNE DI CAGLIARI - CA -, RECUPERO E RESTAURO DELLA PASSEGGIATA PEDONALE VIALE REGINA ELENA*COMUNE DI CAGLIARI*RECUPERO E RESTAURO DELLA PASSEGGIATA PEDONALE VIALE REGINA ELENA [INFRASTRUTTURE DI TRASPORTO] (G29J24002560006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G29J24002560006)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-07-01.  
  **Happened** 2026-04-30, 478 days later: COMUNE DI CAGLIARI, LOTTO N. 2: SERVIZIO DI PFTE, PROGETTAZIONE ESECUTIVA E COORDINAMENTO SICUREZZA IN FASE DI PROGETTAZIONE DELLA RIQUALIFICAZIONE FUNZIONALE DELL'ASSE STRADALE DEL VIALE REGINA ELENA. [anac:BB74191E5D:G29J24002560006](https://dettaglio-cig.anticorruzione.it/cig/BB74191E5D)
- **Saw** 2025-02-26: - COMMISSARIO DELEGATO RISCHIO IDROGEOLOGICO SICILIA EX DPCM 10.12.2010 E OPCM 09.07.2010 N. 3886, LAVORI DI RIEFFICIENTAMENTO DEL FIUME DITTAINO NEI TERRITORI  COMUNALI DI AGIRA, REGALBUTO, CATENANUOVA E RAMACCA, NEL TRATTO  COMPRESO TRA LO SVINCOLO A19 DI AGIRA (EN)  E IL PONTE SULLA SS192 DI CATENANUOVA (EN)*VIA PR [INFRASTRUTTURE AMBIENTALI E RISORSE IDRICHE] (G98H25000190007). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G98H25000190007)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-08-20.  
  **Happened** 2025-03-20, 22 days later: UFF. DEL COMM.STRAORD.DEL.PER L ATTUAZ.DEGLI INTERV.PER LA MITIGAZIONE RISCHIO IDROGEOLOGICO, SERVIZI DI INGEGNERIA E ARCHITETTURA. [anac:B61D58269B:G98H25000190007](https://dettaglio-cig.anticorruzione.it/cig/B61D58269B)

Signals with no tender (false alarms): 2024-01-11 COMUNE DI ROFRANO - SALERNO - (B78H23015910009); 2024-07-06 MINISTERO DELLA DIFESA (D45I24000180005); 2024-12-31 COMUNE DI VIETRI SUL MARE - SA - (F18H24001690001).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

## Earlier claim
- {"where": "first-build/out/backtest.md table A; WRITEUP.md section 2 (Italian project codes); AUDIT.md sections 0 and 3", "n_signals": 2901, "hit_rate": 0.22, "median_lead_days": 252, "baseline": null, "verdict": "PROVEN", "text": "CUP-W1: 2,901 signals; any 1,156 (40%); competitive 725 (25%); big competitive 647 (22%), 394 within 12 months (14%), median 252 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-10-30; plus lab/corpus_extra/it-anac-cig-cup.jsonl (56896 tenders). Thresholds: lab/bench.py, top of file.
