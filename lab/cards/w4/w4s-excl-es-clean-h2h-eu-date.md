# PARTIAL: Spain head to head: EU opinion date of the first copy (clean list, corrected buyers, same pairs as the market-date twin)

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have a Spanish first-copy market date).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly CHMP meeting highlights (positive opinions for generic and biosimilar medicines)

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 8.6% to 18% (lower end must reach 10%))

| | |
|---|---|
| Signals | 191 in the file, 191 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 24 of 191 (95% interval 8.6% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.3% (organisation level; after the signal: 13%; n=191) |
| Baseline 2: matched organisations without the signal | 0.8% (46 control organisations) |
| Same organisations, same length of time just before the signal | 0.6% |
| Lift over random days | 3.57 (95% interval 1.57 to 8.14) |
| Lift over matched organisations | 11.67 (95% interval 2.89 to 47.08) |
| Lead time (signal to tender) | median 358.5 days; middle half 276.0 to 442.2; 100% at least 30 days ahead (n=24) |
| Real tenders in scope | 1101; caught 22 (2.0%); missed 1079 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 191 | 6.3% (12) | 1.1% (12 of 1101) | 1.28 |
| balanced | 540 | 191 | 13% (24) | 2.0% (22 of 1101) | 3.57 |
| wide | 730 | 191 | 20% (38) | 3.5% (39 of 1101) | 7.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 191 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.6% to 18% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.57 (95% interval 1.57 to 8.14) over a baseline of 3.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.67 (95% interval 2.89 to 47.08) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 358.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-15: before 12% (18 of 149), after 14% (6 of 42)

## Leakage
- Signals with any linked tender: 48. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-15: before 12% (18 of 149), after 14% (6 of 42). Holds.

## Organisations
- 24 organisations in the signals, 24 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-16: HOSPITAL CLINICO SAN CARLOS DE MADRID, EMA's medicines committee recommended the first generic of teriflunomide (Teriflunomide Viatris (previously Teriflunomide Mylan)); highlights page published 2022-09-16. Buyer had 14 earlier drug calls naming a substance in the title.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-12-15-september-2022)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have a Spanish first-copy market date). Window closes 2024-03-09.  
  **Happened** 2023-12-01, 441 days later: HOSPITAL CLINICO SAN CARLOS DE MADRID, Suministro de  TERIFLUNOMIDA 14 MG COMPRIMIDOS con destino al Servic. de Farm. del HCSC de Madrid. [ted:729825-2023](https://ted.europa.eu/en/notice/-/detail/729825-2023)
- **Saw** 2023-02-24: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, EMA's medicines committee recommended the first biosimilar of eculizumab (Bekemv); highlights page published 2023-02-24. Buyer had 43 earlier drug calls naming a substance in the title.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-20-23-february-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have a Spanish first-copy market date). Window closes 2024-08-17.  
  **Happened** 2023-08-30, 187 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Eculizumab (DOE). [ted:524608-2023](https://ted.europa.eu/en/notice/-/detail/524608-2023)
- **Saw** 2023-11-10: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, EMA's medicines committee recommended the first biosimilar of ustekinumab (Uzpruvo); highlights page published 2023-11-10. Buyer had 53 earlier drug calls naming a substance in the title.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-6-9-november-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have a Spanish first-copy market date). Window closes 2025-05-03.  
  **Happened** 2024-10-16, 341 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Ustekinumab (DOE). [ted:627256-2024](https://ted.europa.eu/en/notice/-/detail/627256-2024)
- **Saw** 2023-11-10: Consorci de Salut i d'Atenció Social de Catalunya, EMA's medicines committee recommended the first biosimilar of ustekinumab (Uzpruvo); highlights page published 2023-11-10. Buyer had 15 earlier drug calls naming a substance in the title.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-6-9-november-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have a Spanish first-copy market date). Window closes 2025-05-03.  
  **Happened** 2024-07-31, 264 days later: Consorci de Salut i d'Atenció Social de Catalunya, SDA CSC-ICS 1/24. [ted:458780-2024](https://ted.europa.eu/en/notice/-/detail/458780-2024)
- **Saw** 2024-07-26: Servicio de Salud - Servicios Centrales, EMA's medicines committee recommended the first generic of axitinib (Axitinib Accord); highlights page published 2024-07-26. Buyer had 5 earlier drug calls naming a substance in the title.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-july-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have a Spanish first-copy market date). Window closes 2026-01-17.  
  **Happened** 2025-12-16, 508 days later: Servicio de Salud - Servicios Centrales, d_sanitaria_varios medicamentos. [ted:833496-2025](https://ted.europa.eu/en/notice/-/detail/833496-2025)

Signals with no tender (false alarms): 2021-10-15 Consorci de Salut i d'Atenció Social de Catalunya; 2023-03-31 Institut Català de la Salut; 2023-12-15 Servicio Madrileño de Salud - Hospital Universitario La Paz.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [ted:787356-2026](https://ted.europa.eu/en/notice/-/detail/787356-2026) 2026-11-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
