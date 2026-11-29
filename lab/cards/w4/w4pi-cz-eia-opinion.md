# PARTIAL: Czechia: EIA opinion published (stanovisko) by a public buyer, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA opinion published (stanovisko)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech body that buys through TED has the step 'EIA opinion published (stanovisko)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: hit rate (16%, 95% interval 9.5% to 24% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.83 (95% interval 0.62 to 5.38) over a baseline of 6.4%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 139 in the file, 90 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 14 of 90 (95% interval 9.5% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.4% (organisation level; after the signal: 12%; n=65) |
| Baseline 2: matched organisations without the signal | 0% (113 control organisations) |
| Same organisations, same length of time just before the signal | 8.1% |
| Lift over random days | 1.83 (95% interval 0.62 to 5.38) |
| Lift over matched organisations | 29.00 (95% interval 1.76 to 478.92) |
| Lead time (signal to tender) | median 492.0 days; middle half 283.2 to 541.8; 100% at least 30 days ahead (n=14) |
| Real tenders in scope | 6529; caught 51 (0.8%); missed 6478 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 119 | 6.7% (8) | 0.5% (31 of 6529) | 1.18 |
| balanced | 730 | 90 | 16% (14) | 0.8% (51 of 6529) | 1.83 |
| wide | 1095 | 69 | 19% (13) | 1.1% (74 of 6529) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 90 scoreable signals (need 30)
- FAIL **hit rate**: 16%, 95% interval 9.5% to 24% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.83 (95% interval 0.62 to 5.38) over a baseline of 6.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.00 (95% interval 1.76 to 478.92) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 492.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-16: before 17% (11 of 63), after 11% (3 of 27)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-16: before 17% (11 of 63), after 11% (3 of 27). Holds.

## Organisations
- 61 organisations in the signals, 61 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 51 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-18: Správa železnic, státní organizace, Optimalizace trati odb. Berounka (včetně) - Karlštejn (včetně) (OV1226). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV1226?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA opinion published (stanovisko)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-06-18.  
  **Happened** 2023-01-02, 563 days later: Správa železnic, státní organizace, Optimalizace trati Karlštejn (mimo) - Beroun (mimo). [ted:288-2023](https://ted.europa.eu/en/notice/-/detail/288-2023)
- **Saw** 2021-09-09: ORLEN Unipetrol RPA s.r.o., Teplárna T600 (OV4209). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV4209?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA opinion published (stanovisko)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-09-09.  
  **Happened** 2022-06-10, 274 days later: ORLEN Unipetrol RPA s.r.o., Heat and Power Plant T600 / Teplárna T600. [ted:309870-2022](https://ted.europa.eu/en/notice/-/detail/309870-2022)
- **Saw** 2022-10-26: Energotrans, a.s., Paroplynový cyklus EMĚ (MZP514). [source](https://portal.cenia.cz/eiasea/detail/EIA_MZP514?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA opinion published (stanovisko)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-10-25.  
  **Happened** 2024-02-23, 485 days later: Energotrans, a.s., Zdroj chladící vody a potrubní řad pro PPC1. [ted:113635-2024](https://ted.europa.eu/en/notice/-/detail/113635-2024)
- **Saw** 2022-11-21: Správa železnic, státní organizace, Modernizace trati Plzeň - Domažlice - st.hranice SRN, 3. stavba, úsek Stod (mimo) - Domažlice (včetně) (OV3090). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV3090?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA opinion published (stanovisko)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-11-20.  
  **Happened** 2024-04-30, 526 days later: Správa železnic, státní organizace, Modernizace trati Plzeň - Domažlice - st.hranice SRN, 3. stavba, úsek Stod (mimo) - Domažlice (včetně). [ted:257467-2024](https://ted.europa.eu/en/notice/-/detail/257467-2024)
- **Saw** 2024-11-05: ZEVO PÍSEK s.r.o., ZEVO Písek (OV2078). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV2078?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA opinion published (stanovisko)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-11-05.  
  **Happened** 2025-02-14, 101 days later: ZEVO PÍSEK s.r.o., Výstavba ZEVO Písek. [ted:102993-2025](https://ted.europa.eu/en/notice/-/detail/102993-2025)

Signals with no tender (false alarms): 2022-05-25 Ředitelství silnic a dálnic s. p. (HKK1014); 2023-01-02 LB MINERALS, s.r.o. (MZP498); 2023-02-21 OKD, a.s. (OV9220).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825072-2026](https://ted.europa.eu/en/notice/-/detail/825072-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
