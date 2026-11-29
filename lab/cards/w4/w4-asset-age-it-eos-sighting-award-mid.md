# PARTIAL: IT end of support: product version seen in a buyer's TED notice while its end date is already published (clock from the sighting, sighting-award-mid)

**Idea.** A buyer's notice shows it runs a product whose end-of-support day the vendor has already published. Expect an IT tender from that buyer that names the old product or its successor within two years of the sighting.
**Rule.** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices naming a product version + vendor lifecycle pages

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.31 (95% interval 0.79 to 2.18) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-05-22: before 17% (34 of 205), after 6.8% (6 of 88))

| | |
|---|---|
| Signals | 349 in the file, 293 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 40 of 293 (95% interval 10% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 13%; n=224) |
| Baseline 2: matched organisations without the signal | 4.2% (1032 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 1.31 (95% interval 0.79 to 2.18) |
| Lift over matched organisations | 3.19 (95% interval 1.73 to 5.86) |
| Lead time (signal to tender) | median 351.5 days; middle half 128.2 to 560.0; 95% at least 30 days ahead (n=40) |
| Real tenders in scope | 12810; caught 62 (0.5%); missed 12748 |
| Of those in Viran's dataset | 130 in scope, 0 caught |

## What to tune: how long we wait after the sighting
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 328 | 7.0% (23) | 0.3% (36 of 12810) | 1.16 |
| balanced | 730 | 293 | 14% (40) | 0.5% (62 of 12810) | 1.31 |
| wide | 1095 | 245 | 21% (51) | 0.6% (82 of 12810) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 293 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 10% to 18% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.31 (95% interval 0.79 to 2.18) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.19 (95% interval 1.73 to 5.86) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 351.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-22: before 17% (34 of 205), after 6.8% (6 of 88)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 349.

## Out of time
- cut 2023-05-22: before 17% (34 of 205), after 6.8% (6 of 88). Does not hold.

## Organisations
- 302 organisations in the signals, 302 found as buyers in the corpus (151 exact name, 0 by name inside name, 0 by key words, 151 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-29: Ministerul Agriculturii și Dezvoltării Rurale, result notice 154207-2021 names Office 2019: "...Lot 1: „Furnizare calculatoare, laptopuri și licențe Office Standard 2019 OLP NL Gov”, lot 2: „Furnizare router, switch-uri și HDD extern” și lot 3: „Furnizare multifuncț...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/154207-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2023-03-29.  
  **Happened** 2022-02-11, 319 days later: Ministerul Agriculturii si Dezvoltarii Rurale, Acord-cadru furnizare laptopuri, calculatoare tip desktop, licențe Office Standard 2019 OLP NL Gov si  multifuncționale A3 și A4”. [ted:73977-2022](https://ted.europa.eu/en/notice/-/detail/73977-2022)
- **Saw** 2021-06-04: Office fédéral des constructions et de la logistique OFCL, result notice 283507-2021 names SAP ECC 6.0 / Business Suite 7: "...(20296) 609 Migration SAP opérationnelle ERP Suite ECC6 – S/4 HANA (20296) 609 Migration SAP opérationnelle ERP Suite ECC6 – S/4 HANA. ...". Vendor end of support 2027-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/283507-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2023-06-04.  
  **Happened** 2021-10-08, 126 days later: Office fédéral des constructions et de la logistique OFCL, (21171) 620 Application spécialisée pour la planification de l'entretien et des investissements immobiliers. [ted:512437-2021](https://ted.europa.eu/en/notice/-/detail/512437-2021)
- **Saw** 2021-06-28: Inspectoratul de Stat în Construcții – ISC, result notice 323295-2021 names SAP ECC 6.0 / Business Suite 7: "...urnizare licențe și mentenanță anuală licențe pentru sistemul de raportare și înregistrare tranzacțională ERP/SAP Achiziționarea de licențe noi, la versiunea ECC 6.0 (sau...". Vendor end of support 2027-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/323295-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2023-06-28.  
  **Happened** 2021-08-05, 38 days later: INSPECTORATUL DE STAT IN CONSTRUCTII-I.S.C, Acord cadru 12 luni - Licențe pentru sistemul de raportare și înregistrare tranzacțională SAP S/4HANA și mentenanță anuală pentru licențele sistemului de raportare și înregistrare tranzacțională SAP S/4HANA. [ted:398502-2021](https://ted.europa.eu/en/notice/-/detail/398502-2021)
- **Saw** 2021-10-12: UM 02499 BUCURESTI, result notice 516065-2021 names Windows 10: "...Licență Windows 10 Professional Upgrade Încheierea unui acord-cadru de furnizare, cu un singur operator economic, în vederea achiziţionării ,,Licență Windows 10 Professio...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/516065-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2023-10-12.  
  **Happened** 2023-07-31, 657 days later: UM 02499 BUCURESTI, Acord-cadru de furnizare Diverse sisteme de operare - 3 loturi. [ted:464829-2023](https://ted.europa.eu/en/notice/-/detail/464829-2023)
- **Saw** 2022-10-20: Sana Kliniken Duisburg GmbH, direct_award_prenotice notice 75523-2022 names SAP IS-H (hospital module): "... Fallakte (EPA oder EPR) sowie eines Medikationsmanagementsystems in das in den Sana Kliniken Duisburg GmbH implementierte Krankenhausinformationssystem (KIS), I.S.H.MED ...". Vendor end of support 2030-12-31.. [source](https://ted.europa.eu/en/notice/-/detail/75523-2022)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product or its successor within 730 days of that notice. Window closes 2024-10-19.  
  **Happened** 2024-05-02, 560 days later: Klinikum Dahme-Spreewald GmbH, Spracherkennung. [ted:261173-2024](https://ted.europa.eu/en/notice/-/detail/261173-2024)

Signals with no tender (false alarms): 2021-01-04 Szegedi Tudományegyetem; 2022-03-22 Göteborgs Spårvägar AB; 2023-05-15 Landeshauptstadt Dresden, GB Wirtschaft, Digitales, Personal und Sicherheit, Eigenbetrieb IT-Dienstleistungen.
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:825033-2026](https://ted.europa.eu/en/notice/-/detail/825033-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
