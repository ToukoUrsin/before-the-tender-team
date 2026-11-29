# PARTIAL: Czechia: buses reaching replacement age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and, for organisations, the owner's registration number; when a group of buses registered in the same year reaches the age at which such vehicles usually leave a public fleet (15 years, measured), that buyer should publish a replacement tender.
**Rule.** If buses operated by a Czech public buyer reach age 15 (first registration + 15 years), expect that buyer's bus purchase tender (CPV 34121*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: enough signals (29 scoreable signals (need 30)); fails: beats matched organisations without the signal (lift 1.16 (95% interval 0.79 to 1.70) over a baseline of 59%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 111 in the file, 29 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 20 of 29 (95% interval 51% to 83%) |
| Baseline 1: same organisations, random days away from the signal's own window | 48% (organisation level; after the signal: 100%; n=16) |
| Baseline 2: matched organisations without the signal | 59% (17 control organisations) |
| Same organisations, same length of time just before the signal | 62% |
| Lift over random days | 2.00 (95% interval 1.22 to 3.29) |
| Lift over matched organisations | 1.16 (95% interval 0.79 to 1.70) |
| Lead time (signal to tender) | median 348.0 days; middle half 71.2 to 508.5; 80% at least 30 days ahead (n=20) |
| Real tenders in scope | 119; caught 95 (80%); missed 24 |
| Of those in Viran's dataset | 2 in scope, 1 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 20, capped at 1)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.5 | 10 | 80% (8) | 40% (47 of 119) | 2.43 |
| balanced | 0.25 | 29 | 69% (20) | 80% (95 of 119) | 2.00 |
| wide | 0.0 | 82 | 45% (37) | 98% (117 of 119) | 1.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 29 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 51% to 83% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.00 (95% interval 1.22 to 3.29) over a baseline of 48%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.16 (95% interval 0.79 to 1.70) over a baseline of 59%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 348.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 47% (8 of 17), after 100% (12 of 12)

## Leakage
- Signals with any linked tender: 64. Tender on or before the signal (and none after): 11. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (10%). Signals dated by an archive copy or an estimate: 111. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 47% (8 of 17), after 100% (12 of 12). Holds.

## Organisations
- 51 organisations in the signals, 51 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 48 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Dopravní podnik města Děčína, a.s., 7 buses first registered 2009 (MERCEDES-BENZ CITARO) operated by Dopravní podnik města Děčína, a.s.; they reach age 15 in 2024 (CZ-BUS-62240935-2009). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If buses operated by a Czech public buyer reach age 15 (first registration + 15 years), expect that buyer's bus purchase tender (CPV 34121*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-03-21, 45 days later: Dopravní podnik města Děčína, a.s., Dodávka elektrobusů pro MHD Děčín. [ted:169143-2024](https://ted.europa.eu/en/notice/-/detail/169143-2024)
- **Saw** 2024-07-12: Dopravní podnik města Pardubic a.s., 7 buses first registered 2011 (IRISBUS CITELIS) operated by Dopravní podnik města Pardubic a.s.; they reach age 15 in 2026 (CZ-BUS-63217066-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If buses operated by a Czech public buyer reach age 15 (first registration + 15 years), expect that buyer's bus purchase tender (CPV 34121*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-06-04, 327 days later: Dopravní podnik města Pardubic a.s., Dodávka tří městských autobusů. [ted:359036-2025](https://ted.europa.eu/en/notice/-/detail/359036-2025)
- **Saw** 2024-07-12: ČSAD Liberec, a.s., 13 buses first registered 2011 (SOR) operated by ČSAD Liberec, a.s.; they reach age 15 in 2026 (CZ-BUS-25045504-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If buses operated by a Czech public buyer reach age 15 (first registration + 15 years), expect that buyer's bus purchase tender (CPV 34121*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-11-27, 503 days later: ČSAD Liberec, a.s., Nákup až 9 ks autobusů 15 m. [ted:788157-2025](https://ted.europa.eu/en/notice/-/detail/788157-2025)
- **Saw** 2024-07-12: Dopravní podnik města Děčína, a.s., 5 buses first registered 2011 (IRISBUS CITELIS) operated by Dopravní podnik města Děčína, a.s.; they reach age 15 in 2026 (CZ-BUS-62240935-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If buses operated by a Czech public buyer reach age 15 (first registration + 15 years), expect that buyer's bus purchase tender (CPV 34121*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-07-18, 6 days later: Dopravní podnik města Děčína, a.s., Dodávka elektrobusů kategorie 12 m a 18 m pro MHD Děčín. [ted:432663-2024](https://ted.europa.eu/en/notice/-/detail/432663-2024)
- **Saw** 2024-07-12: Dopravní podnik města Olomouce, a.s., 6 buses first registered 2011 (SOLARIS) operated by Dopravní podnik města Olomouce, a.s.; they reach age 15 in 2026 (CZ-BUS-47676639-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If buses operated by a Czech public buyer reach age 15 (first registration + 15 years), expect that buyer's bus purchase tender (CPV 34121*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2026-03-02, 598 days later: Dopravní podnik města Olomouce, a.s., Modernizace vozidel MHD v Olomouci – pořízení elektrobusů a dieselových autobusů. [ted:143158-2026](https://ted.europa.eu/en/notice/-/detail/143158-2026)

Signals with no tender (false alarms): 2024-02-05 Dopravní podnik hl. m. Prahy, akciová společnost (CZ-BUS-00005886-2009); 2024-02-05 ČSAD Liberec, a.s. (CZ-BUS-25045504-2009); 2024-02-05 AKV bus a.s. (CZ-BUS-25332473-2010).
Tenders with no signal (misses): [ted:394669-2024](https://ted.europa.eu/en/notice/-/detail/394669-2024) 2024-07-03; [ted:336284-2024](https://ted.europa.eu/en/notice/-/detail/336284-2024) 2024-06-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
