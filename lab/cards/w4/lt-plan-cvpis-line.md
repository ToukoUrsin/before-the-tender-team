# PROVEN: Lithuania: every 2023 and 2024 plan line (international and simplified purchases)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 44236 in the file, 40698 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 7454 of 40698 (95% interval 18% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 18%; n=36030) |
| Baseline 2: matched organisations without the signal | 0.4% (59 control organisations) |
| Same organisations, same length of time just before the signal | 8.2% |
| Lift over random days | 2.60 (95% interval 2.49 to 2.71) |
| Lift over matched organisations | 40.45 (95% interval 34.97 to 46.78) |
| Lead time (signal to tender) | median 50.0 days; middle half 13.0 to 135.0; 62% at least 30 days ahead (n=7454) |
| Real tenders in scope | 25905; caught 8634 (33%); missed 17271 |
| Of those in Viran's dataset | 433 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 40698 | 15% (6155) | 26% (6752 of 25905) | 3.28 |
| balanced | 365 | 40698 | 18% (7454) | 33% (8634 of 25905) | 2.60 |
| wide | 540 | 40698 | 20% (8096) | 38% (9835 of 25905) | 2.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40698 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 18% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.60 (95% interval 2.49 to 2.71) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 40.45 (95% interval 34.97 to 46.78) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-07: before 18% (5102 of 28578), after 19% (2352 of 12120)

## Leakage
- Signals with any linked tender: 8763. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1240 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-07: before 18% (5102 of 28578), after 19% (2352 of 12120). Holds.

## Organisations
- 1170 organisations in the signals, 652 found as buyers in the corpus (98 exact name, 7 by name inside name, 80 by key words, 467 by national id); 518 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-16: AB Vidaus vandens kelių direkcija, Laivas | CPV 34510000 | planned start: 2024-I ketv. - 2024-IV ketv. | Atviras konkursas | value  (295413). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/295413?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-15.  
  **Happened** 2024-09-19, 247 days later: AB Vidaus vandens kelių direkcija, Elektrinis stūmikas. [ted:564096-2024](https://ted.europa.eu/en/notice/-/detail/564096-2024)
- **Saw** 2024-03-12: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Reagentai ir pagalbinės priemonės Mikrobiologijos laboratorijai (8725) | CPV 33192500 33696500 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas (supaprastintas) | value 76800,00 (320583). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/320583?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-12.  
  **Happened** 2024-07-25, 135 days later: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Reagentai ir pagalbinės priemonės Mikrobiologijos laboratorijai (8043). [ted:446441-2024](https://ted.europa.eu/en/notice/-/detail/446441-2024)
- **Saw** 2024-06-18: Valstybės įmonė Ignalinos atominė elektrinė, Skystų radioaktyviųjų atliekų cementavimo įrangos atsarginės dalys (Rotoriai, statoriai) | CPV 43413000 | planned start: 2024-III ketv. - 2024-III ketv. | Atviras konkursas (supaprastintas) | value  (338255). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/338255?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-06-18.  
  **Happened** 2024-08-07, 50 days later: Valstybės įmonė Ignalinos atominė elektrinė, Skystų radioaktyviųjų atliekų cementavimo įrangos atsarginių dalių (Rotoriai, statoriai) pirkimas. [ted:474348-2024](https://ted.europa.eu/en/notice/-/detail/474348-2024)
- **Saw** 2024-09-10: Vilniaus dailės akademija, 3D lazerinis skeneris su duomenų apdorojimo programine įranga | CPV 30232100 | planned start: 2024-III ketv. - 2024-IV ketv. | Atviras konkursas | value 82145 (341667). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/341667?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-09-10.  
  **Happened** 2024-09-23, 13 days later: Vilniaus dailės akademija, 3D lazerinio skenerio su duomenų apdorojimo programine įranga pirkimas. [ted:569839-2024](https://ted.europa.eu/en/notice/-/detail/569839-2024)
- **Saw** 2024-11-25: Jonavos rajono savivaldybės administracija, Žemės sklypų kadastriniai matavimai | CPV 71354300 | planned start: 2024-IV ketv. - 2024-IV ketv. | Atviras konkursas | value 10000 (343689). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/343689?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-11-25.  
  **Happened** 2024-11-29, 4 days later: Jonavos rajono savivaldybės administracija, Žemės sklypų kadastriniai matavimai. [ted:729396-2024](https://ted.europa.eu/en/notice/-/detail/729396-2024)

Signals with no tender (false alarms): 2022-12-20 AB Lietuvos paštas (224559); 2023-06-05 Infrastruktūros valdymo agentūra (280368); 2024-02-27 Varėnos rajono savivaldybės administracija (316526).
Tenders with no signal (misses): [ted:824564-2026](https://ted.europa.eu/en/notice/-/detail/824564-2026) 2026-11-27; [ted:824749-2026](https://ted.europa.eu/en/notice/-/detail/824749-2026) 2026-11-27; [ted:824789-2026](https://ted.europa.eu/en/notice/-/detail/824789-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
