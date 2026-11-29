# PARTIAL: IT end of support: product version seen in a buyer's TED notice while its end date is already published (clock from the sighting, sighting-mid)

**Idea.** A buyer's notice shows it runs a product whose end-of-support day the vendor has already published. Expect an IT tender from that buyer that names the old product or its successor within two years of the sighting.
**Rule.** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices naming a product version + vendor lifecycle pages

**Verdict: PARTIAL.** fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 1281 in the file, 989 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 169 of 989 (95% interval 15% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 17%; n=833) |
| Baseline 2: matched organisations without the signal | 3.6% (2279 control organisations) |
| Same organisations, same length of time just before the signal | 8.6% |
| Lift over random days | 1.59 (95% interval 1.24 to 2.03) |
| Lift over matched organisations | 4.67 (95% interval 3.30 to 6.61) |
| Lead time (signal to tender) | median 277.0 days; middle half 98.0 to 516.0; 96% at least 30 days ahead (n=169) |
| Real tenders in scope | 41843; caught 323 (0.8%); missed 41520 |
| Of those in Viran's dataset | 364 in scope, 13 caught |

## What to tune: how long we wait after the sighting
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1183 | 10% (122) | 0.5% (208 of 41843) | 1.62 |
| balanced | 730 | 989 | 17% (169) | 0.8% (323 of 41843) | 1.59 |
| wide | 1095 | 755 | 23% (175) | 1.0% (425 of 41843) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 989 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 15% to 20% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.59 (95% interval 1.24 to 2.03) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.67 (95% interval 3.30 to 6.61) over a baseline of 3.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 277.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-25: before 19% (132 of 693), after 12% (37 of 296)

## Leakage
- Signals with any linked tender: 326. Tender on or before the signal (and none after): 0. Same procedure as the signal: 55. Share not ahead: 13%.
- Hits inside 7 days: 1 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1281.

## Out of time
- cut 2023-10-25: before 19% (132 of 693), after 12% (37 of 296). Holds.

## Organisations
- 1089 organisations in the signals, 1089 found as buyers in the corpus (515 exact name, 0 by name inside name, 0 by key words, 574 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-29: Všeobecná zdravotní pojišťovna České republiky, result notice 44982-2021 names Windows 10: "...Rámcová dohoda na nákup počítačů a notebooků včetně souvisejícího příslušenství s podporou OS Windows 10 Předmětem veřejné zakázky bylo uzavření rámcové dohody na dobu 36...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/44982-2021)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2023-01-29.  
  **Happened** 2021-03-30, 60 days later: Všeobecná zdravotní pojišťovna České republiky, Rámcová dohoda na nákup počítačů, notebooků a souvisejícího příslušenství. [ted:156653-2021](https://ted.europa.eu/en/notice/-/detail/156653-2021)
- **Saw** 2022-03-22: Metropolnet, a.s., planning notice 32092-2022 names Dynamics NAV 2009-2018 (Navision): "...e IS NAV Účelem VZ je zajištění dodávky SW komponent (licencí) a souvisejících služeb pro upgrade stávajícího ERP řešení zadavatele postaveného na IS NAV (MS Dynamics NAV...". Vendor end of support 2023-01-10.. [source](https://ted.europa.eu/en/notice/-/detail/32092-2022)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2024-03-21.  
  **Happened** 2024-01-04, 653 days later: Metropolnet, a.s., Upgrade IS NAV. [ted:4761-2024](https://ted.europa.eu/en/notice/-/detail/4761-2024)
- **Saw** 2022-10-20: Rheinland Klinikum Neuss GmbH, competition notice 422645-2021 names SAP IS-H (hospital module): "...ntierten Krankenhausinformationssystem (KIS) in Betrieb zu gehen. Da bisher Krankenhausinformationssysteme in den Standorten vorhanden sind (Medico/-SAP, iMed1/IS-H), ist...". Vendor end of support 2030-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/422645-2021)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2024-10-19.  
  **Happened** 2024-03-19, 516 days later: Rheinland Klinikum Neuss GmbH, Beschaffung Patientenportallösung. [ted:163220-2024](https://ted.europa.eu/en/notice/-/detail/163220-2024)
- **Saw** 2023-09-11: Consejería de Economía, Hacienda e Innovación de las Illes Balears, competition notice 545068-2023 names SAP ECC 6.0 / Business Suite 7: "...ivo del Sistema Económico-Financiero (SIGEF) del Govern de las Illes Balears, que incluye la migración de la infraestructura tecnológica de SIGEF de la versión SAP ERP 6....". Vendor end of support 2027-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/545068-2023)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2025-09-10.  
  **Happened** 2023-12-18, 98 days later: Consejería de Economía, Hacienda e Innovación de las Illes Balears, Servicio de soporte y mantenimiento de componentes y licencias relativo al programario de gestión económica, financiera y logística SAP BUSINESS SUITE para los años 2024 y 2025.. [ted:766554-2023](https://ted.europa.eu/en/notice/-/detail/766554-2023)
- **Saw** 2024-11-04: StEB Stadtentwässerungsbetriebe Köln, AöR, competition notice 666932-2024 names SAP ECC 6.0 / Business Suite 7: "...lisierte Ausbildung oder Zertifizierung im Bereich SAP Beratung, Prozessmanagement oder als Business Analyst • Zertifizierung zu mindestens einem der folgenden SAP ECC Mo...". Vendor end of support 2027-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/666932-2024)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2026-11-04.  
  **Happened** 2025-08-08, 277 days later: StEB Stadtentwässerungsbetriebe Köln, AöR, S/4HANA Transition - Implementierungspartner Teilprojekt HCM. [ted:521085-2025](https://ted.europa.eu/en/notice/-/detail/521085-2025)

Signals with no tender (false alarms): 2021-01-04 Szegedi Tudományegyetem; 2022-09-21 Service de l’informatique et des télécommunications (SITel); 2023-10-13 "Stiftung Kinder forschen".
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824861-2026](https://ted.europa.eu/en/notice/-/detail/824861-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
