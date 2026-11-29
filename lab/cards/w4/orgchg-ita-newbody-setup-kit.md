# DEAD: Italy: body newly listed in IndicePA with no earlier TED call -> set-up kit calls (treasury, insurance, payroll, IT) within 24 months

**Idea.** A legally new body has to buy its set-up kit: a treasury bank (servizio di tesoreria), insurance and an insurance broker, payroll services, IT systems. Test whether new Italian bodies publish such calls on TED sooner than existing bodies of the same IndicePA category.
**Rule.** If a body is newly listed in IndicePA and never published a call on TED before, expect a call for tenders from it for treasury or banking services (CPV 66.1), insurance or insurance brokerage (CPV 66.5), payroll services (CPV 79211110, 79631000) or IT systems and software (CPV 48, 72) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** IndicePA open data (AgID), datasets amministrazioni, aree-organizzative-omogenee and aree-organizzative-omogenee-cessate, CC BY 4.0

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.79 to 1.17, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 4972 in the file, 1356 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 171 of 1356 (95% interval 11% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 13%; n=1356) |
| Baseline 2: matched organisations without the signal | 37% (176 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 0.96 (95% interval 0.79 to 1.17) |
| Lift over matched organisations | 0.34 (95% interval 0.29 to 0.40) |
| Lead time (signal to tender) | median 232.0 days; middle half 104.5 to 365.5; 92% at least 30 days ahead (n=171) |
| Real tenders in scope | 991; caught 281 (28%); missed 710 |
| Of those in Viran's dataset | 4 in scope, 4 caught |

## What to tune: how long we wait for the new body's set-up kit call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1390 | 9.6% (133) | 18% (182 of 991) | 0.99 |
| balanced | 549 | 1356 | 13% (171) | 28% (281 of 991) | 0.96 |
| wide | 730 | 1291 | 15% (198) | 37% (366 of 991) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1356 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.79 to 1.17) over a baseline of 13%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.34 (95% interval 0.29 to 0.40) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 4971 of 4972 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 232.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-03-08: before 12% (115 of 949), after 14% (56 of 407)

## Leakage
- Signals with any linked tender: 270. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (2.3%). Signals dated by an archive copy or an estimate: 4971. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-08: before 12% (115 of 949), after 14% (56 of 407). Does not hold.

