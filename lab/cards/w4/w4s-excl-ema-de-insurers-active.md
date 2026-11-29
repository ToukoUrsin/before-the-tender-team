# PARTIAL: Drug exclusivity ends: German health insurers that currently publish drug calls tender the substance

**Idea.** When the EU medicines agency recommends the first generic or biosimilar copy of a drug, the buyers that already run single-substance drug tenders publish a call naming that substance.
**Rule.** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly CHMP meeting highlights (positive opinions for generic and biosimilar medicines) and EMA's medicines data table (first generic/biosimilar per active substance)

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.25 (95% interval 1.05 to 1.49) over a baseline of 30%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 572 in the file, 494 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 185 of 494 (95% interval 33% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 37%; n=494) |
| Baseline 2: matched organisations without the signal | 30% (42 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 1.93 (95% interval 1.56 to 2.39) |
| Lift over matched organisations | 1.25 (95% interval 1.05 to 1.49) |
| Lead time (signal to tender) | median 241.0 days; middle half 116.0 to 356.0; 100% at least 30 days ahead (n=185) |
| Real tenders in scope | 4162; caught 216 (5.2%); missed 3946 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 522 | 30% (158) | 3.8% (158 of 4162) | 1.91 |
| balanced | 540 | 494 | 37% (185) | 5.2% (216 of 4162) | 1.93 |
| wide | 730 | 465 | 43% (202) | 6.6% (273 of 4162) | 1.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 494 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 33% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.93 (95% interval 1.56 to 2.39) over a baseline of 19%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.25 (95% interval 1.05 to 1.49) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 241.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-23: before 37% (139 of 372), after 38% (46 of 122)

## Leakage
- Signals with any linked tender: 246. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-23: before 37% (139 of 372), after 38% (46 of 122). Holds.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (19 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-25: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, EMA's medicines committee recommended the first generic of amifampridine (Amifampridine SERB); reference product Firdapse (previously Zenas). Buyer had 99 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-21-24-march-2022)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2023-09-16.  
  **Happened** 2022-07-19, 116 days later: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, Abschluss nicht-exklusiver Arzneimittel-Rabattvereinbarungen nach § 130a Abs. 8 SGB V im Wege eines sog. Open-House-Modells zum Wirkstoff Amifampridin (ATC-Code nach WHO: N07XX05). [ted:391182-2022](https://ted.europa.eu/en/notice/-/detail/391182-2022)
- **Saw** 2022-03-25: GWQ ServicePlus AG, EMA's medicines committee recommended the first generic of amifampridine (Amifampridine SERB); reference product Firdapse (previously Zenas). Buyer had 26 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-21-24-march-2022)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2023-09-16.  
  **Happened** 2022-06-03, 70 days later: GWQ ServicePlus AG, Abschluss nicht-exklusiver Rabattvereinbarungen nach § 130 a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Amifampridin. [ted:296245-2022](https://ted.europa.eu/en/notice/-/detail/296245-2022)
- **Saw** 2023-12-15: AOK Rheinland-Pfalz/Saarland - Die Gesundheitskasse, EMA's medicines committee recommended the first generic of pomalidomide (Pomalidomide Viatris); reference product Imnovid (previously Pomalidomide Celgene). Buyer had 166 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-11-14-december-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-06-07.  
  **Happened** 2024-08-12, 241 days later: AOK Rheinland-Pfalz/Saarland - Die Gesundheitskasse, Abschluss nicht exklusiver Rabattverträge gemäß §§ 130a Abs. 8/130c Abs. 1 SGB V zu Arzneimitteln mit dem Wirkstoff Pomalidomid (L04AX06) im Rahmen eines sogenannten Open-House-Modells.. [ted:482717-2024](https://ted.europa.eu/en/notice/-/detail/482717-2024)
- **Saw** 2024-03-22: DAK-Gesundheit, EMA's medicines committee recommended the first biosimilar of denosumab (Jubbonti); reference product Prolia. Buyer had 209 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-18-21-march-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-09-13.  
  **Happened** 2025-05-20, 424 days later: DAK-Gesundheit, Abschluss einer nicht-exklusiven Rabattvereinbarung nach § 130a Abs. 8 SGB V zum Wirkstoff Denosumab, ATC M05BX04 für die Zeit 01.07.2025 - 30.06.2026 (zzgl. Verlängerungsoption 1x 12 Monate). [ted:324641-2025](https://ted.europa.eu/en/notice/-/detail/324641-2025)
- **Saw** 2024-07-26: DAK-Gesundheit, EMA's medicines committee recommended the first generic of axitinib (Axitinib Accord); reference product Inlyta. Buyer had 233 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-july-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-01-17.  
  **Happened** 2025-07-17, 356 days later: DAK-Gesundheit, Abschluss einer nicht-exklusiven Rabattvereinbarung nach § 130a Abs. 8 SGB V zum Wirkstoff Axitinib, ATC L01EK01 für die Zeit 01.09.2025 - 31.08.2027 (zzgl. Verlängerungsoption 1x12 Monate). [ted:466586-2025](https://ted.europa.eu/en/notice/-/detail/466586-2025)

Signals with no tender (false alarms): 2022-01-28 GWQ ServicePlus AG; 2023-03-31 BKK24; 2024-02-23 DAK-Gesundheit.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827444-2026](https://ted.europa.eu/en/notice/-/detail/827444-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
