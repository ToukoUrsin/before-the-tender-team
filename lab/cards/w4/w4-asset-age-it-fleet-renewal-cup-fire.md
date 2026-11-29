# DEAD: Italy: project code to buy fire vehicles -> vehicle tender lot under a non-direct procedure quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy fire vehicles, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 88% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 95 in the file, 95 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.3%: 6 of 95 (95% interval 2.9% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 54% (organisation level; after the signal: 97%; n=92) |
| Baseline 2: matched organisations without the signal | 96% (60 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.77 (95% interval 1.46 to 2.14) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.95 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 63 of 69 codes ever seen in a notice |
| Lead time (signal to tender) | median 310.0 days; middle half 80.0 to 431.2; 67% at least 30 days ahead (n=6) |
| Real tenders in scope | 1113; caught 6 (0.5%); missed 1107 |
| Of those in Viran's dataset | 11 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 95 | 4.2% (4) | 0.3% (3 of 1113) | 1.77 |
| balanced | 540 | 95 | 6.3% (6) | 0.5% (6 of 1113) | 1.77 |
| wide | 1095 | 8 | 25% (2) | 0.5% (6 of 1113) | 1.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 95 scoreable signals (need 30)
- FAIL **hit rate**: 6.3%, 95% interval 2.9% to 13% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 44 of 48 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.77 (95% interval 1.46 to 2.14) over a baseline of 54%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 88% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 310.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 15% (2 of 13), after 4.9% (4 of 82)

## Leakage
- Signals with any linked tender: 48. Tender on or before the signal (and none after): 42. Same procedure as the signal: 0. Share not ahead: 88%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 95. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 69; already in a notice on or before the signal date: 63; only ever in awards, direct awards or prior notices (no call): 21.

## Out of time
- cut 2023-12-19: before 15% (2 of 13), after 4.9% (4 of 82). Does not hold.

## Organisations
- 15 organisations in the signals, 13 found as buyers in the corpus (4 exact name, 1 by name inside name, 1 by key words, 7 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: MINISTERO DELL'INTERNO, MINISTERO DELL'INTERNO DIPARTIMENTO DEI VIGILI DEL FUOCO, DEL SOCCORSO PUBBLICO E DELLA DIFESA CIVILE DIREZIONE CENTRALE PER LE RISORSE LOGISTICHE E STRUMENTALI*VIA CAVOUR, N. 5 - CAP 00184*N.100 AUTOBOTTIPOMPA PER SOCCORSO AEROPORTUALE ALIMENTATI A GAS BIOMETANO SECONDO LA DIRET [fire vehicle] (F59I22000350006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F59I22000350006)  
  **Predicted** If a public body or transport company registers a project code to buy fire vehicles, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-06-10, 21 days later: MINISTERO DELL INTERNO-DIPARTIMENTO DEI VIGILI DEL FUOCO, SOCCORSO PUBBLICO E DIFESA CIVILE, N.100 AUTOBOTTIPOMPA PER SOCCORSO AEROPORTUALE ALIMENTATI A GAS BIOMETANO SECONDO LA DIRETTIVA RED II. [anac:9209403FC2:F59I22000350006](https://dettaglio-cig.anticorruzione.it/cig/9209403FC2)
- **Saw** 2022-05-20: MINISTERO DELL'INTERNO, MINISTERO DELL'INTERNO DIPARTIMENTO DEI VIGILI DEL FUOCO, DEL SOCCORSO PUBBLICO E DELLA DIFESA CIVILE DIREZIONE CENTRALE PER LE RISORSE LOGISTICHE E STRUMENTALI*VIA CAVOUR, N. 5 CAP 00184*N. 100 AUTOMPOMPESERBATOIO (APS) A DUE ASSI CON MOTORIZZAZIONE A BIOMETANO [fire vehicle] (F59I22000340006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F59I22000340006)  
  **Predicted** If a public body or transport company registers a project code to buy fire vehicles, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-06-10, 21 days later: MINISTERO DELL INTERNO-DIPARTIMENTO DEI VIGILI DEL FUOCO, SOCCORSO PUBBLICO E DIFESA CIVILE, N.100 AUTOPOMPASERBATOIO PER SOCCORSO URBANO ALIMENTATI A GAS BIOMETANO SECONDO LA DIRETTIVA RED II. [anac:92093682E4:F59I22000340006](https://dettaglio-cig.anticorruzione.it/cig/92093682E4)
- **Saw** 2024-02-14: REGIONE AUTONOMA DELLA SARDEGNA, FORNITURA DI AUTOMEZZI FUORISTRADA TIPO PICK-UP PER IL POTENZIAMENTO DEL PARCO MEZZI ANTINCENDIO*VIA VITTORIO VENETO*AUTOMEZZI FUORISTRADA TIPO PICK-UP [fire vehicle] (E20A23000000002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E20A23000000002)  
  **Predicted** If a public body or transport company registers a project code to buy fire vehicles, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-10-28, 257 days later: Regione Autonoma della Sardegna - Presidenza - Direzione Generale della Centrale Regionale di Committenza - Servizio Spesa Comune, Fornitura di n. 94 automezzi fuoristrada tipo pick-up con cassone ribaltabile e dotati di allestimento AIB polivalente. [ted:652478-2024](https://ted.europa.eu/en/notice/-/detail/652478-2024)
- **Saw** 2024-02-14: COMUNITA' MONTANA ALTA IRPINIA, INTERVENTI DI PREVENZIONE DEGLI INCENDI BOSCHIVI E DI INTEFACCIA ATTRAVERSO LA SORVEGLIANZA ARMATA MEDIANTE L'ACQUISTO E L'ATTIVAZIONE DI AUTOVEICOLI AIB*TERRITORIO DI TUTTI I COMUNI MEMBRI DELLA COMUNITA' MONTANA ALTA IRPINIA*N. 4 MEZZI AIB 4X4 PICK UP  CON ALLESTIMENTO COMPLETO [fire vehicle] (H51J22000230003). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H51J22000230003)  
  **Predicted** If a public body or transport company registers a project code to buy fire vehicles, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-02-11, 363 days later: COMUNITA' MONTANA PARTENIO VALLE DI LAURO, MEZZI E ATTREZZATURE PER ANTINCENDIO BOSCHIVO AREA INTERNA ALTA IRPINIA A VALERE SU RISORSE DGR N. 311/2022. [anac:B58E02C151:H51J22000230003](https://dettaglio-cig.anticorruzione.it/cig/B58E02C151)
- **Saw** 2024-02-14: AGENZIA FORESTALE REGIONALE DELL'UMBRIA, REGIONE UMBRIA COMUNI AREA INTERNA VALNERINA - NORCIA COMUNE CAPOFILA*NORCIA*MEZZI ED ATTREZZATURE PER ANTINCENDIO BOSCHIVO [fire vehicle] (E51G22000050001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E51G22000050001)  
  **Predicted** If a public body or transport company registers a project code to buy fire vehicles, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-05-13, 454 days later: AGENZIA FORESTALE REGIONALE, FORNITURA DI N.1 AUTOCARRO 4X4 DI MASSA ALMENO 130 Q.LI COMPLETO DI MODULO ANTINCENDIO. [anac:B6D177BE0A:E51G22000050001](https://dettaglio-cig.anticorruzione.it/cig/B6D177BE0A)

Signals with no tender (false alarms): 2024-02-14 REGIONE AUTONOMA VALLE D'AOSTA (B69I22011280002); 2023-06-05 MINISTERO DELL'INTERNO (F59I23000260006); 2024-02-14 MINISTERO DELL'INTERNO (F59J21005580001).
Tenders with no signal (misses): [v:place_vda:IT:1341011-Bando](https://place-vda.aflink.it/portalegare/index.php/bandi?getdettaglio=yes&bando=1341011&tipobando=Bando&tipoDoc=BANDO_GARA_PORTALE&xslt=XSLT_BANDO_GARA_PORTALE&scadenzaBando=2026-11-03T12%3A00%3A00) 2026-10-28; [ted:743666-2026](https://ted.europa.eu/en/notice/-/detail/743666-2026) 2026-10-27; [ted:738431-2026](https://ted.europa.eu/en/notice/-/detail/738431-2026) 2026-10-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.
