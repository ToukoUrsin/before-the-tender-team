# PROVEN: Norway: advisory notices on Doffin not sent to TED, same object (transport)

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 77 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 14 of 52 (95% interval 17% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 27%; n=52) |
| Baseline 2: matched organisations without the signal | 0.4% (112 control organisations) |
| Same organisations, same length of time just before the signal | 7.0% |
| Lift over random days | 4.68 (95% interval 1.46 to 15.01) |
| Lift over matched organisations | 20.71 (95% interval 1.94 to 221.17) |
| Lead time (signal to tender) | median 74.0 days; middle half 42.8 to 114.8; 79% at least 30 days ahead (n=14) |
| Real tenders in scope | 9748; caught 23 (0.2%); missed 9725 |
| Of those in Viran's dataset | 228 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 65 | 22% (14) | 0.2% (19 of 9748) | 5.36 |
| balanced | 365 | 52 | 27% (14) | 0.2% (23 of 9748) | 4.68 |
| wide | 540 | 43 | 30% (13) | 0.3% (26 of 9748) | 6.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 17% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.68 (95% interval 1.46 to 15.01) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.71 (95% interval 1.94 to 221.17) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 74.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-12: before 31% (11 of 36), after 19% (3 of 16)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-12: before 31% (11 of 36), after 19% (3 of 16). Holds.

## Organisations
- 42 organisations in the signals, 42 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 31 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-31: Statnett SF, Markedsdialog: Snøscootere og terrengkjøretøy til Statnett (2024-101299). [source](https://doffin.no/notices/2024-101299)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-01-30.  
  **Happened** 2024-04-12, 72 days later: Statnett SF, Rammeavtale - Snøscootere og terrengkjøretøy til Statnett. [doffin:2024-105200](https://doffin.no/notices/2024-105200)
- **Saw** 2024-11-01: Politiets fellestjenester, Transporttjenester fra Jaren - Kravspesifikasjon på høring  (2024-115624). [source](https://doffin.no/notices/2024-115624)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-11-01.  
  **Happened** 2024-12-13, 42 days later: Politiets fellestjenester, Transporttjenester fra Jaren. [doffin:2024-117732](https://doffin.no/notices/2024-117732)
- **Saw** 2024-11-30: Sandnes kommune, Markedsundersøkelse - Rammeavtale for levering og montering av skilt og merkemateriell til bygg (reservert kontrakt) (2024-117227). [source](https://doffin.no/notices/2024-117227)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-11-30.  
  **Happened** 2024-12-20, 20 days later: Sandnes kommune, Rammeavtale for levering og montering av skilt og merkemateriell til bygg (reservert kontrakt). [doffin:2024-118428](https://doffin.no/notices/2024-118428)
- **Saw** 2025-03-06: Molde Kommune, Markedsdialog ny mannskapsbil - Nordmøre og Romsdal brann og redning IKS (NORBR) (2025-103454). [source](https://doffin.no/notices/2025-103454)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-03-06.  
  **Happened** 2025-07-08, 124 days later: Molde Kommune, New crew vehicle - Nordmøre and Romsdal fire and rescue IKS (NORBR). [ted:441793-2025](https://ted.europa.eu/en/notice/-/detail/441793-2025)
- **Saw** 2025-09-23: Oslo kommune v/ Utdanningsetaten, Markedsundersøkelse - rammeavtaler busstjenester (2025-113621). [source](https://doffin.no/notices/2025-113621)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-09-23.  
  **Happened** 2026-01-12, 111 days later: Oslo kommune v/ Utdanningsetaten, 15-UDE-2025 Rammeavtale på busstransport til Osloskolen. [doffin:2026-100660](https://doffin.no/notices/2026-100660)

Signals with no tender (false alarms): 2023-01-30 INNLANDET FYLKESKOMMUNE (2023-613592); 2024-06-06 Vestland fylkeskommune (2024-108460); 2025-03-12 Ålesund kommune (2025-103774).
Tenders with no signal (misses): [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [ted:825965-2026](https://ted.europa.eu/en/notice/-/detail/825965-2026) 2026-11-27; [ted:826837-2026](https://ted.europa.eu/en/notice/-/detail/826837-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