## Organisations
- 4972 organisations in the signals, 1473 found as buyers in the corpus (193 exact name, 257 by name inside name, 526 by key words, 497 by national id); 3499 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-17: Collegio Delle Ostetriche della Provincia di Mantova, New entry in IndicePA, category: Federazioni Nazionali, Ordini, Collegi e Consigli Professionali (80016900203). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22cdopm%22%7D)  
  **Predicted** If a body is newly listed in IndicePA and never published a call on TED before, expect a call for tenders from it for treasury or banking services (CPV 66.1), insurance or insurance brokerage (CPV 66.5), payroll services (CPV 79211110, 79631000) or IT systems and software (CPV 48, 72) within 730 days. Window closes 2023-09-17.  
  **Happened** 2023-06-14, 454 days later: PROVINCIA DI MANTOVA, APPALTO DEI SERVIZI ASSICURATIVI INERENTI ALLA COPERTURA ALL RISKS DEL PATRIMONIO IMMOBILIARE E MOBILIARE DELLA PROVINCIA DI MANTOVA. [ted:352687-2023](https://ted.europa.eu/en/notice/-/detail/352687-2023)
- **Saw** 2022-09-22: Ordine Dottori Agronomi e Dottori Forestali della Provincia di Verona, New entry in IndicePA, category: Federazioni Nazionali, Ordini, Collegi e Consigli Professionali (80054630233). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22odadfpv%22%7D)  
  **Predicted** If a body is newly listed in IndicePA and never published a call on TED before, expect a call for tenders from it for treasury or banking services (CPV 66.1), insurance or insurance brokerage (CPV 66.5), payroll services (CPV 79211110, 79631000) or IT systems and software (CPV 48, 72) within 730 days. Window closes 2024-03-24.  
  **Happened** 2022-10-31, 39 days later: Provincia di Verona, Affidamento dei Servizi assicurativi della Provincia di Verona  per il periodo dal 31 dicembre 2022 al 31 dicembre 2025. [ted:602792-2022](https://ted.europa.eu/en/notice/-/detail/602792-2022)
- **Saw** 2022-12-15: BACINO IMBRIFERO MONTANO DELL'ADIGE CONSORZIO DEI COMUNI DELLA PROVINCIA DI BELLUNO, New entry in IndicePA, category: Consorzi di Bacino Imbrifero Montano (90000870254). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22UHSUCNQE%22%7D)  
  **Predicted** If a body is newly listed in IndicePA and never published a call on TED before, expect a call for tenders from it for treasury or banking services (CPV 66.1), insurance or insurance brokerage (CPV 66.5), payroll services (CPV 79211110, 79631000) or IT systems and software (CPV 48, 72) within 730 days. Window closes 2024-06-16.  
  **Happened** 2023-03-29, 104 days later: Provincia di Belluno, servizio copertura assicurativa All Risks patrimonio della Provincia di Belluno per il periodo dal 30/06/2023 al 30/06/2026. [ted:188689-2023](https://ted.europa.eu/en/notice/-/detail/188689-2023)
- **Saw** 2022-12-22: AZIENDA SERVIZI MUNICIPALI RIETI SPA, New entry in IndicePA, category: Stazioni Appaltanti Gestori di Pubblici Servizi (90024440571). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22JZC70PTU%22%7D)  
  **Predicted** If a body is newly listed in IndicePA and never published a call on TED before, expect a call for tenders from it for treasury or banking services (CPV 66.1), insurance or insurance brokerage (CPV 66.5), payroll services (CPV 79211110, 79631000) or IT systems and software (CPV 48, 72) within 730 days. Window closes 2024-06-23.  
  **Happened** 2023-12-22, 365 days later: AZIENDA SERVIZI MUNICIPALI RIETI SPA, PROCEDURA APERTA TELEMATICA PER L’AFFIDAMENTO DELLE COPERTURE ASSICURATIVE. [ted:781547-2023](https://ted.europa.eu/en/notice/-/detail/781547-2023)
- **Saw** 2024-03-06: ACEA PINEROLESE INDUSTRIALE S.P.A., New entry in IndicePA, category: Gestori di Pubblici Servizi (05059960012). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22IA0L8MZT%22%7D)  
  **Predicted** If a body is newly listed in IndicePA and never published a call on TED before, expect a call for tenders from it for treasury or banking services (CPV 66.1), insurance or insurance brokerage (CPV 66.5), payroll services (CPV 79211110, 79631000) or IT systems and software (CPV 48, 72) within 730 days. Window closes 2025-09-06.  
  **Happened** 2024-10-24, 232 days later: ACEA PINEROLESE INDUSTRIALE S.P.A., PROCEDURA APERTA, SOPRA SOGLIA COMUNITARIA, PER L’AFFIDAMENTO IN APPALTO DEL SERVIZIO DI COPERTURA ASSICURATIVA DELLA RESPONSABILITA’ CIVILE AUTO E RISCHI DIVERSI PER IL PERIODO 31.12.2024 – 31.12.2028. [ted:647939-2024](https://ted.europa.eu/en/notice/-/detail/647939-2024)

Signals with no tender (false alarms): 2024-04-03 MONZA MOBILITA' S.R.L. (02689470967); 2021-07-15 Comune di Prossedi (00136690591); 2022-02-12 ISTRUZIONE SECONDARIA SUPERIORE - SALVADOR ALLENDE (80124490154).
Tenders with no signal (misses): [ted:824816-2026](https://ted.europa.eu/en/notice/-/detail/824816-2026) 2026-11-27; [ted:827688-2026](https://ted.europa.eu/en/notice/-/detail/827688-2026) 2026-11-27; [ted:811695-2026](https://ted.europa.eu/en/notice/-/detail/811695-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
