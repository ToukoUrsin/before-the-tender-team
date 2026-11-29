# PROVEN: Drug exclusivity ends: first-ever call for the substance from buyers that tender by substance

**Idea.** When the EU medicines agency recommends the first generic or biosimilar copy of a drug, the buyers that already run single-substance drug tenders publish a call naming that substance.
**Rule.** If the EMA recommends the first generic or biosimilar of an active substance, expect the first call naming that substance within 540 days from each active by-substance buyer that has never named it before (German insurers and buyers in the EU-15 and EFTA countries).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly CHMP meeting highlights (positive opinions for generic and biosimilar medicines) and EMA's medicines data table (first generic/biosimilar per active substance)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5305 in the file, 1755 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 208 of 1755 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.6% (organisation level; after the signal: 12%; n=1755) |
| Baseline 2: matched organisations without the signal | 7.6% (472 control organisations) |
| Same organisations, same length of time just before the signal | 2.6% |
| Lift over random days | 3.30 (95% interval 2.51 to 4.33) |
| Lift over matched organisations | 1.55 (95% interval 1.26 to 1.91) |
| Lead time (signal to tender) | median 299.5 days; middle half 171.8 to 400.0; 100% at least 30 days ahead (n=208) |
| Real tenders in scope | 26148; caught 220 (0.8%); missed 25928 |
| Of those in Viran's dataset | 40 in scope, 0 caught |

## What to tune: which buyers we alert on
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["de-insurer"] | 402 | 32% (129) | 0.5% (132 of 26148) | 2.82 |
| balanced | ["de-insurer", "eu15-efta"] | 1755 | 12% (208) | 0.8% (220 of 26148) | 3.30 |
| wide | ["de-insurer", "eu15-efta", "eu-2004-plus"] | 3854 | 8.6% (333) | 1.6% (428 of 26148) | 2.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1755 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 13% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.30 (95% interval 2.51 to 4.33) over a baseline of 3.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.55 (95% interval 1.26 to 1.91) over a baseline of 7.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 299.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-22: before 13% (162 of 1239), after 8.9% (46 of 516)

## Leakage
- Signals with any linked tender: 350. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-22: before 13% (162 of 1239), after 8.9% (46 of 516). Holds.

## Organisations
- 279 organisations in the signals, 279 found as buyers in the corpus (76 exact name, 0 by name inside name, 0 by key words, 203 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-24: AOK Bremen/Bremerhaven, EMA's medicines committee recommended the first biosimilar of eculizumab (Bekemv); reference product Soliris. Buyer had 5 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-20-23-february-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect the first call naming that substance within 540 days from each active by-substance buyer that has never named it before (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2024-08-17.  
  **Happened** 2023-08-11, 168 days later: AOK Bremen/Bremerhaven, Diverse Open-House-Verträge 2023. [ted:491786-2023](https://ted.europa.eu/en/notice/-/detail/491786-2023)
- **Saw** 2023-07-21: AOK Rheinland-Pfalz/Saarland - Die Gesundheitskasse, EMA's medicines committee recommended the first biosimilar of tocilizumab (Tyenne); reference product RoActemra. Buyer had 147 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-17-20-july-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect the first call naming that substance within 540 days from each active by-substance buyer that has never named it before (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2025-01-11.  
  **Happened** 2023-10-10, 81 days later: AOK Rheinland-Pfalz/Saarland - Die Gesundheitskasse, Abschluss nicht exklusiver Rabattverträge gemäß §§ 130a Abs. 8/130c Abs. 1 SGB V zu Arzneimitteln mit dem Wirkstoff Tocilizumab (L04AC07) im Rahmen eines sogenannten Open-House-Modells.. [ted:609553-2023](https://ted.europa.eu/en/notice/-/detail/609553-2023)
- **Saw** 2023-12-15: EMMAUS VZW, EMA's medicines committee recommended the first generic of pomalidomide (Pomalidomide Viatris); reference product Imnovid (previously Pomalidomide Celgene). Buyer had 10 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-11-14-december-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect the first call naming that substance within 540 days from each active by-substance buyer that has never named it before (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2025-06-07.  
  **Happened** 2025-01-17, 399 days later: EMMAUS VZW, Diverse geneesmiddelen oncologie PO voor Helixziekenhuizen. [ted:33255-2025](https://ted.europa.eu/en/notice/-/detail/33255-2025)
- **Saw** 2024-07-26: AOK Bremen/Bremerhaven, EMA's medicines committee recommended the first generic of axitinib (Axitinib Accord); reference product Inlyta. Buyer had 5 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-july-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect the first call naming that substance within 540 days from each active by-substance buyer that has never named it before (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2026-01-17.  
  **Happened** 2025-11-03, 465 days later: AOK Baden-Württemberg, Abschluss von Rabattverträgen gemäß § 130a Abs. 8 SGB V für Arzneimittel im generischen Markt. [ted:724892-2025](https://ted.europa.eu/en/notice/-/detail/724892-2025)
- **Saw** 2024-10-18: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, EMA's medicines committee recommended the first generic of eltrombopag (Eltrombopag Viatris); reference product Revolade. Buyer had 251 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-14-17-october-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect the first call naming that substance within 540 days from each active by-substance buyer that has never named it before (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2026-04-11.  
  **Happened** 2025-08-13, 299 days later: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, Abschluss nicht exkl. Arzneimittel-Rabattvereinb. nach § 130a Abs. 8 SGB V im Wege eines Open-House-Modells zum Wirkstoff Eltrombopag (ATC-Code nach WHO: B02BX05). [ted:529414-2025](https://ted.europa.eu/en/notice/-/detail/529414-2025)

Signals with no tender (false alarms): 2022-01-28 Servicio Murciano de Salud; 2023-07-21 Algemeen Ziekenhuis Jan Palfijn Gent AV; 2024-03-22 AZ Delta vzw.
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
