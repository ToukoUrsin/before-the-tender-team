# PARTIAL: Sweden: planned procurements on e-Avrop buyer pages (archived copies), same object

**Idea.** Swedish buyers that use e-Avrop can list procurements in the planning stage on a public page, with a planned year or quarter. These are not TED prior notices. The call for the same thing follows.
**Rule.** If a Swedish buyer lists a planned procurement on its e-Avrop page, expect its call for competition whose title or description contains the two rarest words of the listed title within 365 days of the first archived sighting.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** e-Avrop 'Planerade upphandlingar' pages (planedComing.aspx), copies in the Wayback Machine

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (36%, 95% interval 33% to 39% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched)

| | |
|---|---|
| Signals | 1431 in the file, 836 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 36%: 299 of 836 (95% interval 33% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.8% (organisation level; after the signal: 36%; n=836) |
| Baseline 2: matched organisations without the signal | 3.5% (209 control organisations) |
| Same organisations, same length of time just before the signal | 5.8% |
| Lift over random days | 5.25 (95% interval 4.02 to 6.86) |
| Lift over matched organisations | 10.08 (95% interval 7.00 to 14.52) |
| Lead time (signal to tender) | median 83.0 days; middle half 37.0 to 163.5; 79% at least 30 days ahead (n=299) |
| Real tenders in scope | 7887; caught 549 (7.0%); missed 7338 |
| Of those in Viran's dataset | 217 in scope, 19 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1042 | 28% (296) | 5.1% (402 of 7887) | 7.07 |
| balanced | 365 | 836 | 36% (299) | 7.0% (549 of 7887) | 5.25 |
| wide | 540 | 705 | 36% (257) | 7.4% (584 of 7887) | 4.01 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 836 scoreable signals (need 30)
- FAIL **hit rate**: 36%, 95% interval 33% to 39% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- PASS **beats the same organisations on random days**: lift 5.25 (95% interval 4.02 to 6.86) over a baseline of 6.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.08 (95% interval 7.00 to 14.52) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-11: before 36% (234 of 657), after 36% (65 of 179)

## Leakage
- Signals with any linked tender: 418. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (4.3%). Signals dated by an archive copy or an estimate: 1431. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-11: before 36% (234 of 657), after 36% (65 of 179). Holds.

## Organisations
- 72 organisations in the signals, 72 found as buyers in the corpus (71 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-28: Skellefteå kommun, Gas och gasol | planned: Quarter 3 2021 (EAV-61155). [source](https://web.archive.org/web/20210228064756/https://www.e-avrop.com/skelleftea/e-Upphandling/planedComing.aspx)  
  **Predicted** If a Swedish buyer lists a planned procurement on its e-Avrop page, expect its call for competition whose title or description contains the two rarest words of the listed title within 365 days of the first archived sighting. Window closes 2022-02-28.  
  **Happened** 2021-08-10, 163 days later: SKELLEFTEÅ KOMMUN, Gas och gasol. [ted:406391-2021](https://ted.europa.eu/en/notice/-/detail/406391-2021)
- **Saw** 2021-09-21: Ekerö kommun, Livsmedel - Kolonialvaror | planned: Quarter 4 2021 (EAV-49362). [source](https://web.archive.org/web/20210921030836/https://www.e-avrop.com/ekero/e-Upphandling/planedComing.aspx)  
  **Predicted** If a Swedish buyer lists a planned procurement on its e-Avrop page, expect its call for competition whose title or description contains the two rarest words of the listed title within 365 days of the first archived sighting. Window closes 2022-09-21.  
  **Happened** 2021-12-13, 83 days later: EKERÖ KOMMUN, Livsmedel - Kolonialvaror. [ted:634797-2021](https://ted.europa.eu/en/notice/-/detail/634797-2021)
- **Saw** 2024-12-18: Borlänge kommun, Drivmedel stationstankning - Bemannad station | planned: Quarter 2 2025 (EAV-94072). [source](https://web.archive.org/web/20241218140132/https://www.e-avrop.com/borlange/e-Upphandling/planedComing.aspx)  
  **Predicted** If a Swedish buyer lists a planned procurement on its e-Avrop page, expect its call for competition whose title or description contains the two rarest words of the listed title within 365 days of the first archived sighting. Window closes 2025-12-18.  
  **Happened** 2025-08-26, 251 days later: Upphandlingscenter Falun Borlänge-regionen, Drivmedel stationstankning - Bemannad station. [ted:554484-2025](https://ted.europa.eu/en/notice/-/detail/554484-2025)
- **Saw** 2025-02-11: Region Värmland, SKYLTAR, MONITORER och STYRSYSTEM till hållplatser, bussterminaler, resecentrum och andra intressepunkter för allmänna kollektivtrafiken | planned: Quarter 3 2025 (EAV-101206). [source](https://web.archive.org/web/20250211113132/https://www.e-avrop.com/liv/e-Upphandling/planedComing.aspx)  
  **Predicted** If a Swedish buyer lists a planned procurement on its e-Avrop page, expect its call for competition whose title or description contains the two rarest words of the listed title within 365 days of the first archived sighting. Window closes 2026-02-11.  
  **Happened** 2025-02-25, 14 days later: Region Värmland, SKYLTAR, MONITORER och STYRSYSTEM till hållplatser, bussterminaler, resecentrum och andra intressepunkter för allmänna kollektivtrafiken. [ted:124200-2025](https://ted.europa.eu/en/notice/-/detail/124200-2025)
- **Saw** 2025-07-13: Skellefteå kommun, En (1) lastbil treaxlig TK 210 | planned: Quarter 3 2025 (EAV-115787). [source](https://web.archive.org/web/20250713171713/https://www.e-avrop.com/skelleftea/e-Upphandling/planedComing.aspx)  
  **Predicted** If a Swedish buyer lists a planned procurement on its e-Avrop page, expect its call for competition whose title or description contains the two rarest words of the listed title within 365 days of the first archived sighting. Window closes 2026-07-13.  
  **Happened** 2025-08-19, 37 days later: Skellefteå kommun, En (1) lastbil treaxlig TK 210. [ted:539401-2025](https://ted.europa.eu/en/notice/-/detail/539401-2025)

Signals with no tender (false alarms): 2021-01-22 Säffle kommun (EAV-56626); 2022-12-09 Färgelanda kommun (EAV-75787); 2024-11-19 Arvidsjaur kommun (EAV-105964).
Tenders with no signal (misses): [ted:825287-2026](https://ted.europa.eu/en/notice/-/detail/825287-2026) 2026-11-27; [ted:826349-2026](https://ted.europa.eu/en/notice/-/detail/826349-2026) 2026-11-27; [ted:826818-2026](https://ted.europa.eu/en/notice/-/detail/826818-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
