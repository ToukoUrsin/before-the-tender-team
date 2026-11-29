# PARTIAL: Netherlands: Court of Audit accountability audit names a system or building as outdated / to be replaced

**Idea.** The Algemene Rekenkamer publishes, every third Wednesday of May, one accountability report per ministry. When a report names an IT system, building or asset as outdated, to be replaced or as a standing deficiency (onvolkomenheid), the owner should tender the replacement.
**Rule.** If a Dutch Court of Audit accountability report names a system, building or asset of a ministry or agency as outdated, to be replaced or as a deficiency, that organisation publishes a tender, prior notice or market consultation naming that same object within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** Algemene Rekenkamer, Verantwoordingsonderzoek 2020-2025 (127 per-ministry reports, onvolkomenheden overview)

**Verdict: PARTIAL.** fails: enough signals (29 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.48 to 2.07) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.00 (95% interval 1.00 to 9.00) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-05-18: before 44% (7 of 16), after 23% (3 of 13))

| | |
|---|---|
| Signals | 36 in the file, 29 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 10 of 29 (95% interval 20% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 33%; n=27) |
| Baseline 2: matched organisations without the signal | 10% (44 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.00 (95% interval 0.48 to 2.07) |
| Lift over matched organisations | 3.00 (95% interval 1.00 to 9.00) |
| Lead time (signal to tender) | median 378.0 days; middle half 219.2 to 412.0; 90% at least 30 days ahead (n=10) |
| Real tenders in scope | 6534; caught 39 (0.6%); missed 6495 |
| Of those in Viran's dataset | 66 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 33 | 18% (6) | 0.3% (20 of 6534) | 0.74 |
| balanced | 730 | 29 | 34% (10) | 0.6% (39 of 6534) | 1.00 |
| wide | 1095 | 24 | 50% (12) | 0.8% (55 of 6534) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 29 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 20% to 53% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.48 to 2.07) over a baseline of 33%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.00 (95% interval 1.00 to 9.00) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 378.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-05-18: before 44% (7 of 16), after 23% (3 of 13)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-05-18: before 44% (7 of 16), after 23% (3 of 13). Does not hold.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-19: Ministerie van Defensie, Deficiency: ammunition management and storage | listed as onvolkomenheid in the accountability audit 2020 (RK-ONV-MUNITIE). [source](https://www.rekenkamer.nl/site/binaries/site-content/collections/documents/2021/05/19/resultaten-verantwoordingsonderzoek-2020-ministerie-van-defensie/X+Defensie+WR.pdf)  
  **Predicted** If a Dutch Court of Audit accountability report names a system, building or asset of a ministry or agency as outdated, to be replaced or as a deficiency, that organisation publishes a tender, prior notice or market consultation naming that same object within 730 days. Window closes 2023-05-19.  
  **Happened** 2021-12-01, 196 days later: Ministerie van Defensie, EA Industriële Aanhangwagens - 2021. [ted:613159-2021](https://ted.europa.eu/en/notice/-/detail/613159-2021)
- **Saw** 2021-05-19: Ministerie van Binnenlandse Zaken en Koninkrijksrelaties, Deficiency: security of IT components at SSC-ICT | listed as onvolkomenheid in the accountability audit 2020 (RK-ONV-SSC). [source](https://www.rekenkamer.nl/site/binaries/site-content/collections/documents/2021/05/19/resultaten-verantwoordingsonderzoek-2020-ministerie-van-binnenlandse-zaken-en-koninkrijksrelaties/VII+BZK+WR.pdf)  
  **Predicted** If a Dutch Court of Audit accountability report names a system, building or asset of a ministry or agency as outdated, to be replaced or as a deficiency, that organisation publishes a tender, prior notice or market consultation naming that same object within 730 days. Window closes 2023-05-19.  
  **Happened** 2022-07-05, 412 days later: Ministerie van Volksgezondheid, Welzijn en Sport dtv UBR|HIS, VWS EA Subsidieplatform-DUS-I. [ted:361889-2022](https://ted.europa.eu/en/notice/-/detail/361889-2022)
- **Saw** 2021-05-19: Ministerie van Infrastructuur en Waterstaat, Deficiency: lifecycle management of the IT landscape (IenW, Rijkswaterstaat) | listed as onvolkomenheid in the accountability audit 2020 (RK-ONV-LCM-IENW). [source](https://www.rekenkamer.nl/site/binaries/site-content/collections/documents/2021/05/19/resultaten-verantwoordingsonderzoek-2020-ministerie-van-infrastructuur-en-waterstaat/XII+IenW+WR.pdf)  
  **Predicted** If a Dutch Court of Audit accountability report names a system, building or asset of a ministry or agency as outdated, to be replaced or as a deficiency, that organisation publishes a tender, prior notice or market consultation naming that same object within 730 days. Window closes 2023-05-19.  
  **Happened** 2022-07-15, 422 days later: Rijkswaterstaat Centrale Informatievoorziening, Marktconsultatie - Marktconsultatie Vervanging ENC-software (Qarto1). [ted:384633-2022](https://ted.europa.eu/en/notice/-/detail/384633-2022)
- **Saw** 2023-05-17: Ministerie van Defensie, Deficiency: security of military sites | listed as onvolkomenheid in the accountability audit 2022 (RK-ONV-OBJBEV). [source](https://www.rekenkamer.nl/site/binaries/site-content/collections/documents/2023/05/17/resultaten-verantwoordingsonderzoek-2022-ministerie-van-defensie/X+Defensie+WR.pdf)  
  **Predicted** If a Dutch Court of Audit accountability report names a system, building or asset of a ministry or agency as outdated, to be replaced or as a deficiency, that organisation publishes a tender, prior notice or market consultation naming that same object within 730 days. Window closes 2025-05-16.  
  **Happened** 2024-05-29, 378 days later: Ministerie van Defensie, Beveiligingsproducten. [ted:316998-2024](https://ted.europa.eu/en/notice/-/detail/316998-2024)
- **Saw** 2024-05-15: Rijksvastgoedbedrijf, Renovation of all prisons (PI) by 2050; outdated DJI estate | In dit programma staat dat alle PI’s voor 2050 worden gerenoveerd. (RK-PI). [source](https://www.rekenkamer.nl/site/binaries/site-content/collections/documents/2024/05/15/resultaten-verantwoordingsonderzoek-2023-ministerie-van-justitie-en-veiligheid/VI+JenV+WR.pdf#page=32)  
  **Predicted** If a Dutch Court of Audit accountability report names a system, building or asset of a ministry or agency as outdated, to be replaced or as a deficiency, that organisation publishes a tender, prior notice or market consultation naming that same object within 730 days. Window closes 2026-05-15.  
  **Happened** 2024-05-17, 2 days later: Rijksvastgoedbedrijf, 15659 | Ontwerp Revitalisatie Penitentiaire Inrichting Krimpen. [ted:291651-2024](https://ted.europa.eu/en/notice/-/detail/291651-2024)

Signals with no tender (false alarms): 2021-05-19 Ministerie van Defensie (RK-GRIT); 2023-05-17 Ministerie van Defensie (RK-DBBS); 2024-05-15 Ministerie van Buitenlandse Zaken (RK-VBS).
Tenders with no signal (misses): [ted:824805-2026](https://ted.europa.eu/en/notice/-/detail/824805-2026) 2026-11-27; [ted:825022-2026](https://ted.europa.eu/en/notice/-/detail/825022-2026) 2026-11-27; [ted:825541-2026](https://ted.europa.eu/en/notice/-/detail/825541-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
