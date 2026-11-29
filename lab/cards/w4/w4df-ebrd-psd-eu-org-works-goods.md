# DEAD: EBRD: project summary for a state-sector client in an EU member state -> works or goods tender from that client on TED

**Idea.** EBRD clients in EU member states tender on TED, not on the EBRD portal, and do not quote the project number; the summary may still announce buying by that client.
**Rule.** If the EBRD discloses a project summary document for a state-sector client in an EU member state, expect a works or goods tender from that client on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EBRD project summary documents (PSD), full export projectsData.csv

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.12, interval 0.93 to 1.36, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 89% of random days are followed by one inside the window, so the best possible lift is 1.12 and the measured one is 1.12

| | |
|---|---|
| Signals | 56 in the file, 28 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 96%: 27 of 28 (95% interval 82% to 99%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 100%; n=18) |
| Baseline 2: matched organisations without the signal | 96% (192 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.12 (95% interval 0.93 to 1.36) |
| Lift over matched organisations | 1.01 (95% interval 0.89 to 1.14) |
| Lead time (signal to tender) | median 28.0 days; middle half 6.0 to 88.5; 48% at least 30 days ahead (n=27) |
| Real tenders in scope | 7679; caught 2041 (27%); missed 5638 |
| Of those in Viran's dataset | 58 in scope, 17 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 31 | 84% (26) | 12% (903 of 7679) | 0.95 |
| balanced | 730 | 28 | 96% (27) | 27% (2041 of 7679) | 1.12 |
| wide | 1095 | 23 | 96% (22) | 46% (3556 of 7679) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 28 scoreable signals (need 30)
- PASS **hit rate**: 96%, 95% interval 82% to 99% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.93 to 1.36) over a baseline of 89%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.01 (95% interval 0.89 to 1.14) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-18: before 94% (17 of 18), after 100% (10 of 10)

## Leakage
- Signals with any linked tender: 51. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (26%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-11-18: before 94% (17 of 18), after 100% (10 of 10). Holds.

## Organisations
- 48 organisations in the signals, 44 found as buyers in the corpus (44 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-14: Akciju sabiedrība “Latvenergo”, Latvenergo Green Bonds [client: Latvenergo; Energy; status Signed] (EBRD-51879-EU). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51879.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector client in an EU member state, expect a works or goods tender from that client on TED within 730 days. Window closes 2023-06-14.  
  **Happened** 2021-08-20, 67 days later: Akciju sabiedrība "Latvenergo", Degvielas, preču un pakalpojumu iegāde mazumtirdzniecības vietās, izmantojot kredītkartes. [ted:425353-2021](https://ted.europa.eu/en/notice/-/detail/425353-2021)
- **Saw** 2022-05-25: HEP d.d., Hrvatska Elektroprivreda d.d. GoGreen [client: Hrvatska elektroprivreda (HEP); Energy; status Disbursing] (EBRD-52803-EU). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52803.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector client in an EU member state, expect a works or goods tender from that client on TED within 730 days. Window closes 2024-05-24.  
  **Happened** 2022-05-27, 2 days later: Hrvatska elektroprivreda d.d., Amirano-betonski nogari. [ted:286987-2022](https://ted.europa.eu/en/notice/-/detail/286987-2022)
- **Saw** 2022-09-13: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - СЛИВЕН ООД, ESIF: Sliven Water Project [client: Water and sewage company of Sliven; Municipal Infrastructure; status Cancelled] (EBRD-53562-EU). [source](https://www.ebrd.com/home/work-with-us/projects/psd/53562.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector client in an EU member state, expect a works or goods tender from that client on TED within 730 days. Window closes 2024-09-12.  
  **Happened** 2023-09-22, 374 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - СЛИВЕН ООД, Доставка на оборудване за изграждане на фиксирана система за дистанционно отчитане и интеграция на данни в софтуер за фактуриране на “Водоснабдяване и канализация - Сливен” ООД. [ted:571047-2023](https://ted.europa.eu/en/notice/-/detail/571047-2023)
- **Saw** 2022-11-18: ELES, d. o. o., operater kombiniranega prenosnega in distribucijskega elektroenergetskega omrežja, RLF - ELES WCF [client: ELES; Energy; status Cancelled] (EBRD-54099-EU). [source](https://www.ebrd.com/home/work-with-us/projects/psd/54099.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector client in an EU member state, expect a works or goods tender from that client on TED within 730 days. Window closes 2024-11-17.  
  **Happened** 2022-11-23, 5 days later: ELES, d.o.o., sistemski operater prenosnega elektroenergetskega omrežja, Podaljšanje pravice za nadgradnje licenc Maximo. [ted:649479-2022](https://ted.europa.eu/en/notice/-/detail/649479-2022)
- **Saw** 2022-11-22: AQUATIM S.A. Timisoara, 14.4 million loan to Aquatim in Romania [client: Aquatim; Municipal Infrastructure; status Disbursing] (EBRD-53923-EU). [source](https://www.ebrd.com/home/work-with-us/projects/psd/53923.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector client in an EU member state, expect a works or goods tender from that client on TED within 730 days. Window closes 2024-11-21.  
  **Happened** 2022-12-20, 28 days later: AQUATIM S.A. Timisoara, Autocuratitor combinat cu perete fix, capacitate minim 9 mc. [ted:709776-2022](https://ted.europa.eu/en/notice/-/detail/709776-2022)

Signals with no tender (false alarms): 2022-09-21 БУЛГАРГАЗ ЕАД (EBRD-53910-EU).
Tenders with no signal (misses): [ted:824974-2026](https://ted.europa.eu/en/notice/-/detail/824974-2026) 2026-11-27; [ted:825711-2026](https://ted.europa.eu/en/notice/-/detail/825711-2026) 2026-11-27; [ted:826594-2026](https://ted.europa.eu/en/notice/-/detail/826594-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
