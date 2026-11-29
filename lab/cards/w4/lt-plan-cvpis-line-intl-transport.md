# PROVEN: Lithuania: 2023-2024 plan lines marked as international procedure, transport (CPV 34, 60)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line marked as an international procedure for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1245 in the file, 1168 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 425 of 1168 (95% interval 34% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 36%; n=1168) |
| Baseline 2: matched organisations without the signal | 1.2% (37 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 3.36 (95% interval 2.80 to 4.03) |
| Lift over matched organisations | 28.18 (95% interval 16.98 to 46.78) |
| Lead time (signal to tender) | median 48.0 days; middle half 8.0 to 125.0; 59% at least 30 days ahead (n=425) |
| Real tenders in scope | 1902; caught 622 (33%); missed 1280 |
| Of those in Viran's dataset | 11 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1168 | 30% (354) | 25% (484 of 1902) | 4.34 |
| balanced | 365 | 1168 | 36% (425) | 33% (622 of 1902) | 3.36 |
| wide | 540 | 1168 | 38% (447) | 37% (706 of 1902) | 2.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1168 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 39% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.36 (95% interval 2.80 to 4.03) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 28.18 (95% interval 16.98 to 46.78) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-14: before 37% (306 of 825), after 35% (119 of 343)

## Leakage
- Signals with any linked tender: 479. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 86 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-14: before 37% (306 of 825), after 35% (119 of 343). Holds.

## Organisations
- 273 organisations in the signals, 240 found as buyers in the corpus (31 exact name, 0 by name inside name, 9 by key words, 200 by national id); 33 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-16: Lietuvos Respublikos vadovybės apsaugos tarnyba, Automobilio nuoma | CPV 34110000 | planned start: 2023-I ketv. - 2023-II ketv. | Atviras konkursas | value  (271309). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/271309?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-15.  
  **Happened** 2023-03-24, 8 days later: Lietuvos Respublikos vadovybės apsaugos tarnyba, Ilgalaikė automobilio nuoma. [ted:177703-2023](https://ted.europa.eu/en/notice/-/detail/177703-2023)
- **Saw** 2023-03-27: Klaipėdos rajono savivaldybės administracija, Automobilių pirkimas seniūnijoms | CPV 34110000 | planned start: 2023-I ketv. - 2023-I ketv. | Atviras konkursas | value 132000 (241746). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/241746?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-26.  
  **Happened** 2023-11-06, 224 days later: Klaipėdos rajono savivaldybės administracija, P-2023/9011 Automobilio pirkimas ir veiklos nuoma. [ted:673199-2023](https://ted.europa.eu/en/notice/-/detail/673199-2023)
- **Saw** 2023-04-20: Savivaldybės įmonė Vilniaus rajono autobusų parkas, Nauji žemagrindžiai M3 autobusai | CPV 34121100 | planned start: 2023-II ketv. - 2023-III ketv. | Atviras konkursas | value 980000 (276348). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/276348?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-04-19.  
  **Happened** 2023-06-07, 48 days later: Savivaldybės įmonė Vilniaus rajono autobusų parkas, Autobusų pirkimas lizingu. [ted:337748-2023](https://ted.europa.eu/en/notice/-/detail/337748-2023)
- **Saw** 2024-03-13: UAB Panevėžio regiono atliekų tvarkymo centras, Lengvųjų automobilių techninio aptarnavimo, remonto ir remontui reikalingų atsarginių detalių teikimo paslaugos | CPV 34900000 50112000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value 60000 (321434). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/321434?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-13.  
  **Happened** 2024-07-16, 125 days later: UAB Panevėžio regiono atliekų tvarkymo centras, Lengvųjų automobilių techninio aptarnavimo, remonto ir remontui reikalingų atsarginių detalių teikimo paslaugos. [ted:424223-2024](https://ted.europa.eu/en/notice/-/detail/424223-2024)
- **Saw** 2024-05-10: Valstybės sienos apsaugos tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, Transporto priemonių remonto, aptarnavimo ir atsarginių dalių pirkimas | CPV 34300000 50100000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value 135000,00 (335076). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/335076?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-05-10.  
  **Happened** 2024-05-14, 4 days later: Valstybės sienos apsaugos tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, Transporto priemonių remonto, aptarnavimo ir atsarginių dalių pirkimas. [ted:284577-2024](https://ted.europa.eu/en/notice/-/detail/284577-2024)

Signals with no tender (false alarms): 2023-01-02 Valstybės įmonė Ignalinos atominė elektrinė (235306); 2023-06-05 Alytaus miesto savivaldybės administracija (280275); 2024-02-08 Kauno rajono savivaldybės administracija (310558).
Tenders with no signal (misses): [ted:821247-2026](https://ted.europa.eu/en/notice/-/detail/821247-2026) 2026-11-26; [ted:823579-2026](https://ted.europa.eu/en/notice/-/detail/823579-2026) 2026-11-26; [ted:824273-2026](https://ted.europa.eu/en/notice/-/detail/824273-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
