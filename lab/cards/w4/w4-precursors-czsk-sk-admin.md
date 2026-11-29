# PARTIAL: Slovakia: procurement-service contracts in the central register of contracts

**Idea.** When a Slovak public buyer hires someone to run a named procurement, the tender for it follows from the same buyer.
**Rule.** If a Slovak public buyer publishes a contract for running a procurement that names a project, expect a TED tender from the same buyer whose title or description holds the project words within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Centrálny register zmlúv (CRZ), daily XML exports

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 5.5% to 20% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 5.00 (95% interval 0.99 to 25.16) over a baseline of 1.6%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 17.00 (95% interval 1.00 to 289.36) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 249 in the file, 75 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 8 of 75 (95% interval 5.5% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.6% (organisation level; after the signal: 11%; n=75) |
| Baseline 2: matched organisations without the signal | 0% (220 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 5.00 (95% interval 0.99 to 25.16) |
| Lift over matched organisations | 17.00 (95% interval 1.00 to 289.36) |
| Lead time (signal to tender) | median 245.5 days; middle half 228.2 to 269.2; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 3053; caught 33 (1.1%); missed 3020 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how specific the project name must be (0.3 = one distinctive word, 0.6 = two, 0.9 = three or more)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 42 | 12% (5) | 0.8% (23 of 3053) | 3.67 |
| balanced | 0.6 | 75 | 11% (8) | 1.1% (33 of 3053) | 5.00 |
| wide | 0.3 | 146 | 18% (26) | 2.4% (74 of 3053) | 6.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 75 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 5.5% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.00 (95% interval 0.99 to 25.16) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 1.00 to 289.36) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 245.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 2.6% (1 of 39), after 19% (7 of 36)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 2.6% (1 of 39), after 19% (7 of 36). Holds.

## Organisations
- 169 organisations in the signals, 126 found as buyers in the corpus (34 exact name, 21 by name inside name, 6 by key words, 65 by national id); 43 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-11: Stredoslovenská vodárenská spoločnosť, a.s., project words: hlin hron zdan (CRZ-8808641). [source](https://www.crz.gov.sk/zmluva/8808641/)  
  **Predicted** If a Slovak public buyer publishes a contract for running a procurement that names a project, expect a TED tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2025-07-04.  
  **Happened** 2024-10-03, 266 days later: Stredoslovenská vodárenská spoločnosť, a.s., Stavebný dozor na vybraných stavbách kanalizácií, ČOV a vodovodov. [ted:596184-2024](https://ted.europa.eu/en/notice/-/detail/596184-2024)
- **Saw** 2024-10-18: Mesto Prešov, project words: mostny riek (CRZ-9913961). [source](https://www.crz.gov.sk/zmluva/9913961/)  
  **Predicted** If a Slovak public buyer publishes a contract for running a procurement that names a project, expect a TED tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-04-11.  
  **Happened** 2025-05-20, 214 days later: Mesto Prešov, Most na ulici Jána Pavla II. v Prešove. [ted:322359-2025](https://ted.europa.eu/en/notice/-/detail/322359-2025)
- **Saw** 2025-04-15: Stredoslovenská vodárenská spoločnosť, a.s., project words: slas privodne (CRZ-10688033). [source](https://www.crz.gov.sk/zmluva/10688033/)  
  **Predicted** If a Slovak public buyer publishes a contract for running a procurement that names a project, expect a TED tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-10-07.  
  **Happened** 2025-12-10, 239 days later: Stredoslovenská vodárenská spoločnosť, a.s., Slaská – rekonštrukcia prívodného potrubia. [ted:820017-2025](https://ted.europa.eu/en/notice/-/detail/820017-2025)
- **Saw** 2025-04-15: Mesto Košice, project words: ekosyste kont kosica (CRZ-10690811). [source](https://www.crz.gov.sk/zmluva/10690811/)  
  **Predicted** If a Slovak public buyer publishes a contract for running a procurement that names a project, expect a TED tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-10-07.  
  **Happened** 2025-06-25, 71 days later: Mesto Košice, Konto Košičana. [ted:406277-2025](https://ted.europa.eu/en/notice/-/detail/406277-2025)
- **Saw** 2025-04-15: Stredoslovenská vodárenská spoločnosť, a.s., project words: zavad hron verej (CRZ-10687109). [source](https://www.crz.gov.sk/zmluva/10687109/)  
  **Predicted** If a Slovak public buyer publishes a contract for running a procurement that names a project, expect a TED tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-10-07.  
  **Happened** 2026-01-19, 279 days later: Stredoslovenská vodárenská spoločnosť, a.s., Stavebný dozor na vybraných stavbách vodovodov a kanalizácií. [ted:37550-2026](https://ted.europa.eu/en/notice/-/detail/37550-2026)

Signals with no tender (false alarms): 2022-01-20 SLOVENSKÝ VODOHOSPODÁRSKY PODNIK, štátny podnik (CRZ-6160698); 2023-01-27 Základná škola, Nábrežie mládeže 5, Nitra (CRZ-7437879); 2024-08-06 Mesto Ilava (CRZ-9591290).
Tenders with no signal (misses): [ted:825603-2026](https://ted.europa.eu/en/notice/-/detail/825603-2026) 2026-11-27; [ted:821763-2026](https://ted.europa.eu/en/notice/-/detail/821763-2026) 2026-11-26; [ted:822363-2026](https://ted.europa.eu/en/notice/-/detail/822363-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
