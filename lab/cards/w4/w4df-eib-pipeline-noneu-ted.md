# PARTIAL: EIB: pipeline entry outside the EU -> TED tender from the promoter that names the EIB

**Idea.** When the EIB lists a project outside the EU, the promoter must publish its international tenders in the EU Official Journal, and the notice names the EIB.
**Rule.** If the EIB releases a pipeline project outside the EU with a named public promoter, expect a tender notice on TED from that promoter that names the European Investment Bank within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EIB project pipeline (projects to be financed)

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (lift 0.99 (95% interval 0.52 to 1.90) over a baseline of 54%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 228 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 9 of 20 (95% interval 26% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 54% (65 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 0.99 (95% interval 0.52 to 1.90) |
| Lead time (signal to tender) | median 199.0 days; middle half 142.0 to 346.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 103; caught 44 (43%); missed 59 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 31 | 29% (9) | 25% (26 of 103) | 0.73 |
| balanced | 730 | 20 | 45% (9) | 43% (44 of 103) | n/a |
| wide | 1095 | 9 | 89% (8) | 67% (69 of 103) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 26% to 66% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: lift 0.99 (95% interval 0.52 to 1.90) over a baseline of 54%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 199.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-18: before 50% (5 of 10), after 40% (4 of 10)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-18: before 50% (5 of 10), after 40% (4 of 10). Holds.

## Organisations
- 194 organisations in the signals, 36 found as buyers in the corpus (12 exact name, 15 by name inside name, 9 by key words, 0 by national id); 158 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-16: ZELJEZNICKA INFRASTRUKTURA CRNE GORE AD, MONTENEGRO RAILWAYS REHABILITATION: The project concerns the railway reconstruction along the Vrbnica - Podgorica - Bar railway line forming a part of the Orient/East Mediterranean TEN-T Core Network corridor, indicative extension to the Western Balkans. (EIB-20200001). [source](https://www.eib.org/en/projects/pipelines/all/20200001)  
  **Predicted** If the EIB releases a pipeline project outside the EU with a named public promoter, expect a tender notice on TED from that promoter that names the European Investment Bank within 730 days. Window closes 2025-01-15.  
  **Happened** 2024-02-23, 403 days later: Željeznička Infrastruktura Crne Gore AD - Podgorica (ŽICG), [TED notice that names the European Investment Bank] Implementation Support Services for Reconstruction of the section Bar-Golubovci on Rail Route 4 in Montenegro. [eibted:113748-2024](https://ted.europa.eu/en/notice/-/detail/113748-2024)
- **Saw** 2023-04-13: PUBLIC ENTERPRISE FOR RAILWAY INFRASTRUCTURE RAILWAYS OF REPUBLIC OF NORTH MACEDONIA - SKOPJE, CORRIDOR VIII RAIL - EASTERN SECTION MK: The project concerns the construction of the Eastern Section (Phase III) of Corridor VIII railway, linking the city of Kriva Palanka to the Bulgarian border. (EIB-20230032). [source](https://www.eib.org/en/projects/pipelines/all/20230032)  
  **Predicted** If the EIB releases a pipeline project outside the EU with a named public promoter, expect a tender notice on TED from that promoter that names the European Investment Bank within 730 days. Window closes 2025-04-12.  
  **Happened** 2023-05-05, 22 days later: Public Enterprise for Railway Infrastructure Railways of Republic of North Macedonia – Skopje (ZRSMI), [TED notice that names the European Investment Bank] Project Implementation Support and Safeguard Services, for the major project “Construction of new railway section from Kriva Palanka to the border with Republic of Bulgaria”. [eibted:269090-2023](https://ted.europa.eu/en/notice/-/detail/269090-2023)
- **Saw** 2024-05-31: SOCIETE DES EAUX DE GUINEE SOCIETE PUBLIQUE, AEP GRAND CONAKRY - GUINEA - PHASE 1: Le projet concerne la première tranche d'investissement du Schéma Directeur d'alimentation en eau potable du Grand Conakry visant à renforcer la capacité de production à 220.000 m3/j ainsi que les infrastructures pour distribuer l'eau sur Conakry. (EIB-20210432). [source](https://www.eib.org/en/projects/pipelines/all/20210432)  
  **Predicted** If the EIB releases a pipeline project outside the EU with a named public promoter, expect a tender notice on TED from that promoter that names the European Investment Bank within 730 days. Window closes 2026-05-31.  
  **Happened** 2025-05-12, 346 days later: Société des Eaux de Guinée (SEG-SA), [TED notice that names the European Investment Bank] Assistance à la Maîtrise d'Ouvrage (AMO) du Projet Eau et Assainissement de Guinée (PEAG). [eibted:299874-2025](https://ted.europa.eu/en/notice/-/detail/299874-2025)
- **Saw** 2024-06-03: WATER AUTHORITY, WADI ZARQA WASTEWATER TREATMENT PLANT (WWTP): The project will finance the construction of a new wastewater treatment plant along Wadi Zarqa, downstream of the existing As Samra wastewater treatment plant. The new plant, with a capacity of 150,000 cubic metres per day, will treat the increased loads (EIB-20220441). [source](https://www.eib.org/en/projects/pipelines/all/20220441)  
  **Predicted** If the EIB releases a pipeline project outside the EU with a named public promoter, expect a tender notice on TED from that promoter that names the European Investment Bank within 730 days. Window closes 2026-06-03.  
  **Happened** 2024-12-19, 199 days later: Ministry of Water and Irrigation (MWI) / Water Authority of Jordan (WAJ), [TED notice that names the European Investment Bank] Construction of Water Networks in South Shouneh. [eibted:782019-2024](https://ted.europa.eu/en/notice/-/detail/782019-2024)
- **Saw** 2024-07-30: AQABA WATER COMPANY, JORDAN WATER SECURITY AND CLIMATE ADAPTATION: The current Results-Based Loan (RBL) will finance small scale investments aiming to reduce Non-Revenue Water (NRW), increase water supply and improve sanitation services throughout Jordan.  (EIB-20230145). [source](https://www.eib.org/en/projects/pipelines/all/20230145)  
  **Predicted** If the EIB releases a pipeline project outside the EU with a named public promoter, expect a tender notice on TED from that promoter that names the European Investment Bank within 730 days. Window closes 2026-07-30.  
  **Happened** 2024-12-19, 142 days later: Ministry of Water and Irrigation (MWI) / Water Authority of Jordan (WAJ), [TED notice that names the European Investment Bank] Construction of Water Networks in South Shouneh. [eibted:782019-2024](https://ted.europa.eu/en/notice/-/detail/782019-2024)

Signals with no tender (false alarms): 2023-09-14 STATE AGENCY FOR RESTORATION AND DEVELOPMENT OF INFRASTRUCTURE OF UKRA (EIB-20230351); 2023-02-16 MINISTRY OF HEALTH - REPUBLIC OF MALDIVES (EIB-20210721); 2024-03-18 MAHARASHTRA METRO RAIL CORPORATION LTD (EIB-20220640).
Tenders with no signal (misses): [eibted:825748-2026](https://ted.europa.eu/en/notice/-/detail/825748-2026) 2026-11-27; [eibted:679338-2026](https://ted.europa.eu/en/notice/-/detail/679338-2026) 2026-10-02; [eibted:678721-2026](https://ted.europa.eu/en/notice/-/detail/678721-2026) 2026-10-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4df-eib-ted-noneu.jsonl (1218 tenders). Thresholds: lab/bench.py, top of file.
