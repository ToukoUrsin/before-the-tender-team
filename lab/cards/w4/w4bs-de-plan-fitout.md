# PARTIAL: Germany: planning-service call for a named building -> fit-out supply calls (furniture, kitchen, AV, lab, medical)

**Idea.** When a German public buyer tenders the planning of a named building, the supply calls for what goes inside follow about two to three years later.
**Rule.** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices and oeffentlichevergabe.de (German federal notice service), planning services CPV 710/712/713/714/715 and design contests

**Verdict: PARTIAL.** fails: hit rate (5.8%, 95% interval 4.7% to 7.2% (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 3225 in the file, 1293 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.8%: 75 of 1293 (95% interval 4.7% to 7.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0.1% (624 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 68.64 (95% interval 10.47 to 450.16) |
| Lead time (signal to tender) | median 575.0 days; middle half 239.5 to 834.5; 97% at least 30 days ahead (n=75) |
| Real tenders in scope | 29620; caught 367 (1.2%); missed 29253 |
| Of those in Viran's dataset | 108 in scope, 3 caught |

## What to tune: how long we wait for the fit-out call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 2210 | 3.2% (71) | 0.8% (244 of 29620) | 0.94 |
| balanced | 1095 | 1293 | 5.8% (75) | 1.2% (367 of 29620) | n/a |
| wide | 1460 | 471 | 9.6% (45) | 1.8% (521 of 29620) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1293 scoreable signals (need 30)
- FAIL **hit rate**: 5.8%, 95% interval 4.7% to 7.2% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 68.64 (95% interval 10.47 to 450.16) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 575.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-12: before 6.5% (59 of 908), after 4.2% (16 of 385)

## Leakage
- Signals with any linked tender: 275. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2823.

## Out of time
- cut 2023-06-12: before 6.5% (59 of 908), after 4.2% (16 of 385). Holds.

## Organisations
- 2119 organisations in the signals, 2116 found as buyers in the corpus (2102 exact name, 13 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-25: Stadt Solingen, Brandschutz - und Innensanierung der Bestandsgebäude des Mildred-Scheel-Berufskolleg in Solingen - Generalplaner. [source](https://ted.europa.eu/en/notice/-/detail/280030-2022)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 36 months. Window closes 2025-05-24.  
  **Happened** 2023-01-19, 239 days later: Stadt Solingen, Einrichtung einer Schulküche für das Mildred-Scheel-Berufskolleg - Teilbeschaffung Küchenausstattung. [bkms:19341296](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19341296)
- **Saw** 2022-09-02: Stadt Nauen, Generalplanungsleistungen am Bauvorhaben: Neubau einer Sportwettkampfanlage Typ C auf dem Gelände des Dr. Georg Graf von Arco Schulzentrums in Nauen (GAO-SP-22-01). [source](https://ted.europa.eu/en/notice/-/detail/478325-2022)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 36 months. Window closes 2025-09-01.  
  **Happened** 2022-11-22, 81 days later: Stadt Nauen, WLAN-Ausleuchtung Goethe-Gymnasium Nauen und Dr. Georg Graf von Arco Schulzentrum. [bkms:18987028](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18987028)
- **Saw** 2022-11-09: Stadt Herdecke, Erweiterungsanbau Grundschule Hugo-Knauer: Planungsleistungen Hochbau. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18917788)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 36 months. Window closes 2025-11-08.  
  **Happened** 2025-07-10, 974 days later: Stadt Herdecke, Glasfaser-Internetanbindung Grundschulen Hugo Knauer und Schraberg. [bkms:24112396](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=24112396)
- **Saw** 2023-04-07: Stadt Bielefeld - Amt für Organisation, IT und Zentrale Leistungen, Schulcampus Gellershagen in Bielefeld - Projektsteuerungsleistungen. [source](https://ted.europa.eu/en/notice/-/detail/209004-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 36 months. Window closes 2026-04-06.  
  **Happened** 2025-07-17, 832 days later: Stadt Bielefeld - Amt für Zentrale Leistungen, Neuausstattung des Fachbereichs Chemie der Sekundarschule Gellershagen. [bkms:24148998](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=24148998)
- **Saw** 2023-09-12: Universitätsstadt Siegen, Energetische Sanierung Hallenbad Siegen- Eiserfeld. [source](https://ted.europa.eu/en/notice/-/detail/548107-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 36 months. Window closes 2026-09-11.  
  **Happened** 2025-04-09, 575 days later: Universitätsstadt Siegen, Hallenbad Eiserfeld, Errichtung eines Kassensystems. [ted:228174-2025](https://ted.europa.eu/en/notice/-/detail/228174-2025)

Signals with no tender (false alarms): 2022-04-11 Landkreis Oberhavel; 2022-11-14 Bau- und Liegenschaftsbetrieb NRW Bielefeld; 2023-05-26 Staatliches Bau- und Liegenschaftsamt Rostock.
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824593-2026](https://ted.europa.eu/en/notice/-/detail/824593-2026) 2026-11-27; [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4bs-de-national-works-supply.jsonl (322916 tenders). Thresholds: lab/bench.py, top of file.
