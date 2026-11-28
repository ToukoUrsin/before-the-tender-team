# PARTIAL: Finland: Jane and Aatos Erkko Foundation grants to universities, then a building or design tender

**Idea.** When a private foundation gives a Finnish university a large grant, something gets built or renovated: the university tenders construction works or design services.
**Rule.** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) 30 to 540 days after the grant was announced.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Jane and Aatos Erkko Foundation: "Donations granted" lists 2023-2025 (jaes.fi) joined to the foundation's records on research.fi (decision date, grant number)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 0.87 to 1.52) over a baseline of 56%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.87 (95% interval 0.69 to 1.10) over a baseline of 74%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 132 in the file, 65 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 65%: 42 of 65 (95% interval 52% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 56% (organisation level; after the signal: 65%; n=65) |
| Baseline 2: matched organisations without the signal | 74% (55 control organisations) |
| Same organisations, same length of time just before the signal | 62% |
| Lift over random days | 1.15 (95% interval 0.87 to 1.52) |
| Lift over matched organisations | 0.87 (95% interval 0.69 to 1.10) |
| Lead time (signal to tender) | median 202.5 days; middle half 47.2 to 433.2; 100% at least 30 days ahead (n=42) |
| Real tenders in scope | 72; caught 46 (64%); missed 26 |
| Of those in Viran's dataset | 12 in scope, 10 caught |

## What to tune: smallest grant we act on (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1000000 | 25 | 52% (13) | 57% (41 of 72) | 0.93 |
| balanced | 500000 | 65 | 65% (42) | 64% (46 of 72) | 1.15 |
| wide | 100000 | 105 | 60% (63) | 68% (49 of 72) | 0.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 65 scoreable signals (need 30)
- PASS **hit rate**: 65%, 95% interval 52% to 75% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.87 to 1.52) over a baseline of 56%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.87 (95% interval 0.69 to 1.10) over a baseline of 74%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5 of 132 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 202.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-04: before 62% (28 of 45), after 70% (14 of 20)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 5. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-04: before 62% (28 of 45), after 70% (14 of 20). Holds.

## Organisations
- 17 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-06: Oulun yliopisto, Jane and Aatos Erkko Foundation grant (medicine): Understanding the structure and function of the peculiar actomyosin motor of the malaria parasite. 3 years. (JAES-A766/1). [source](https://jaes.fi/tiedotteet/vuoden-ensimmaiset-avustukset-myonnettiin-laaketieteisiin/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) 30 to 540 days after the grant was announced. Window closes 2024-09-27.  
  **Happened** 2024-05-23, 413 days later: Oulun yliopisto, AV-asennus-, suunnittelu- ja ohjelmointipalvelut. [ted:302830-2024](https://ted.europa.eu/en/notice/-/detail/302830-2024)
- **Saw** 2023-06-07: Itä-Suomen yliopisto, Jane and Aatos Erkko Foundation grant (technology): Climate and air quality impacts of boreal forest fires. 4 years. (JAES-A785/1). [source](https://jaes.fi/tiedotteet/tekniikan-avustusten-karkena-vaikutuksiltaan-merkittavat-riskipitoiset-hankkeet/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) 30 to 540 days after the grant was announced. Window closes 2024-11-28.  
  **Happened** 2024-11-11, 523 days later: Itä-Suomen yliopisto, Rakennustöiden suunnittelu- ja valvontapalvelut. [ted:686232-2024](https://ted.europa.eu/en/notice/-/detail/686232-2024)
- **Saw** 2024-04-05: Jyväskylän yliopisto, Jane and Aatos Erkko Foundation grant (medicine): Research consortium to develop safe, broadly acting antiviral drugs and vaccines. 4 years. (JAES-A818/3). [source](https://jaes.fi/tiedotteet/poikkeuksellinen-maara-avustuksia-laaketieteen-aloille/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) 30 to 540 days after the grant was announced. Window closes 2025-09-27.  
  **Happened** 2024-10-07, 185 days later: Jyväskylän yliopisto, Palomuuriratkaisu palveluineen. [ted:602586-2024](https://ted.europa.eu/en/notice/-/detail/602586-2024)
- **Saw** 2024-10-04: Helsingin yliopisto, Jane and Aatos Erkko Foundation grant (medicine): MANF and its small molecule mimetic compounds as therapeutic targets for type 2 diabetes. 3 years. (JAES-A858/1). [source](https://jaes.fi/tiedotteet/laaketieteen-avustuksissa-uusi-vuosiennatys-nuorille-tutkijalahjakkuuksille-viidennes-20-miljoonan-euron-kokonaissummasta/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) 30 to 540 days after the grant was announced. Window closes 2026-03-28.  
  **Happened** 2024-11-20, 47 days later: Helsingin yliopisto, Rakennusurakoiden puitejärjestely, projektinjohtourakka. [ted:706939-2024](https://ted.europa.eu/en/notice/-/detail/706939-2024)
- **Saw** 2024-10-04: Itä-Suomen yliopisto, Jane and Aatos Erkko Foundation grant (medicine): Creatine – A Gamechanger in the Brain and Heart Diseases if Delivered Properly. 4 years. (JAES-A853/1). [source](https://jaes.fi/tiedotteet/laaketieteen-avustuksissa-uusi-vuosiennatys-nuorille-tutkijalahjakkuuksille-viidennes-20-miljoonan-euron-kokonaissummasta/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) 30 to 540 days after the grant was announced. Window closes 2026-03-28.  
  **Happened** 2024-11-11, 38 days later: Itä-Suomen yliopisto, Rakennustöiden suunnittelu- ja valvontapalvelut. [ted:686232-2024](https://ted.europa.eu/en/notice/-/detail/686232-2024)

Signals with no tender (false alarms): 2023-12-19 Turun yliopisto (JAES-A801/1); 2023-12-19 Aalto-korkeakoulusäätiö sr (JAES-A806/1); 2024-10-04 Tampereen korkeakoulusäätiö sr (JAES-A859/1).
Tenders with no signal (misses): [ted:623647-2026](https://ted.europa.eu/en/notice/-/detail/623647-2026) 2026-09-10; [ted:360725-2026](https://ted.europa.eu/en/notice/-/detail/360725-2026) 2026-05-27; [ted:331896-2026](https://ted.europa.eu/en/notice/-/detail/331896-2026) 2026-05-15.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
