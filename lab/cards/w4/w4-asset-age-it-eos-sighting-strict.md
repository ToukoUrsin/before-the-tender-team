# PARTIAL: IT end of support: product version seen in a buyer's TED notice while its end date is already published (clock from the sighting, sighting-strict)

**Idea.** A buyer's notice shows it runs a product whose end-of-support day the vendor has already published. Expect an IT tender from that buyer that names the old product within two years of the sighting.
**Rule.** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices naming a product version + vendor lifecycle pages

**Verdict: PARTIAL.** fails: hit rate (9.7%, 95% interval 8.0% to 12% (lower end must reach 10%)); fails: signal really ahead of the tender (20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-10-25: before 12% (80 of 693), after 5.4% (16 of 296))

| | |
|---|---|
| Signals | 1281 in the file, 989 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.7%: 96 of 989 (95% interval 8.0% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.0% (organisation level; after the signal: 9.1%; n=814) |
| Baseline 2: matched organisations without the signal | 0.1% (2279 control organisations) |
| Same organisations, same length of time just before the signal | 1.2% |
| Lift over random days | 2.26 (95% interval 1.52 to 3.36) |
| Lift over matched organisations | 87.73 (95% interval 13.42 to 573.39) |
| Lead time (signal to tender) | median 181.0 days; middle half 81.8 to 441.0; 93% at least 30 days ahead (n=96) |
| Real tenders in scope | 41843; caught 163 (0.4%); missed 41680 |
| Of those in Viran's dataset | 364 in scope, 2 caught |

## What to tune: how long we wait after the sighting
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1183 | 6.3% (74) | 0.3% (113 of 41843) | 3.05 |
| balanced | 730 | 989 | 9.7% (96) | 0.4% (163 of 41843) | 2.26 |
| wide | 1095 | 755 | 14% (104) | 0.5% (203 of 41843) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 989 scoreable signals (need 30)
- FAIL **hit rate**: 9.7%, 95% interval 8.0% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.26 (95% interval 1.52 to 3.36) over a baseline of 4.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 87.73 (95% interval 13.42 to 573.39) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 181.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-25: before 12% (80 of 693), after 5.4% (16 of 296)

## Leakage
- Signals with any linked tender: 190. Tender on or before the signal (and none after): 0. Same procedure as the signal: 43. Share not ahead: 20%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1281.

## Out of time
- cut 2023-10-25: before 12% (80 of 693), after 5.4% (16 of 296). Does not hold.

## Organisations
- 1089 organisations in the signals, 1089 found as buyers in the corpus (515 exact name, 0 by name inside name, 0 by key words, 574 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-30: Ministerul Fondurilor Europene, result notice 214775-2021 names Office 2019: "...i noi cerințe ale utilizatorilor, precum şi pentru a asigura securitatea sistemu Lot 1 – Sisteme Pc all-in-one (+ licente windows 10 pro 64 bits și microsoft office 2019 ...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/214775-2021)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2023-04-30.  
  **Happened** 2022-07-15, 441 days later: Ministerul Investitiilor si Proiectelor Europene, Echipamente IT si software licentiat pentru desfasurarea activitatii in cadrul MIPE 2022. [ted:383117-2022](https://ted.europa.eu/en/notice/-/detail/383117-2022)
- **Saw** 2021-08-19: AGENTIA NATIONALA DE IMBUNATATIRI FUNCIARE, competition notice 421483-2021 names Office 2019: "..." Achiziție produse – 200 bucăți sisteme informatice PC ” - PC sisteme informatice - 200 buc. - licențe Microsoft Windows – 200 buc - licențe Office Standard 2019 – 200 b...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/421483-2021)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2023-08-19.  
  **Happened** 2021-11-08, 81 days later: AGENTIA NATIONALA DE IMBUNATATIRI FUNCIARE, " Achiziție produse – 200 bucăți sisteme informatice PC ”. [ted:567826-2021](https://ted.europa.eu/en/notice/-/detail/567826-2021)
- **Saw** 2023-02-10: Správa železnic, státní organizace, competition notice 87595-2023 names SAP ECC 6.0 / Business Suite 7: "...Přechod ze systému SAP ECC 6.0 na SAP S/4 HANA (A) zajištění reimplementace stávajícího informačního systému SŽ SAP na podporovanou verzi S/4 HANA. (B) zajištění servisní...". Vendor end of support 2027-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/87595-2023)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2025-02-09.  
  **Happened** 2024-11-04, 633 days later: Správa železnic, státní organizace, Re-implementace systému SAP ECC 6.0 na SAP S/4HANA. [ted:666371-2024](https://ted.europa.eu/en/notice/-/detail/666371-2024)
- **Saw** 2024-01-23: Universitätsklinikum Heidelberg (UKHD), direct_award_prenotice notice 43770-2024 names SAP IS-H (hospital module): "...herigen Prozesse bei der ambulanten Rezeptabrechnung signifikant verbessern würde. Eine SAP-basierte Lösung bietet, im Gegensatz zur ataxx-Lösung, eine direkte IS-H Schni...". Vendor end of support 2030-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/43770-2024)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2026-01-22.  
  **Happened** 2024-07-17, 176 days later: Universitätsklinikum Heidelberg, i.s.h.med Entwicklungsunterstützung. [ted:429464-2024](https://ted.europa.eu/en/notice/-/detail/429464-2024)
- **Saw** 2024-11-04: Oblastní nemocnice Kolín, a.s., nemocnice Středočeského kraje, competition notice 667765-2024 names Windows 10: "...tivirový systém s funkcí EDR Předmětem veřejné zakázky je dodávka pokročilé antivirové ochrany s funkci EDR pro 1200 ks koncových stanic s operačními systémy Windows 10 P...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/667765-2024)  
  **Predicted** If a buyer's TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2026-11-04.  
  **Happened** 2024-12-10, 36 days later: Oblastní nemocnice Kolín, a.s., nemocnice Středočeského kraje, Antivirový systém s funkcí EDR. [ted:752420-2024](https://ted.europa.eu/en/notice/-/detail/752420-2024)

Signals with no tender (false alarms): 2021-01-04 Szegedi Tudományegyetem; 2022-09-21 Service de l’informatique et des télécommunications (SITel); 2023-10-06 EDF SA Direction des achats Groupe – DOA TP IT.
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824861-2026](https://ted.europa.eu/en/notice/-/detail/824861-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
