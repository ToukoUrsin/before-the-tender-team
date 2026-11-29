# PARTIAL: Germany: building-systems (TGA) planning call for a named building -> building-systems works calls

**Idea.** When the planning of heating, ventilation, sanitary and electrical systems of a named building is tendered, the installation works for those systems follow.
**Rule.** If a German public buyer publishes a planning-service call for technical building systems (TGA: HLS, ELT) naming a building, expect a works call (CPV 45) for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 24 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices and oeffentlichevergabe.de (German federal notice service), planning services CPV 710/712/713/714/715 and design contests

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 9.2% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.10 (95% interval 0.74 to 1.64) over a baseline of 12%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1230 in the file, 896 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 99 of 896 (95% interval 9.2% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 14%; n=316) |
| Baseline 2: matched organisations without the signal | 0.0% (715 control organisations) |
| Same organisations, same length of time just before the signal | 4.5% |
| Lift over random days | 1.10 (95% interval 0.74 to 1.64) |
| Lift over matched organisations | 142.14 (95% interval 13.57 to 1489.04) |
| Lead time (signal to tender) | median 461.0 days; middle half 173.5 to 577.0; 96% at least 30 days ahead (n=99) |
| Real tenders in scope | 41102; caught 676 (1.6%); missed 40426 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the building-systems works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 931 | 4.6% (43) | 0.5% (201 of 41102) | 0.51 |
| balanced | 730 | 896 | 11% (99) | 1.6% (676 of 41102) | 1.10 |
| wide | 1095 | 451 | 22% (99) | 2.9% (1188 of 41102) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 896 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.2% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 0.74 to 1.64) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 142.14 (95% interval 13.57 to 1489.04) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 461.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-22: before 11% (69 of 628), after 11% (30 of 268)

## Leakage
- Signals with any linked tender: 331. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1140.

## Out of time
- cut 2024-04-22: before 11% (69 of 628), after 11% (30 of 268). Holds.

## Organisations
- 940 organisations in the signals, 940 found as buyers in the corpus (938 exact name, 2 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-13: SBH | Schulbau Hamburg, Umbau der Berufsschule für Installationstechnik zum Gymnasium Rotherbaum am Standort Bundesstraße 58, 20146 Hamburg – Technische Ausrüstung gem. §§ 53 HOAI ALG 1-3 (HLS) und ALG 4, 5,6+8 (ELT). [source](https://ted.europa.eu/en/notice/-/detail/315902-2022)  
  **Predicted** If a German public buyer publishes a planning-service call for technical building systems (TGA: HLS, ELT) naming a building, expect a works call (CPV 45) for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 24 months. Window closes 2024-06-12.  
  **Happened** 2023-09-17, 461 days later: SBH | Schulbau Hamburg, Lüftung, Bundesstraße 58. [bkms:20882152](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20882152)
- **Saw** 2022-09-26: Stadt Flensburg, Kommunale Immobilien, 650 Baumanagement, Schule Adelby, Ersatzneubau Klassentrakt sowie Neubau Mensa und Werkraum, Planungsleistung TGA. [source](https://ted.europa.eu/en/notice/-/detail/524365-2022)  
  **Predicted** If a German public buyer publishes a planning-service call for technical building systems (TGA: HLS, ELT) naming a building, expect a works call (CPV 45) for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 24 months. Window closes 2024-09-25.  
  **Happened** 2024-04-23, 575 days later: Stadt Flensburg - Zentrale Vergabestelle, Schule Adelby, Flensburg, Erneuerung Stromversorgung, Mittelspannungsstation. [ted:240936-2024](https://ted.europa.eu/en/notice/-/detail/240936-2024)
- **Saw** 2023-04-28: Landeshauptstadt München vertreten durch MRG Münchner Raumentwicklungsgesellschaft mbH, Neubau dreizügige Grundschule mit 2-fach-Sporthalle und TG am Klinikstandort Harlaching, Planungsgewerk technische Gebäudeausrüstung - Elektrotechnik. [source](https://ted.europa.eu/en/notice/-/detail/256893-2023)  
  **Predicted** If a German public buyer publishes a planning-service call for technical building systems (TGA: HLS, ELT) naming a building, expect a works call (CPV 45) for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 24 months. Window closes 2025-04-27.  
  **Happened** 2023-06-27, 60 days later: Landeshauptstadt München, Baureferat, Gebäudeautomation, Mess-, Steuer- und Regeltechnik. [ted:383767-2023](https://ted.europa.eu/en/notice/-/detail/383767-2023)
- **Saw** 2023-08-25: Der Kreisausschuss des Hochtaunuskreises, 058/2023 Gesamtschule am Gluckenstein (GAG), Planungsleistungen für Heizung-Lüftung-Sanitär. [source](https://ted.europa.eu/en/notice/-/detail/513024-2023)  
  **Predicted** If a German public buyer publishes a planning-service call for technical building systems (TGA: HLS, ELT) naming a building, expect a works call (CPV 45) for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 24 months. Window closes 2025-08-24.  
  **Happened** 2024-02-14, 173 days later: Der Kreisausschuss des Hochtaunuskreises, 019/2024 HTK, 3 Schulen (EKS, GAG, IGS), Sporthallen, Sanitär- und Heizungsarbeiten 
Vergabeunterlagen stehen kostenlos zur Ansicht und zum Download bereit unter: Online-Plattform Subreport: http://www.subreport.de/E25486367. [ted:94531-2024](https://ted.europa.eu/en/notice/-/detail/94531-2024)
- **Saw** 2024-02-12: Stadt Wittmund, Planungsleistung Feuerwehrhaus Ardorf - HLS-Planung. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=21579402)  
  **Predicted** If a German public buyer publishes a planning-service call for technical building systems (TGA: HLS, ELT) naming a building, expect a works call (CPV 45) for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 24 months. Window closes 2026-02-11.  
  **Happened** 2025-12-03, 660 days later: Stadt Wittmund, Neubau Feuerwehrhaus Ardorf - Heizungsanlagen. [bkms:24736206](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=24736206)

Signals with no tender (false alarms): 2022-06-29 Bundesrepublik Deutschland vertreten durch Gebäudemanagement Schleswig-Holstein AöR; 2023-04-07 Stadt Helmbrechts; 2024-05-16 Gemeinde Hohentengen.
Tenders with no signal (misses): [ted:824886-2026](https://ted.europa.eu/en/notice/-/detail/824886-2026) 2026-11-27; [ted:825398-2026](https://ted.europa.eu/en/notice/-/detail/825398-2026) 2026-11-27; [ted:825431-2026](https://ted.europa.eu/en/notice/-/detail/825431-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4bs-de-national-works-supply.jsonl (322916 tenders). Thresholds: lab/bench.py, top of file.
