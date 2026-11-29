# PARTIAL: Czechia: UOHS cancels only single acts of the buyer (control group)

**Idea.** Control group: when the review body cancels only an exclusion or the selection of the supplier, the same procedure continues and no new call is needed.
**Rule.** Control: if UOHS cancels only single acts of the buyer (exclusion, selection of the supplier), test whether a new call from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final and public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** UOHS decision collection, public procurement (uohs.gov.cz, Sbirky rozhodnuti)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.14 (95% interval 0.71 to 1.84) over a baseline of 17%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 170 in the file, 150 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 29 of 150 (95% interval 14% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 19%; n=150) |
| Baseline 2: matched organisations without the signal | 0.7% (265 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.14 (95% interval 0.71 to 1.84) |
| Lift over matched organisations | 19.67 (95% interval 3.87 to 99.87) |
| Lead time (signal to tender) | median 85.0 days; middle half 50.0 to 171.0; 83% at least 30 days ahead (n=29) |
| Real tenders in scope | 35949; caught 47 (0.1%); missed 35902 |
| Of those in Viran's dataset | 120 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 161 | 11% (18) | 0.1% (26 of 35949) | 1.13 |
| balanced | 240 | 150 | 19% (29) | 0.1% (47 of 35949) | 1.14 |
| wide | 365 | 133 | 22% (29) | 0.2% (78 of 35949) | 0.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 150 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 14% to 26% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 0.71 to 1.84) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 19.67 (95% interval 3.87 to 99.87) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 170 of 170 dates are estimates; scored 5 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-03: before 11% (12 of 105), after 38% (17 of 45)

## Leakage
- Signals with any linked tender: 48. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 170. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-03: before 11% (12 of 105), after 38% (17 of 45). Holds.

## Organisations
- 124 organisations in the signals, 124 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 84 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-08: Regionální muzeum v Mikulově, příspěvková organizace, UOHS cancels single acts of the buyer (exclusion, selection); the procedure continues | challenged notice F2020-013490: Dům přírody Pálavy (S0287/2022/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-18452.html)  
  **Predicted** Control: if UOHS cancels only single acts of the buyer (exclusion, selection of the supplier), test whether a new call from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final and public. Window closes 2023-07-06.  
  **Happened** 2023-04-28, 171 days later: Regionální muzeum v Mikulově, příspěvková organizace, Dům přírody Pálavy – vybavení – IV. řízení. [ted:256602-2023](https://ted.europa.eu/en/notice/-/detail/256602-2023)
- **Saw** 2023-08-16: Vysoká škola chemicko-technologická v Praze, UOHS cancels single acts of the buyer (exclusion, selection); the procedure continues | challenged notice 694224-2022: NPO_Transmisní elektronový mikroskop (S0239/2023). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-19238.html)  
  **Predicted** Control: if UOHS cancels only single acts of the buyer (exclusion, selection of the supplier), test whether a new call from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final and public. Window closes 2024-04-12.  
  **Happened** 2024-03-11, 208 days later: Vysoká škola chemicko-technologická v Praze, NPO_Transmisní elektronový mikroskop - OPAKOVÁNÍ. [ted:145074-2024](https://ted.europa.eu/en/notice/-/detail/145074-2024)
- **Saw** 2025-04-29: Zlínský kraj, UOHS cancels single acts of the buyer (exclusion, selection); the procedure continues | challenged notice 296437-2023: Uherskohradišťská nemocnice a.s. – Rekonstrukce objektu č. 11 (S0992/2024/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-22818.html)  
  **Predicted** Control: if UOHS cancels only single acts of the buyer (exclusion, selection of the supplier), test whether a new call from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final and public. Window closes 2025-12-25.  
  **Happened** 2025-07-23, 85 days later: Zlínský kraj, Uherskohradišťská nemocnice a.s. – Rekonstrukce objektu č. 11. [ted:480615-2025](https://ted.europa.eu/en/notice/-/detail/480615-2025)
- **Saw** 2025-12-29: Ředitelství silnic a dálnic s. p., UOHS cancels single acts of the buyer (exclusion, selection); the procedure continues | challenged notice 238230-2025: Výkon činnosti dendrologa - SSÚD 10 a 30 (S0711/2025/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-23580.html)  
  **Predicted** Control: if UOHS cancels only single acts of the buyer (exclusion, selection of the supplier), test whether a new call from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final and public. Window closes 2026-08-26.  
  **Happened** 2026-01-12, 14 days later: Ředitelství silnic a dálnic s. p., Výkon činnosti dendrologa - Ústecký kraj. [ted:15549-2026](https://ted.europa.eu/en/notice/-/detail/15549-2026)
- **Saw** 2026-03-16: České dráhy, a.s., UOHS cancels single acts of the buyer (exclusion, selection); the procedure continues | challenged notice 166736-2025: Rámcová dohoda na opravy podvozků elektrických jednotek řady 640, 640.1, 640.2, 650, 650.2, 660 a 661 (S0837/2025/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-23813.html)  
  **Predicted** Control: if UOHS cancels only single acts of the buyer (exclusion, selection of the supplier), test whether a new call from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final and public. Window closes 2026-11-11.  
  **Happened** 2026-05-05, 50 days later: České dráhy, a.s., Rámcová dohoda na opravy podvozků jednopodlažních elektrických jednotek. [ted:306272-2026](https://ted.europa.eu/en/notice/-/detail/306272-2026)

Signals with no tender (false alarms): 2021-02-04 Ředitelství silnic a dálnic s. p. (S0445/2020); 2022-10-19 Lesy České republiky, s.p. (S0249/2022/VZ); 2024-07-06 Národní divadlo moravskoslezské, příspěvková organizace (S0079/2024).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824600-2026](https://ted.europa.eu/en/notice/-/detail/824600-2026) 2026-11-27; [ted:824711-2026](https://ted.europa.eu/en/notice/-/detail/824711-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4frt-cz-vvz-2021.jsonl (6166 tenders). Thresholds: lab/bench.py, top of file.
