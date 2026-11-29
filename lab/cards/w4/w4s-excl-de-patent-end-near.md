# PARTIAL: Drug protection ends in Germany: 120 days before the listed end date, insurers tender the substance

**Idea.** The yearly public table gives a day for the end of protection; the insurers publish their call for the substance around that day, not when the list comes out.
**Rule.** From 120 days before the stated end of protection of a listed substance, expect a call naming that substance within 365 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Public lists of patent and protection-certificate ends in Germany (InPharmation yearly table; Insight Health press release)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 6.2% to 22% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 17.00 (95% interval 1.00 to 288.75) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.81 (95% interval 0.62 to 5.30) over a baseline of 6.3%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-10-24: before 17% (8 of 47), after 0% (0 of 20))

| | |
|---|---|
| Signals | 227 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 8 of 67 (95% interval 6.2% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 12%; n=67) |
| Baseline 2: matched organisations without the signal | 6.3% (13 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 17.00 (95% interval 1.00 to 288.75) |
| Lift over matched organisations | 1.81 (95% interval 0.62 to 5.30) |
| Lead time (signal to tender) | median 268.0 days; middle half 265.2 to 305.0; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 1187; caught 44 (3.7%); missed 1143 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait from 120 days before the stated end
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 207 | 6.8% (14) | 1.4% (17 of 1187) | 2.32 |
| balanced | 365 | 67 | 12% (8) | 3.7% (44 of 1187) | 17.00 |
| wide | 540 | 0 | n/a (0) | 3.8% (45 of 1187) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 6.2% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 17.00 (95% interval 1.00 to 288.75) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.81 (95% interval 0.62 to 5.30) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 268.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-10-24: before 17% (8 of 47), after 0% (0 of 20)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 227. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-24: before 17% (8 of 47), after 0% (0 of 20). Does not hold.

## Organisations
- 10 organisations in the signals, 10 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-10-24: AOK Sachsen-Anhalt, 120 days before the stated end of protection in Germany for brivaracetam (21 Feb 2026) on a public table (InPharmation, in the Internet Archive since 15 Dec 2024). Insurer had 244 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** From 120 days before the stated end of protection of a listed substance, expect a call naming that substance within 365 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-10-24.  
  **Happened** 2026-07-17, 266 days later: AOK Sachsen - Anhalt, Arzneimittel mit dem Wirkstoff Brivaracetam (ATC: N03AX23). [ted:497724-2026](https://ted.europa.eu/en/notice/-/detail/497724-2026)
- **Saw** 2025-10-24: AOK Bayern - Die Gesundheitskasse, 120 days before the stated end of protection in Germany for brivaracetam (21 Feb 2026) on a public table (InPharmation, in the Internet Archive since 15 Dec 2024). Insurer had 270 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** From 120 days before the stated end of protection of a listed substance, expect a call naming that substance within 365 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-10-24.  
  **Happened** 2026-07-14, 263 days later: AOK Bayern - Die Gesundheitskasse, Open house Arzneimittelrabattverträge Brivaracetam, ATC N03AX23. [ted:486161-2026](https://ted.europa.eu/en/notice/-/detail/486161-2026)
- **Saw** 2025-10-24: AOK Niedersachsen. Die Gesundheitskasse., 120 days before the stated end of protection in Germany for brivaracetam (21 Feb 2026) on a public table (InPharmation, in the Internet Archive since 15 Dec 2024). Insurer had 200 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** From 120 days before the stated end of protection of a listed substance, expect a call naming that substance within 365 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-10-24.  
  **Happened** 2026-08-20, 300 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Brivaracetam (ATC-Code: N03AX23).. [ted:577713-2026](https://ted.europa.eu/en/notice/-/detail/577713-2026)
- **Saw** 2025-10-24: GWQ ServicePlus AG, 120 days before the stated end of protection in Germany for brivaracetam (21 Feb 2026) on a public table (InPharmation, in the Internet Archive since 15 Dec 2024). Insurer had 213 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** From 120 days before the stated end of protection of a listed substance, expect a call naming that substance within 365 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-10-24.  
  **Happened** 2026-06-02, 221 days later: GWQ ServicePlus AG, Abschluss nicht-exklusiver Rabattvereinbarungen nach § 130 a Abs. 8 SGB V ab dem 01.07.2026. [ted:376095-2026](https://ted.europa.eu/en/notice/-/detail/376095-2026)
- **Saw** 2025-10-24: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, 120 days before the stated end of protection in Germany for brivaracetam (21 Feb 2026) on a public table (InPharmation, in the Internet Archive since 15 Dec 2024). Insurer had 330 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** From 120 days before the stated end of protection of a listed substance, expect a call naming that substance within 365 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-10-24.  
  **Happened** 2026-09-09, 320 days later: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, Abschluss nicht exkl. Arzneimittel-Rabattvereinb. nach § 130a Abs. 8 SGB V im Wege eines Open-House-Modells zum Wirkstoff Brivaracetam (ATC-Code nach WHO: N03AX23). [ted:621262-2026](https://ted.europa.eu/en/notice/-/detail/621262-2026)

Signals with no tender (false alarms): 2025-09-16 Techniker Krankenkasse; 2025-10-05 AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen; 2025-10-24 spectrumK GmbH.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827444-2026](https://ted.europa.eu/en/notice/-/detail/827444-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
