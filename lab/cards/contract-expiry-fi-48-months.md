# PARTIAL: Finland: a 48-month contract with no renewal runs out

**Idea.** A contract notice that states a fixed 48-month term with no renewal tells you when the buyer must tender the same thing again.
**Rule.** If a Finnish contract notice states a 48-month term with no renewal, expect the same buyer's new competition or prior notice in the same CPV class (5 digits) within 180 days of publication date + 48 months.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract notices of Finnish buyers published 2021-01 to 2022-11 (TED search API + notice XML: duration and renewal fields)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 0.86 to 1.62) over a baseline of 36%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 141 in the file, 114 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 49 of 114 (95% interval 34% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 43%; n=114) |
| Baseline 2: matched organisations without the signal | 22% (179 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 1.18 (95% interval 0.86 to 1.62) |
| Lift over matched organisations | 1.90 (95% interval 1.27 to 2.82) |
| Lead time (signal to tender) | median 1333.0 days; middle half 1294.0 to 1471.0; 100% at least 30 days ahead (n=49) |
| Real tenders in scope | 12842; caught 660 (5.1%); missed 12182 |
| Of those in Viran's dataset | 447 in scope, 56 caught |

## What to tune: how many days after the computed end we still count
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 122 | 38% (46) | 4.5% (578 of 12842) | 1.18 |
| balanced | 180 | 114 | 43% (49) | 5.1% (660 of 12842) | 1.18 |
| wide | 365 | 72 | 33% (24) | 5.7% (730 of 12842) | 0.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 114 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 34% to 52% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 0.86 to 1.62) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.90 (95% interval 1.27 to 2.82) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1333.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-12-27: before 36% (29 of 80), after 59% (20 of 34)

## Leakage
- Signals with any linked tender: 63. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 141.

## Out of time
- cut 2021-12-27: before 36% (29 of 80), after 59% (20 of 34). Holds.

## Organisations
- 58 organisations in the signals, 58 found as buyers in the corpus (30 exact name, 0 by name inside name, 0 by key words, 28 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-12: Helsingin kaupunki, kaupunkiympäristön toimiala, Contract notice with a stated duration of 48 months and no renewal: Kokonaisurakka, uudisrakennus, Malmi, Heka Malmi Salavakuja 2 ERS (70946-2021). [source](https://ted.europa.eu/en/notice/-/detail/70946-2021)  
  **Predicted** If a Finnish contract notice states a 48-month term with no renewal, expect the same buyer's new competition or prior notice in the same CPV class (5 digits) within 180 days of publication date + 48 months. Window closes 2025-08-11.  
  **Happened** 2024-08-19, 1284 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, asuntotuotanto, Kokonaisurakka, peruskorjaus, Helsinki, HEKA Jakomäki Louhikkotie 20. [ted:496310-2024](https://ted.europa.eu/en/notice/-/detail/496310-2024)
- **Saw** 2021-09-01: Helsingin kaupunki, kaupunkiympäristön toimiala, Contract notice with a stated duration of 48 months and no renewal: Kokonaissuunnittelu, peruskorjaus, Helsinki, Kontula Heka Sakara 2 (442170-2021). [source](https://ted.europa.eu/en/notice/-/detail/442170-2021)  
  **Predicted** If a Finnish contract notice states a 48-month term with no renewal, expect the same buyer's new competition or prior notice in the same CPV class (5 digits) within 180 days of publication date + 48 months. Window closes 2026-02-28.  
  **Happened** 2025-03-18, 1294 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, asuntotuotanto, Hankesuunnittelu ja optio suunnittelusta (kokonaissuunnittelu), peruskorjaus, Helsinki, Heka Itäkeskus Asiakkaankatu 4. [ted:173805-2025](https://ted.europa.eu/en/notice/-/detail/173805-2025)
- **Saw** 2021-09-29: Turun seudun puhdistamo Oy, Contract notice with a stated duration of 48 months and no renewal: Turun seudun puhdistamo Oy:n suunnittelun puitejärjestely (491777-2021). [source](https://ted.europa.eu/en/notice/-/detail/491777-2021)  
  **Predicted** If a Finnish contract notice states a 48-month term with no renewal, expect the same buyer's new competition or prior notice in the same CPV class (5 digits) within 180 days of publication date + 48 months. Window closes 2026-03-28.  
  **Happened** 2025-10-09, 1471 days later: Turun seudun puhdistamo Oy, Turun seudun puhdistamo Oy:n suunnittelupalveluiden puitejärjestely. [ted:663536-2025](https://ted.europa.eu/en/notice/-/detail/663536-2025)
- **Saw** 2021-12-27: Espoon kaupunki, Contract notice with a stated duration of 48 months and no renewal: Työvaatteiden ja -suojaimien hankinta (666024-2021). [source](https://ted.europa.eu/en/notice/-/detail/666024-2021)  
  **Predicted** If a Finnish contract notice states a 48-month term with no renewal, expect the same buyer's new competition or prior notice in the same CPV class (5 digits) within 180 days of publication date + 48 months. Window closes 2026-06-25.  
  **Happened** 2026-03-31, 1555 days later: Espoon kaupunki, Vuokratyövaatteiden hankinta 2026. [ted:220571-2026](https://ted.europa.eu/en/notice/-/detail/220571-2026)
- **Saw** 2022-04-15: Helsingin kaupunki, kaupunkiympäristön toimiala, Contract notice with a stated duration of 48 months and no renewal: Syväsäiliöt ja tapahtumaroska-astiat (199449-2022). [source](https://ted.europa.eu/en/notice/-/detail/199449-2022)  
  **Predicted** If a Finnish contract notice states a 48-month term with no renewal, expect the same buyer's new competition or prior notice in the same CPV class (5 digits) within 180 days of publication date + 48 months. Window closes 2026-10-12.  
  **Happened** 2025-12-08, 1333 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Kaupunkiympäristön toimialan yleisten alueiden tuhka-astioiden hankinta. [ted:812063-2025](https://ted.europa.eu/en/notice/-/detail/812063-2025)

Signals with no tender (false alarms): 2021-01-08 Metropolia Ammattikorkeakoulu Oy (5978-2021); 2021-06-07 Helsingin kaupunki, kaupunkiympäristön toimiala (284028-2021); 2021-10-22 Espoon kaupunki (535620-2021).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825248-2026](https://ted.europa.eu/en/notice/-/detail/825248-2026) 2026-11-27; [ted:825401-2026](https://ted.europa.eu/en/notice/-/detail/825401-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/measured.md, 'Contract expiry'; /tmp/viran-b-scripts/expiry.py + expmatch.py", "n_signals": 141, "hit_rate": 0.411, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "11 confirmed Finnish 48-month re-tenders, median error 46 days; only about 8% of such contracts had a matching re-tender on TED (saved output: 58 of 141 had any same-CPV5 notice two or more years later)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
