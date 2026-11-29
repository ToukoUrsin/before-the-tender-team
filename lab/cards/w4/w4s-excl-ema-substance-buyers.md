# PROVEN: Drug exclusivity ends: buyers that tender drugs by substance tender this one

**Idea.** When the EU medicines agency recommends the first generic or biosimilar copy of a drug, the buyers that already run single-substance drug tenders publish a call naming that substance.
**Rule.** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly CHMP meeting highlights (positive opinions for generic and biosimilar medicines) and EMA's medicines data table (first generic/biosimilar per active substance)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6906 in the file, 2249 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 277 of 2249 (95% interval 11% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 12%; n=2248) |
| Baseline 2: matched organisations without the signal | 8.0% (482 control organisations) |
| Same organisations, same length of time just before the signal | 7.5% |
| Lift over random days | 1.97 (95% interval 1.62 to 2.39) |
| Lift over matched organisations | 1.54 (95% interval 1.29 to 1.84) |
| Lead time (signal to tender) | median 280.0 days; middle half 145.0 to 375.0; 99% at least 30 days ahead (n=277) |
| Real tenders in scope | 26204; caught 313 (1.2%); missed 25891 |
| Of those in Viran's dataset | 40 in scope, 0 caught |

## What to tune: which buyers we alert on
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["de-insurer"] | 674 | 28% (191) | 0.8% (216 of 26204) | 1.62 |
| balanced | ["de-insurer", "eu15-efta"] | 2249 | 12% (277) | 1.2% (313 of 26204) | 1.97 |
| wide | ["de-insurer", "eu15-efta", "eu-2004-plus"] | 4790 | 12% (560) | 2.6% (690 of 26204) | 1.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2249 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.97 (95% interval 1.62 to 2.39) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.54 (95% interval 1.29 to 1.84) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 280.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-28: before 14% (237 of 1720), after 7.6% (40 of 529)

## Leakage
- Signals with any linked tender: 608. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-28: before 14% (237 of 1720), after 7.6% (40 of 529). Holds.

## Organisations
- 288 organisations in the signals, 288 found as buyers in the corpus (84 exact name, 0 by name inside name, 0 by key words, 204 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-25: GWQ ServicePlus AG, EMA's medicines committee recommended the first generic of amifampridine (Amifampridine SERB); reference product Firdapse (previously Zenas). Buyer had 26 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-21-24-march-2022)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2023-09-16.  
  **Happened** 2022-06-03, 70 days later: GWQ ServicePlus AG, Abschluss nicht-exklusiver Rabattvereinbarungen nach § 130 a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Amifampridin. [ted:296245-2022](https://ted.europa.eu/en/notice/-/detail/296245-2022)
- **Saw** 2023-03-31: ch Verdun Saint-Mihiel, EMA's medicines committee recommended the first generic of dabigatran (Dabigatran Etexilate Accord); reference product Pradaxa. Buyer had 3 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-27-30-march-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2024-09-21.  
  **Happened** 2024-07-04, 461 days later: GCS GRAPS Grand Est, Fourniture de spécialités pharmaceutiques au profit des adhérents du GCS GRAPS Grand Est - Relance de lots génériques et biosimilaires. [ted:399567-2024](https://ted.europa.eu/en/notice/-/detail/399567-2024)
- **Saw** 2023-07-21: Techniker Krankenkasse, EMA's medicines committee recommended the first biosimilar of natalizumab (Tyruko); reference product Tysabri. Buyer had 117 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-17-20-july-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2025-01-11.  
  **Happened** 2023-12-13, 145 days later: Techniker Krankenkasse, Open-House-Biologika-Rabattverträge 2023-33 - Natalizumab (Darreichungsform zur subkutanen Injektion). [ted:755367-2023](https://ted.europa.eu/en/notice/-/detail/755367-2023)
- **Saw** 2023-12-15: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, EMA's medicines committee recommended the first generic of pomalidomide (Pomalidomide Viatris); reference product Imnovid (previously Pomalidomide Celgene). Buyer had 203 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-11-14-december-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2025-06-07.  
  **Happened** 2024-09-20, 280 days later: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, Abschluss nicht exkl. Arzneimittel-Rabattvereinb. nach § 130a Abs. 8 SGB V im Wege eines Open-House-Modells zum Wirkstoff Pomalidomid (ATC-Code nach WHO: L04AX06). [ted:565568-2024](https://ted.europa.eu/en/notice/-/detail/565568-2024)
- **Saw** 2024-07-26: Hospilim VZW, EMA's medicines committee recommended the first generic of axitinib (Axitinib Accord); reference product Inlyta. Buyer had 6 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-july-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that already tenders drugs by substance (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2026-01-17.  
  **Happened** 2025-08-05, 375 days later: Hospilim VZW, Raamovereenkomst voor het leveren van bosutinib, axitinib, nilotinib en imatinib. [ted:512373-2025](https://ted.europa.eu/en/notice/-/detail/512373-2025)

Signals with no tender (false alarms): 2022-01-28 Servicio Murciano de Salud; 2023-07-21 Instituto Catalán de la Salud; 2024-03-22 VITAZ vzw.
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
