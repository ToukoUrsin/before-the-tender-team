# PARTIAL: Generic or biosimilar application under EMA evaluation: buyers that tender drugs by substance tender this one

**Idea.** EMA's monthly list of medicines under evaluation names a substance as a generic or biosimilar application about a year before the committee opinion. When a substance with no copy so far first shows up there, the buyers that already run single-substance drug tenders publish a call naming it.
**Rule.** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly list 'Applications for new human medicines under evaluation by the CHMP' (column 'Generic, hybrid or Biosimilar') and EMA's medicines data table (to check that no generic or biosimilar of the substance was authorised before)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.29 (95% interval 1.08 to 1.54) over a baseline of 8.5%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.26 (95% interval 1.08 to 1.47) over a baseline of 8.9%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-08-14: before 14% (299 of 2104), after 4.3% (38 of 880))

| | |
|---|---|
| Signals | 5178 in the file, 2984 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 337 of 2984 (95% interval 10% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.5% (organisation level; after the signal: 11%; n=2337) |
| Baseline 2: matched organisations without the signal | 8.9% (227 control organisations) |
| Same organisations, same length of time just before the signal | 7.2% |
| Lift over random days | 1.29 (95% interval 1.08 to 1.54) |
| Lift over matched organisations | 1.26 (95% interval 1.08 to 1.47) |
| Lead time (signal to tender) | median 389.0 days; middle half 225.0 to 563.0; 98% at least 30 days ahead (n=337) |
| Real tenders in scope | 8710; caught 404 (4.6%); missed 8306 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 3444 | 7.5% (259) | 3.2% (278 of 8710) | 1.02 |
| balanced | 730 | 2984 | 11% (337) | 4.6% (404 of 8710) | 1.29 |
| wide | 900 | 2514 | 16% (402) | 6.2% (543 of 8710) | 1.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2984 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.29 (95% interval 1.08 to 1.54) over a baseline of 8.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.26 (95% interval 1.08 to 1.47) over a baseline of 8.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 389.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-08-14: before 14% (299 of 2104), after 4.3% (38 of 880)

## Leakage
- Signals with any linked tender: 570. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-08-14: before 14% (299 of 2104), after 4.3% (38 of 880). Does not hold.

## Organisations
- 141 organisations in the signals, 141 found as buyers in the corpus (58 exact name, 0 by name inside name, 0 by key words, 83 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-07: Techniker Krankenkasse, EMA's monthly list of applications under evaluation (June 2021) names pirfenidone for the first time as a generic or hybrid application; reference product Esbriet, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-june-2021_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2023-06-07.  
  **Happened** 2022-01-18, 225 days later: Techniker Krankenkasse, Open House Rabattverträge 2022-01. [ted:25978-2022](https://ted.europa.eu/en/notice/-/detail/25978-2022)
- **Saw** 2021-06-07: Novitas BKK, EMA's monthly list of applications under evaluation (June 2021) names amifampridine for the first time as a generic or hybrid application; reference product Firdapse (previously Zenas), no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-june-2021_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2023-06-07.  
  **Happened** 2023-03-22, 653 days later: BKK24, Abschluss eines nicht-exkl. Rabattvertrags nach § 130a Abs. 8 SGB V zu Amifampridin, ATC-Code: N07XX05 für die Zeit vom 01.05.2023 bis zum 30.04.2025. [ted:172360-2023](https://ted.europa.eu/en/notice/-/detail/172360-2023)
- **Saw** 2021-10-08: SYKEHUSINNKJØP HF, EMA's monthly list of applications under evaluation (October 2021) names teriflunomide for the first time as a generic or hybrid application; reference product Aubagio, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-october-2021_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2023-10-08.  
  **Happened** 2023-04-24, 563 days later: SYKEHUSINNKJØP HF, 2405d Teriflunomide. [ted:240975-2023](https://ted.europa.eu/en/notice/-/detail/240975-2023)
- **Saw** 2022-01-07: Mobil Krankenkasse, EMA's monthly list of applications under evaluation (January 2022) names budesonide for the first time as a generic or hybrid application; reference product Jorveza, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-january-2022_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2024-01-07.  
  **Happened** 2022-04-29, 112 days later: WMF BKK, Abschluss eines nicht-exkl. Rabattvertrags nach § 130a Abs. 8 SGB V zu Formoterol, Budesonid und Glycopyrinum-bromid ATC-Code: R03AL11, für die Zeit vom 01.06.2022 bis zum 31.05.2024. [ted:224078-2022](https://ted.europa.eu/en/notice/-/detail/224078-2022)
- **Saw** 2022-12-12: Het Ziekenhuisnetwerk Antwerpen (ZNA) vzw, EMA's monthly list of applications under evaluation (December 2022) names ibuprofen for the first time as a generic or hybrid application; reference product Pedea, no copy authorised centrally so far. Buyer already tenders drugs by substance.. [source](https://www.ema.europa.eu/en/documents/report/applications-new-human-medicines-under-evaluation-chmp-december-2022_en.xlsx)  
  **Predicted** If EMA's monthly list of medicines under evaluation first names a substance as a generic or biosimilar application and no copy of it is authorised yet, expect a call naming that substance within 730 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2024-12-11.  
  **Happened** 2024-01-05, 389 days later: Het Ziekenhuisnetwerk Antwerpen (ZNA) vzw, Raamovereenkomst voor de levering van geneesmiddelen voor anesthesie en pijn. [ted:8035-2024](https://ted.europa.eu/en/notice/-/detail/8035-2024)

Signals with no tender (false alarms): 2021-01-11 Servicio Murciano de Salud; 2022-09-27 MercurHosp ASBL; 2023-08-14 Centrale de Négociation pour les Achats Hospitaliers.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827177-2026](https://ted.europa.eu/en/notice/-/detail/827177-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
