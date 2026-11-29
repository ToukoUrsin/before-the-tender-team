# PROVEN: Drug exclusivity ends: buyers that currently tender drugs by substance tender this one

**Idea.** When the EU medicines agency recommends the first generic or biosimilar copy of a drug, the buyers that already run single-substance drug tenders publish a call naming that substance.
**Rule.** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that tenders drugs by substance and published a drug call in the last 365 days (German insurers and buyers in the EU-15 and EFTA countries).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly CHMP meeting highlights (positive opinions for generic and biosimilar medicines) and EMA's medicines data table (first generic/biosimilar per active substance)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5849 in the file, 1867 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 269 of 1867 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.7% (organisation level; after the signal: 14%; n=1867) |
| Baseline 2: matched organisations without the signal | 9.2% (472 control organisations) |
| Same organisations, same length of time just before the signal | 7.4% |
| Lift over random days | 2.15 (95% interval 1.76 to 2.63) |
| Lift over matched organisations | 1.57 (95% interval 1.31 to 1.88) |
| Lead time (signal to tender) | median 291.0 days; middle half 152.0 to 376.0; 99% at least 30 days ahead (n=269) |
| Real tenders in scope | 26148; caught 309 (1.2%); missed 25839 |
| Of those in Viran's dataset | 40 in scope, 0 caught |

## What to tune: which buyers we alert on
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["de-insurer"] | 494 | 37% (185) | 0.8% (216 of 26148) | 1.86 |
| balanced | ["de-insurer", "eu15-efta"] | 1867 | 14% (269) | 1.2% (309 of 26148) | 2.15 |
| wide | ["de-insurer", "eu15-efta", "eu-2004-plus"] | 4265 | 13% (546) | 2.6% (685 of 26148) | 1.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1867 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 13% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.15 (95% interval 1.76 to 2.63) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.57 (95% interval 1.31 to 1.88) over a baseline of 9.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 291.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-22: before 16% (211 of 1328), after 11% (58 of 539)

## Leakage
- Signals with any linked tender: 591. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-22: before 16% (211 of 1328), after 11% (58 of 539). Holds.

## Organisations
- 279 organisations in the signals, 279 found as buyers in the corpus (76 exact name, 0 by name inside name, 0 by key words, 203 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-25: AOK Bremen/Bremerhaven, EMA's medicines committee recommended the first generic of dimethyl fumarate (Dimethyl fumarate Neuraxpharm); reference product Tecfidera. Buyer had 5 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-21-24-february-2022)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that tenders drugs by substance and published a drug call in the last 365 days (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2023-08-19.  
  **Happened** 2022-05-13, 77 days later: AOK Bremen/Bremerhaven, Diverse Open-House-Verträge. [ted:253407-2022](https://ted.europa.eu/en/notice/-/detail/253407-2022)
- **Saw** 2022-04-22: AOK Bayern - Die Gesundheitskasse, EMA's medicines committee recommended the first generic of pirfenidone (Pirfenidone axunio); reference product Esbriet. Buyer had 59 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-19-22-april-2022)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that tenders drugs by substance and published a drug call in the last 365 days (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2023-10-14.  
  **Happened** 2022-09-21, 152 days later: AOK Bayern - Die Gesundheitskasse, Open house Arzneimittelrabattverträge Pirfenidon, ATC L04AX05. [ted:514520-2022](https://ted.europa.eu/en/notice/-/detail/514520-2022)
- **Saw** 2022-09-16: Consorci de Salut i d'Atenció Social de Catalunya, EMA's medicines committee recommended the first generic of teriflunomide (Teriflunomide Viatris); reference product Aubagio. Buyer had 6 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-12-15-september-2022)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that tenders drugs by substance and published a drug call in the last 365 days (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2024-03-09.  
  **Happened** 2023-09-27, 376 days later: Consorci de Salut i d'Atenció Social de Catalunya, Acuerdo Marco del Suministro del Medicamento TERIFLUNOMIDA 7 y 14 MG COMPRIMIDO del Consorci de Salut i d’Atenció Social de Catalunya. [ted:582635-2023](https://ted.europa.eu/en/notice/-/detail/582635-2023)
- **Saw** 2024-07-26: AOK Niedersachsen. Die Gesundheitskasse., EMA's medicines committee recommended the first generic of axitinib (Axitinib Accord); reference product Inlyta. Buyer had 133 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-july-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that tenders drugs by substance and published a drug call in the last 365 days (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2026-01-17.  
  **Happened** 2025-05-13, 291 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Axitinib (ATC-Code: L01EK01).. [ted:307311-2025](https://ted.europa.eu/en/notice/-/detail/307311-2025)
- **Saw** 2024-07-26: AOK Bremen/Bremerhaven, EMA's medicines committee recommended the first generic of axitinib (Axitinib Accord); reference product Inlyta. Buyer had 5 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-july-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each buyer that tenders drugs by substance and published a drug call in the last 365 days (German insurers and buyers in the EU-15 and EFTA countries). Window closes 2026-01-17.  
  **Happened** 2025-11-03, 465 days later: AOK Baden-Württemberg, Abschluss von Rabattverträgen gemäß § 130a Abs. 8 SGB V für Arzneimittel im generischen Markt. [ted:724892-2025](https://ted.europa.eu/en/notice/-/detail/724892-2025)

Signals with no tender (false alarms): 2022-01-28 Servicio Murciano de Salud; 2023-07-21 Onze Lieve Vrouw Van Troost v.z.w.; 2024-03-22 BIG direkt gesund.
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
