# PARTIAL: Drug protection ends in Germany: a public list names the substance, insurers tender it

**Idea.** A public list names the substances whose patent or protection certificate ends in Germany next year; the statutory health insurers then publish discount-contract calls naming the substance.
**Rule.** If a public list of German patent ends names an active substance, expect a call naming that substance within 540 days of the list from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Public lists of patent and protection-certificate ends in Germany (InPharmation yearly table; Insight Health press release)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 9.1% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.64 (95% interval 1.05 to 2.58) over a baseline of 7.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.07 (95% interval 0.72 to 1.59) over a baseline of 11%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-02-03: before 43% (24 of 56), after 6.6% (21 of 319))

| | |
|---|---|
| Signals | 645 in the file, 375 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 45 of 375 (95% interval 9.1% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.2% (organisation level; after the signal: 12%; n=375) |
| Baseline 2: matched organisations without the signal | 11% (35 control organisations) |
| Same organisations, same length of time just before the signal | 9.1% |
| Lift over random days | 1.64 (95% interval 1.05 to 2.58) |
| Lift over matched organisations | 1.07 (95% interval 0.72 to 1.59) |
| Lead time (signal to tender) | median 166.0 days; middle half 137.0 to 205.0; 93% at least 30 days ahead (n=45) |
| Real tenders in scope | 4153; caught 76 (1.8%); missed 4077 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 645 | 6.2% (40) | 1.1% (44 of 4153) | 1.58 |
| balanced | 365 | 375 | 12% (45) | 1.8% (76 of 4153) | 1.64 |
| wide | 540 | 375 | 17% (63) | 2.4% (98 of 4153) | 1.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 375 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.1% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.64 (95% interval 1.05 to 2.58) over a baseline of 7.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.07 (95% interval 0.72 to 1.59) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 166.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-02-03: before 43% (24 of 56), after 6.6% (21 of 319)

## Leakage
- Signals with any linked tender: 110. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (6.7%). Signals dated by an archive copy or an estimate: 589. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-02-03: before 43% (24 of 56), after 6.6% (21 of 319). Does not hold.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-03: AOK Bayern - Die Gesundheitskasse, A press release on the 2022 patent ends in Germany (Insight Health, 3 Feb 2022) names sitagliptin among the substances that lose basic patent protection in 2022. Insurer had 41 earlier single-substance drug calls.. [source](https://www.presseportal.de/pm/59267/5137388)  
  **Predicted** If a public list of German patent ends names an active substance, expect a call naming that substance within 540 days of the list from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2023-02-03.  
  **Happened** 2022-07-19, 166 days later: AOK Bayern - Die Gesundheitskasse, Open house Arzneimittelrabattverträge Sitagliptin, ATC-Code A10BH01. [ted:391415-2022](https://ted.europa.eu/en/notice/-/detail/391415-2022)
- **Saw** 2022-02-03: AOK Niedersachsen. Die Gesundheitskasse., A press release on the 2022 patent ends in Germany (Insight Health, 3 Feb 2022) names beclometasone/formoterol among the substances that lose basic patent protection in 2022. Insurer had 25 earlier single-substance drug calls.. [source](https://www.presseportal.de/pm/59267/5137388)  
  **Predicted** If a public list of German patent ends names an active substance, expect a call naming that substance within 540 days of the list from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2023-02-03.  
  **Happened** 2022-06-20, 137 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit der Wirkstoffkombination aus Glycopyrroniumbromid, Formoterol und Beclometason (ATC-Code: R03AL09). [ted:329473-2022](https://ted.europa.eu/en/notice/-/detail/329473-2022)
- **Saw** 2024-12-15: AOK Niedersachsen. Die Gesundheitskasse., A public table of the 2026 protection ends in Germany (InPharmation, page says "Update Dez. 2023") names nilotinib; stated end: 07-2026. Insurer had 156 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** If a public list of German patent ends names an active substance, expect a call naming that substance within 540 days of the list from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-12-15.  
  **Happened** 2025-07-08, 205 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Nilotinib (ATC-Code: L01EA03).. [ted:441260-2025](https://ted.europa.eu/en/notice/-/detail/441260-2025)
- **Saw** 2024-12-15: AOK Bayern - Die Gesundheitskasse, A public table of the 2026 protection ends in Germany (InPharmation, page says "Update Dez. 2023") names nilotinib; stated end: 07-2026. Insurer had 214 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** If a public list of German patent ends names an active substance, expect a call naming that substance within 540 days of the list from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-12-15.  
  **Happened** 2025-01-22, 38 days later: AOK Bayern - Die Gesundheitskasse, Open house Arzneimittelrabattverträge Nilotinib, ATC L01EA03 (ausgeschlossen Nilotinib dispergiert in Apfelmus, es sei denn, der Hersteller genießt hierfür Patentschutz). [ted:44907-2025](https://ted.europa.eu/en/notice/-/detail/44907-2025)
- **Saw** 2024-12-15: GWQ ServicePlus AG, A public table of the 2026 protection ends in Germany (InPharmation, page says "Update Dez. 2023") names apixaban; stated end: 20 May 2026. Insurer had 204 earlier single-substance drug calls.. [source](http://web.archive.org/web/20241215194434/https://inpharmation.de/)  
  **Predicted** If a public list of German patent ends names an active substance, expect a call naming that substance within 540 days of the list from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-12-15.  
  **Happened** 2025-08-19, 247 days later: GWQ ServicePlus AG, Abschluss nicht-exklusiver Rabattvereinbarung nach § 130a Abs. 8 SGB V zu Wirkstoffen (Arzneimitteln) - VV 86. [ted:541953-2025](https://ted.europa.eu/en/notice/-/detail/541953-2025)

Signals with no tender (false alarms): 2024-12-15 Techniker Krankenkasse; 2024-12-15 AOK Rheinland-Pfalz/Saarland - Die Gesundheitskasse; 2024-12-15 Pronova BKK.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827444-2026](https://ted.europa.eu/en/notice/-/detail/827444-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
