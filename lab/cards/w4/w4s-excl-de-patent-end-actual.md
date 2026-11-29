# PARTIAL: Timing study: 120 days before a generic or biosimilar becomes available in Germany, insurers tender the substance

**Idea.** Upper bound for an end-of-protection signal: the day the first generic or biosimilar became available in Germany, as written down afterwards by a regional physicians association.
**Rule.** From 120 days before a generic or biosimilar becomes available in Germany, expect a call naming that substance within 180 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** KV Nordrhein overview of patent ends (availability dates of generics and biosimilars)

**Verdict: PARTIAL.** fails: signal dates are public dates (115 of 115 dates are estimates and the file does not say how late the real public day can be (limit 10%))

| | |
|---|---|
| Signals | 115 in the file, 115 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 68 of 115 (95% interval 50% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.7% (organisation level; after the signal: 59%; n=115) |
| Baseline 2: matched organisations without the signal | 30% (29 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 6.52 (95% interval 3.59 to 11.84) |
| Lift over matched organisations | 1.97 (95% interval 1.44 to 2.71) |
| Lead time (signal to tender) | median 84.5 days; middle half 69.8 to 114.0; 98% at least 30 days ahead (n=68) |
| Real tenders in scope | 2010; caught 78 (3.9%); missed 1932 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait from 120 days before availability
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 115 | 48% (55) | 3.2% (64 of 2010) | 7.01 |
| balanced | 180 | 115 | 59% (68) | 3.9% (78 of 2010) | 6.52 |
| wide | 365 | 85 | 76% (65) | 5.7% (115 of 2010) | 4.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 115 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 50% to 68% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.52 (95% interval 3.59 to 11.84) over a baseline of 8.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.97 (95% interval 1.44 to 2.71) over a baseline of 30%; need 1.5 with the lower end above 1.2
- FAIL **signal dates are public dates**: 115 of 115 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-17: before 54% (46 of 85), after 73% (22 of 30)

## Leakage
- Signals with any linked tender: 93. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 115. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-17: before 54% (46 of 85), after 73% (22 of 30). Holds.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-15: AOK Niedersachsen. Die Gesundheitskasse., 120 days before generic or biosimilar ticagrelor became available in Germany (2025-06-15; date written down after the fact). Insurer had 164 earlier single-substance drug calls.. [source](https://www.kvno.de/praxis/beratung/pharmakotherapieberatung/arzneimittel/patentablaeufe-arzneimittel)  
  **Predicted** From 120 days before a generic or biosimilar becomes available in Germany, expect a call naming that substance within 180 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-08-14.  
  **Happened** 2025-04-09, 53 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Ticagrelor (ATC-Code B01AC24).. [ted:230059-2025](https://ted.europa.eu/en/notice/-/detail/230059-2025)
- **Saw** 2025-03-03: GWQ ServicePlus AG, 120 days before generic or biosimilar axitinib became available in Germany (2025-07-01; date written down after the fact). Insurer had 207 earlier single-substance drug calls.. [source](https://www.kvno.de/praxis/beratung/pharmakotherapieberatung/arzneimittel/patentablaeufe-arzneimittel)  
  **Predicted** From 120 days before a generic or biosimilar becomes available in Germany, expect a call naming that substance within 180 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-08-30.  
  **Happened** 2025-05-26, 84 days later: GWQ ServicePlus AG, Abschluss nicht-exklusiver Rabattvereinbarungen nach § 130 a Abs. 8 SGB V ab dem 01.07.2025. [ted:337475-2025](https://ted.europa.eu/en/notice/-/detail/337475-2025)
- **Saw** 2025-05-18: Techniker Krankenkasse, 120 days before generic or biosimilar omalizumab became available in Germany (2025-09-15; date written down after the fact). Insurer had 198 earlier single-substance drug calls.. [source](https://www.kvno.de/praxis/beratung/pharmakotherapieberatung/arzneimittel/patentablaeufe-arzneimittel)  
  **Predicted** From 120 days before a generic or biosimilar becomes available in Germany, expect a call naming that substance within 180 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-11-14.  
  **Happened** 2025-09-30, 135 days later: Techniker Krankenkasse, Open-House-Biologika-Rabattverträge 2025-29 - Omalizumab. [ted:639571-2025](https://ted.europa.eu/en/notice/-/detail/639571-2025)
- **Saw** 2025-12-16: AOK Niedersachsen. Die Gesundheitskasse., 120 days before generic or biosimilar nintedanib became available in Germany (2026-04-15; date written down after the fact). Insurer had 207 earlier single-substance drug calls.. [source](https://www.kvno.de/praxis/beratung/pharmakotherapieberatung/arzneimittel/patentablaeufe-arzneimittel)  
  **Predicted** From 120 days before a generic or biosimilar becomes available in Germany, expect a call naming that substance within 180 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-06-14.  
  **Happened** 2026-02-23, 69 days later: AOK Niedersachsen. Die Gesundheitskasse., Abschluss eines nicht exklusiven Rabattvertrages nach § 130a Abs. 8 SGB V zu Arzneimitteln mit dem Wirkstoff Nintedanib (ATC-Code: L01EX09).. [ted:126159-2026](https://ted.europa.eu/en/notice/-/detail/126159-2026)
- **Saw** 2026-05-18: AOK Bremen/Bremerhaven, 120 days before generic or biosimilar brivaracetam became available in Germany (2026-09-15; date written down after the fact). Insurer had 6 earlier single-substance drug calls.. [source](https://www.kvno.de/praxis/beratung/pharmakotherapieberatung/arzneimittel/patentablaeufe-arzneimittel)  
  **Predicted** From 120 days before a generic or biosimilar becomes available in Germany, expect a call naming that substance within 180 days from each German statutory health insurer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-11-14.  
  **Happened** 2026-09-09, 114 days later: AOK Bremen/Bremerhaven, Open-House-Verträge 2026-3. [ted:619636-2026](https://ted.europa.eu/en/notice/-/detail/619636-2026)

Signals with no tender (false alarms): 2026-05-18 spectrumK GmbH; 2025-08-17 AOK Bremen/Bremerhaven; 2025-04-03 GWQ ServicePlus AG.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:825578-2026](https://ted.europa.eu/en/notice/-/detail/825578-2026) 2026-11-27; [ted:827444-2026](https://ted.europa.eu/en/notice/-/detail/827444-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
