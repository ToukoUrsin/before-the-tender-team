# PARTIAL: Italy: project code (CUP) registered for a supplies project of EUR 216,000 or more

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a supplies project of EUR 216,000 or more appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (461 of 1272 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.39 (95% interval 2.28 to 2.52) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (31% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 3804 in the file, 3804 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 785 of 3804 (95% interval 19% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 79%; n=3481) |
| Baseline 2: matched organisations without the signal | 58% (726 control organisations) |
| Same organisations, same length of time just before the signal | 70% |
| Lift over random days | 2.39 (95% interval 2.28 to 2.52) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.37 (95% interval 1.32 to 1.41) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 638 of 2042 codes ever seen in a notice |
| Lead time (signal to tender) | median 58.0 days; middle half 11.0 to 234.0; 58% at least 30 days ahead (n=785) |
| Real tenders in scope | 21289; caught 1152 (5.4%); missed 20137 |
| Of those in Viran's dataset | 161 in scope, 3 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 3804 | 12% (442) | 2.4% (470 of 19289) | 2.22 |
| balanced | 40000.0 | 3804 | 21% (785) | 5.4% (1152 of 21289) | 2.39 |
| wide | 0.0 | 3804 | 21% (808) | 6.8% (1545 of 22705) | 2.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3804 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 19% to 22% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 461 of 1272 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.39 (95% interval 2.28 to 2.52) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3804 of 3804 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 31% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-12: before 18% (478 of 2673), after 27% (307 of 1131)

## Leakage
- Signals with any linked tender: 1272. Tender on or before the signal (and none after): 393. Same procedure as the signal: 0. Share not ahead: 31%.
- Hits inside 7 days: 130 (17%). Signals dated by an archive copy or an estimate: 3804. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2042; already in a notice on or before the signal date: 638; only ever in awards, direct awards or prior notices (no call): 770.

## Out of time
- cut 2025-03-12: before 18% (478 of 2673), after 27% (307 of 1131). Holds.

## Organisations
- 3248 organisations in the signals, 2947 found as buyers in the corpus (542 exact name, 904 by name inside name, 94 by key words, 1407 by national id); 301 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-06: AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE (ASU FC), AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE (ASU FC)*VIA POZZUOLO, 330*INTERVENTI RELATIVI AD APPARECCHIATURE BIOMEDICALI [INFRASTRUTTURE SOCIALI] (F24E24000100002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F24E24000100002)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-02-28.  
  **Happened** 2025-09-25, 384 days later: AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE, PROCEDURA NEGOZIATA TELEMATICA AI SENSI DELL'ART.76 DEL D.LGS. 36/2023 E S.M.I. PER L'AFFIDAMENTO DELLA FORNITURA ED INSTALLAZIONE SISTEMA PER LA DEAMBULAZIONE ROBOTIZZATA SECONDO LE ESIGENZE DELL'IMF. [anac:B8642F6219:F24E24000100002](https://dettaglio-cig.anticorruzione.it/cig/B8642F6219)
- **Saw** 2024-09-20: ISTITUTO COMPRENSIVO I.C. COMO BORGOVICO - COMO (COD.MECC. COIC845005 2020-2021), ISTITUTO COMPRENSICO COMO BORGOVICO COMO*VIA BORGOVICO*ACQUISTO DI AUSILI E STRUMENTI PER STUDENTI CON DISABILITÀ E CORRELATI SERVIZI DI UTILIZZO [INFRASTRUTTURE SOCIALI] (E14D21000560006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E14D21000560006)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-03-14.  
  **Happened** 2025-05-12, 234 days later: ISTITUTO COMPRENSIVO COMO BORGOVICO, CTS ACQUISTO AUSILI DIDATTICI. [anac:B6CC3EB8CF:E14D21000560006](https://dettaglio-cig.anticorruzione.it/cig/B6CC3EB8CF)
- **Saw** 2024-12-31: REGIONE CALABRIA, POTENZIAMENTO DELLA COLONNA MOBILE REGIONALE. DIPARTIMENTO PROTEZIONE CIVILE - REGIONE CALABRIA*VIALE EUROPA, LOC. GERMANETO.*MEZZI E ATTREZZATURE [SERVIZI PER LA P.A. E PER LA COLLETTIVITA'] (J69I24002200007). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J69I24002200007)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-06-24.  
  **Happened** 2025-02-27, 58 days later: REGIONE CALABRIA, FORNITURA DI ATTREZZATURE MOVIMENTO TERRA:-N° 4 ESCAVATORI CINGOLATI 210 QLI – COMPLETI DI ACCESSORI;-N° 4 PALE GOMMATE 240 QLI - COMPLETO ACCESSORI;-N° 1 MOTRICE;-N° 1 SEMIRIMORCHIO CON RIBASSI E RAM. [anac:B5D1523E9D:J69I24002200007](https://dettaglio-cig.anticorruzione.it/cig/B5D1523E9D)
- **Saw** 2025-04-17: COMUNE DI CORIGLIANO D'OTRANTO - LECCE -, ISTITUTO COMPRENSIVO ETTORE BIANCO*VIA PESCHIULLI*EFFICIENTAMENTO ENERGETICO DELL'ISTITUO COMPRENSIVO E. BIANCO MEDIANTE L'ACQUISTO DI PRODOTTI POC/CSE 2025 [INFRASTRUTTURE SOCIALI] (C54D25000480001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C54D25000480001)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-10-09.  
  **Happened** 2025-04-28, 11 days later: COMUNE DI CORIGLIANO D'OTRANTO, CLIMATIZZAZIONE. [anac:B6A5D0F2ED:C54D25000480001](https://dettaglio-cig.anticorruzione.it/cig/B6A5D0F2ED)
- **Saw** 2025-04-19: COMUNE DI CARBONIA - CI -, AVVISO C.S.E. 2025 - COMUNI PER LA SOSTENIBILITÀ E LEFFICIENZA ENERGETICA - INTERVENTO DI EFFICIENTAMENTO ENERGETICO DELLA SCUOLA PRIMARIA SERBARIU A CARBONIA, COD. ARES 1110090297- IMPIANTO A POMPA DI CALORE PER LA CLI [INFRASTRUTTURE SOCIALI] (G44D25001230001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G44D25001230001)  
  **Predicted** If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-10-11.  
  **Happened** 2025-04-23, 4 days later: COMUNE DI CARBONIA, RIQUALIFICAZIONE ENERGETICA , SCUOLA PRIMARIA IS MEIS DI VIA NICOTERA FOTOVOLTAICO AVVISO PUBBLICO COMUNI PER LA SOSTENIBILITÀ E L'EFFICIENZA ENERGETICA - C.S.E. 2025-MASE. [anac:B69C57CDAA:G44D25001230001](https://dettaglio-cig.anticorruzione.it/cig/B69C57CDAA)

Signals with no tender (false alarms): 2024-01-10 COMUNITA' MONTANA VAL VENOSTA (I69C23000380007); 2024-09-20 AZIENDA SANITARIA LOCALE VCO OMEGNA (B44E24000560002); 2025-01-25 COMUNE DI ROSIGNANO MARITTIMO - LI - (F34F25000130004).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

## Earlier claim
- {"where": "first-build/out/backtest.md table A; WRITEUP.md section 2 (Italian project codes); AUDIT.md sections 0 and 3", "n_signals": 3804, "hit_rate": 0.16, "median_lead_days": 108.5, "baseline": null, "verdict": "PROVEN", "text": "CUP-S1: 3,804 signals; any tender lot 2,019 (53%); competitive 1,251 (33%); competitive and >= EUR 216,000: 608 (16%), 477 within 12 months (13%), median lead 108.5 days. WRITEUP/film said \"53% at 190 days\" (AUDIT: wrong as worded; 559 hits had a lot within 8 days of creation)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-10-30; plus lab/corpus_extra/it-anac-cig-cup.jsonl (56896 tenders). Thresholds: lab/bench.py, top of file.
