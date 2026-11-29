# PROVEN: Lithuania: 2023-2024 plan lines, transport (CPV 34, 60)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2059 in the file, 1885 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 460 of 1885 (95% interval 23% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.0% (organisation level; after the signal: 24%; n=1885) |
| Baseline 2: matched organisations without the signal | 1.2% (33 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.04 (95% interval 2.56 to 3.61) |
| Lift over matched organisations | 19.76 (95% interval 13.10 to 29.82) |
| Lead time (signal to tender) | median 53.5 days; middle half 9.0 to 139.0; 61% at least 30 days ahead (n=460) |
| Real tenders in scope | 1980; caught 648 (33%); missed 1332 |
| Of those in Viran's dataset | 11 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1885 | 20% (373) | 25% (495 of 1980) | 3.74 |
| balanced | 365 | 1885 | 24% (460) | 33% (648 of 1980) | 3.04 |
| wide | 540 | 1885 | 27% (502) | 38% (747 of 1980) | 2.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1885 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 23% to 26% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.04 (95% interval 2.56 to 3.61) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 19.76 (95% interval 13.10 to 29.82) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 53.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-27: before 25% (331 of 1319), after 23% (129 of 566)

## Leakage
- Signals with any linked tender: 548. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 86 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-27: before 25% (331 of 1319), after 23% (129 of 566). Holds.

## Organisations
- 384 organisations in the signals, 314 found as buyers in the corpus (42 exact name, 2 by name inside name, 17 by key words, 253 by national id); 70 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-18: Lietuvos kariuomenės Karo policija, Transporto priemonės nuoma be vairuotojo (SUMMIT) | CPV 34100000 | planned start: 2023-I ketv. - 2023-IV ketv. | Atviras konkursas | value  (242600). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/242600?type=3)  
  **Predicted** If a Lithuanian buyer publishes a plan line for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-18.  
  **Happened** 2023-01-23, 5 days later: Lietuvos kariuomenės Karo policija, TRANSPORTO PRIEMONIŲ NUOMA BE VAIRUOTOJO. [ted:44620-2023](https://ted.europa.eu/en/notice/-/detail/44620-2023)
- **Saw** 2023-01-30: AB „Amber Grid”, (VPP-3024) Transporto priemonių veiklos nuoma | CPV 34100000 | planned start: 2023-I ketv. - 2023-I ketv. | Atviras konkursas | value  (246532). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/246532?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-30.  
  **Happened** 2023-02-08, 9 days later: AB „Amber Grid”, (VPP-3024) TRANSPORTO PRIEMONIŲ VEIKLOS NUOMA. [ted:80267-2023](https://ted.europa.eu/en/notice/-/detail/80267-2023)
- **Saw** 2023-02-24: Lietuvos bankas, Šarvuotas automobilis | CPV 34110000 | planned start: 2023-II ketv. - 2023-III ketv. | Atviras konkursas | value 1 vnt. (254192). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/254192?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-02-24.  
  **Happened** 2023-04-18, 53 days later: Lietuvos bankas, Šarvuotas automobilis. [ted:229394-2023](https://ted.europa.eu/en/notice/-/detail/229394-2023)
- **Saw** 2023-03-14: Gynybos resursų agentūra prie Krašto apsaugos ministerijos, Orlaivių vilkikai (mažos galios) | CPV 34144740 | planned start: 2023-I ketv. - 2023-I ketv. | Atviras konkursas | value - (265501). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/265501?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-13.  
  **Happened** 2023-07-31, 139 days later: Gynybos resursų agentūra prie Krašto apsaugos ministerijos, Orlaivių vilkikai (mažos galios). [ted:464399-2023](https://ted.europa.eu/en/notice/-/detail/464399-2023)
- **Saw** 2023-08-10: Uždaroji akcinė bendrovė "GRINDA", 1387 Krovininių automobilių nuoma | CPV 34100000 | planned start: 2023-III ketv. - 2023-III ketv. | Atviras konkursas (supaprastintas) | value 70000,00 (284038). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/284038?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for transport (CPV 34, 60), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-08-09.  
  **Happened** 2024-04-03, 237 days later: Uždaroji akcinė bendrovė "GRINDA", 1970 Krovininių automobilių nuoma. [ted:194667-2024](https://ted.europa.eu/en/notice/-/detail/194667-2024)

Signals with no tender (false alarms): 2023-01-02 Valstybės įmonė Ignalinos atominė elektrinė (235305); 2023-06-02 Viešoji įstaiga "GO Vilnius" (275630); 2024-02-14 Uždaroji akcinė bendrovė "GRINDA" (312714).
Tenders with no signal (misses): [ted:821247-2026](https://ted.europa.eu/en/notice/-/detail/821247-2026) 2026-11-26; [ted:823579-2026](https://ted.europa.eu/en/notice/-/detail/823579-2026) 2026-11-26; [ted:824273-2026](https://ted.europa.eu/en/notice/-/detail/824273-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
