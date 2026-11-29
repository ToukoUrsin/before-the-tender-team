# PARTIAL: Generic or biosimilar application under EMA evaluation: German health insurers tender the substance

**Idea.** EMA's monthly list of medicines under evaluation names a substance as a generic or biosimilar application about a year before the committee opinion. When a substance with no copy so far first shows up there, the German statutory health insurers publish discount-contract calls naming it.
**Rule.** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each German statutory health insurer that already tenders drugs by substance.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly list 'Applications for new human medicines under evaluation by the CHMP' (column 'Generic, hybrid or Biosimilar') and EMA's medicines data table (to check that no generic or biosimilar of the substance was authorised before)

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.11 (95% interval 0.96 to 1.29) over a baseline of 27%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-06-09: before 35% (235 of 672), after 14% (31 of 226))

| | |
|---|---|
| Signals | 1337 in the file, 898 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 266 of 898 (95% interval 27% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 30%; n=713) |
| Baseline 2: matched organisations without the signal | 27% (45 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.50 (95% interval 1.25 to 1.81) |
| Lift over matched organisations | 1.11 (95% interval 0.96 to 1.29) |
| Lead time (signal to tender) | median 360.0 days; middle half 224.0 to 519.8; 98% at least 30 days ahead (n=266) |
| Real tenders in scope | 4891; caught 314 (6.4%); missed 4577 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 999 | 22% (219) | 4.6% (227 of 4891) | 1.28 |
| balanced | 730 | 898 | 30% (266) | 6.4% (314 of 4891) | 1.50 |
| wide | 900 | 797 | 37% (294) | 8.4% (409 of 4891) | 1.78 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 898 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 27% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.50 (95% interval 1.25 to 1.81) over a baseline of 20%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.11 (95% interval 0.96 to 1.29) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 360.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-09: before 35% (235 of 672), after 14% (31 of 226)

## Leakage
- Signals with any linked tender: 374. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-09: before 35% (235 of 672), after 14% (31 of 226). Does not hold.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-09: DAK-Gesundheit, EMA's monthly list of applications under evaluation (August 2021) names sorafenib for the first time as a generic or hybrid application; reference product Nexavar, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-august-2021_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2023-08-09.  
  **Happened** 2021-11-19, 102 days later: DAK-Gesundheit, Abschluss einer nicht-exklusiven Rabattvereinbarung nach § 130a Abs. 8 SGB V zum Wirkstoff Sorafenib, ATC L01XE05, für die Zeit 01.01.2022 - 31.12.2022 (zzgl. Verlängerungsoption 1x12 Monate). [ted:589355-2021](https://ted.europa.eu/en/notice/-/detail/589355-2021)
- **Saw** 2022-01-07: Techniker Krankenkasse, EMA's monthly list of applications under evaluation (January 2022) names sirolimus for the first time as a generic or hybrid application; reference product Rapamune, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-january-2022_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2024-01-07.  
  **Happened** 2022-08-19, 224 days later: Techniker Krankenkasse, Open House Rabattverträge 2022-15. [ted:452617-2022](https://ted.europa.eu/en/notice/-/detail/452617-2022)
- **Saw** 2022-01-07: AOK Niedersachsen. Die Gesundheitskasse., EMA's monthly list of applications under evaluation (January 2022) names budesonide for the first time as a generic or hybrid application; reference product Jorveza, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-january-2022_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2024-01-07.  
  **Happened** 2023-09-22, 623 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Budesonid (ausgenommen Inhalativa) (ATC-Code: A07EA06).. [ted:571993-2023](https://ted.europa.eu/en/notice/-/detail/571993-2023)
- **Saw** 2022-09-27: AOK Niedersachsen. Die Gesundheitskasse., EMA's monthly list of applications under evaluation (September 2022) names tocilizumab for the first time as a biosimilar application; reference product RoActemra, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-september-2022_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2024-09-26.  
  **Happened** 2023-09-22, 360 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Tocilizumab (ATC-Code: L04AC07).. [ted:572893-2023](https://ted.europa.eu/en/notice/-/detail/572893-2023)
- **Saw** 2023-04-14: GWQ ServicePlus AG, EMA's monthly list of applications under evaluation (April 2023) names pomalidomide for the first time as a generic or hybrid application; reference product Imnovid (previously Pomalidomide Celgene), no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-april-2023_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-04-13.  
  **Happened** 2024-08-30, 504 days later: GWQ ServicePlus AG, Abschluss nicht-exklusiver Rabattvereinbarungen nach § 130 a Abs. 8 SGB V mit dem Wirkstoff Pomalidomid. [ted:520817-2024](https://ted.europa.eu/en/notice/-/detail/520817-2024)

Signals with no tender (false alarms): 2021-01-11 Techniker Krankenkasse; 2022-08-10 AOK Sachsen-Anhalt; 2023-06-09 BKK WMF.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827444-2026](https://ted.europa.eu/en/notice/-/detail/827444-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
