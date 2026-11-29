# PARTIAL: Drug exclusivity ends: established German insurers tender the substance

**Idea.** When the EU medicines agency recommends the first generic or biosimilar copy of a drug, the German statutory health insurers publish discount-contract calls naming that substance.
**Rule.** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EMA: monthly CHMP meeting highlights (positive opinions for generic and biosimilar medicines) and EMA's medicines data table (first generic/biosimilar per active substance)

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.24 (95% interval 1.03 to 1.50) over a baseline of 32%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 880 in the file, 394 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 157 of 394 (95% interval 35% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 40%; n=394) |
| Baseline 2: matched organisations without the signal | 32% (45 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.97 (95% interval 1.56 to 2.48) |
| Lift over matched organisations | 1.24 (95% interval 1.03 to 1.50) |
| Lead time (signal to tender) | median 231.0 days; middle half 129.0 to 353.0; 100% at least 30 days ahead (n=157) |
| Real tenders in scope | 4163; caught 202 (4.9%); missed 3961 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how many earlier by-substance calls the insurer must have (1.0 = 20 or more, 0.5 = 10 or more, 0 = 3 or more)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 326 | 44% (145) | 4.9% (202 of 4163) | 1.97 |
| balanced | 0.5 | 394 | 40% (157) | 4.9% (202 of 4163) | 1.97 |
| wide | 0.0 | 674 | 28% (191) | 5.2% (216 of 4163) | 1.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 394 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 35% to 45% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.97 (95% interval 1.56 to 2.48) over a baseline of 20%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.24 (95% interval 1.03 to 1.50) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 231.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-23: before 42% (115 of 277), after 36% (42 of 117)

## Leakage
- Signals with any linked tender: 208. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-23: before 42% (115 of 277), after 36% (42 of 117). Holds.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-21: AOK Sachsen-Anhalt, EMA's medicines committee recommended the first biosimilar of tocilizumab (Tyenne); reference product RoActemra. Buyer had 125 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-17-20-july-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-01-11.  
  **Happened** 2023-11-27, 129 days later: AOK Sachsen - Anhalt, Arzneimittel mit dem Wirkstoff Tocilizumab (ATC: L04AC07 - zur subkutanen Anwendung). [ted:719406-2023](https://ted.europa.eu/en/notice/-/detail/719406-2023)
- **Saw** 2023-07-21: Techniker Krankenkasse, EMA's medicines committee recommended the first biosimilar of tocilizumab (Tyenne); reference product RoActemra. Buyer had 117 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-17-20-july-2023)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-01-11.  
  **Happened** 2023-10-06, 77 days later: Techniker Krankenkasse, OH-Biologika-2023-29 - Tocilizumab. [ted:602959-2023](https://ted.europa.eu/en/notice/-/detail/602959-2023)
- **Saw** 2024-01-26: AOK Niedersachsen. Die Gesundheitskasse., EMA's medicines committee recommended the first generic of paliperidone (Niapelf); reference product Byannli (previously Paliperidone Janssen-Cilag International). Buyer had 107 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-january-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-07-19.  
  **Happened** 2024-09-13, 231 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Paliperidon – nur Depot-Injektionssuspensionen zur Drei-Monats-Dosierung (ATC-Code: N05AX13).. [ted:550349-2024](https://ted.europa.eu/en/notice/-/detail/550349-2024)
- **Saw** 2024-02-23: AOK Niedersachsen. Die Gesundheitskasse., EMA's medicines committee recommended the first generic of apremilast (Apremilast Accord); reference product Otezla. Buyer had 111 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-19-22-february-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-08-16.  
  **Happened** 2025-05-06, 438 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Apremilast (ATC-Code: L04AA32).. [ted:289382-2025](https://ted.europa.eu/en/notice/-/detail/289382-2025)
- **Saw** 2024-06-28: DAK-Gesundheit, EMA's medicines committee recommended the first generic of nilotinib (Nilotinib Accord); reference product Tasigna. Buyer had 223 earlier single-substance drug calls.. [source](https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-24-27-june-2024)  
  **Predicted** If the EMA recommends the first generic or biosimilar of an active substance, expect a call naming that substance within 540 days from each German statutory health insurer that already tenders drugs by substance. Window closes 2025-12-20.  
  **Happened** 2025-06-16, 353 days later: DAK-Gesundheit, Abschluss einer nicht-exklusiven Rabattvereinbarung nach § 130a Abs. 8 SGB V zum Wirkstoff Nilotinib (ausgenommen als DISP in Apfelmus) f. d. Z. 01.8.25 - 31.7.27 (zzgl. Verlängerungsoption 1x12 Mon.). [ted:384920-2025](https://ted.europa.eu/en/notice/-/detail/384920-2025)

Signals with no tender (false alarms): 2022-01-28 GWQ ServicePlus AG; 2023-03-31 BKK exklusiv; 2024-02-23 Pronova BKK.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827444-2026](https://ted.europa.eu/en/notice/-/detail/827444-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
