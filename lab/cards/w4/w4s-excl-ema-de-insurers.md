# PARTIAL: Drug exclusivity ends: German health insurers tender the substance

**Idea.** When the EU medicines agency recommends the first generic or biosimilar copy of a drug, the German statutory health insurers publish discount-contract calls naming that substance.
**Rule.** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly CHMP meeting highlights (positive opinions for generic and biosimilar medicines) and EMA's medicines data table (first generic/biosimilar per active substance)

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.21 (95% interval 1.01 to 1.45) over a baseline of 23%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 880 in the file, 674 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 191 of 674 (95% interval 25% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 28%; n=674) |
| Baseline 2: matched organisations without the signal | 23% (45 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.56 (95% interval 1.28 to 1.91) |
| Lift over matched organisations | 1.21 (95% interval 1.01 to 1.45) |
| Lead time (signal to tender) | median 231.0 days; middle half 113.5 to 355.5; 100% at least 30 days ahead (n=191) |
| Real tenders in scope | 4163; caught 216 (5.2%); missed 3947 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 750 | 22% (164) | 3.8% (158 of 4163) | 1.70 |
| balanced | 540 | 674 | 28% (191) | 5.2% (216 of 4163) | 1.56 |
| wide | 730 | 599 | 35% (208) | 6.6% (273 of 4163) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 674 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 25% to 32% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.56 (95% interval 1.28 to 1.91) over a baseline of 18%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.21 (95% interval 1.01 to 1.45) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 231.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-22: before 32% (160 of 499), after 18% (31 of 175)

## Leakage
- Signals with any linked tender: 252. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-22: before 32% (160 of 499), after 18% (31 of 175). Holds.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-31: DAK-Gesundheit, EMA's medicines committee recommended the first generic of dabigatran (Dabigatran Etexilate Accord); reference product Pradaxa. Buyer had 133 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-27-30-march-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2024-09-21.  
  **Happened** 2023-07-21, 112 days later: DAK-Gesundheit, Abschluss einer nicht-exklusiven Rabattvereinbarung nach § 130a Abs. 8 SGB V zum Wirkstoff Dabigatran, ATC B01AE07 für die Zeit 01.09.2023 - 31.08.2025. [ted:440194-2023](https://ted.europa.eu/en/notice/-/detail/440194-2023)
- **Saw** 2023-07-21: energie-BKK, EMA's medicines committee recommended the first biosimilar of tocilizumab (Tyenne); reference product RoActemra. Buyer had 3 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-17-20-july-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-01-11.  
  **Happened** 2023-09-22, 63 days later: BKK 24, Abschluss eines nicht-exkl. Rabattvertrags nach § 130a Abs. 8 SGB V zu Tocilizumab, ATC-Code: L04AC07 für die Zeit vom 01.11.2023 bis zum 31.10.2025. [ted:569437-2023](https://ted.europa.eu/en/notice/-/detail/569437-2023)
- **Saw** 2024-01-26: AOK Niedersachsen. Die Gesundheitskasse., EMA's medicines committee recommended the first generic of paliperidone (Niapelf); reference product Byannli (previously Paliperidone Janssen-Cilag International). Buyer had 107 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-january-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-07-19.  
  **Happened** 2024-09-13, 231 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Paliperidon – nur Depot-Injektionssuspensionen zur Drei-Monats-Dosierung (ATC-Code: N05AX13).. [ted:550349-2024](https://ted.europa.eu/en/notice/-/detail/550349-2024)
- **Saw** 2024-03-22: DAK-Gesundheit, EMA's medicines committee recommended the first biosimilar of denosumab (Jubbonti); reference product Prolia. Buyer had 209 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-18-21-march-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-09-13.  
  **Happened** 2025-05-20, 424 days later: DAK-Gesundheit, Abschluss einer nicht-exklusiven Rabattvereinbarung nach § 130a Abs. 8 SGB V zum Wirkstoff Denosumab, ATC M05BX04 für die Zeit 01.07.2025 - 30.06.2026 (zzgl. Verlängerungsoption 1x 12 Monate). [ted:324641-2025](https://ted.europa.eu/en/notice/-/detail/324641-2025)
- **Saw** 2024-06-28: AOK Sachsen-Anhalt, EMA's medicines committee recommended the first generic of nilotinib (Nilotinib Accord); reference product Tasigna. Buyer had 173 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-24-27-june-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-12-20.  
  **Happened** 2025-06-18, 355 days later: AOK Sachsen - Anhalt, Arzneimittel mit dem Wirkstoff Nilotinib (ATC: L01EA03). [ted:391782-2025](https://ted.europa.eu/en/notice/-/detail/391782-2025)

Signals with no tender (false alarms): 2022-01-28 GWQ ServicePlus AG; 2023-07-21 BKK exklusiv; 2024-03-22 BKK WMF.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827444-2026](https://ted.europa.eu/en/notice/-/detail/827444-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
