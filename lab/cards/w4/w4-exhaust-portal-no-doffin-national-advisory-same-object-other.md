# PROVEN: Norway: advisory notices on Doffin not sent to TED, same object (other)

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 574 in the file, 391 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 105 of 391 (95% interval 23% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 27%; n=390) |
| Baseline 2: matched organisations without the signal | 0.9% (254 control organisations) |
| Same organisations, same length of time just before the signal | 2.7% |
| Lift over random days | 7.36 (95% interval 4.32 to 12.55) |
| Lift over matched organisations | 27.05 (95% interval 9.94 to 73.60) |
| Lead time (signal to tender) | median 96.0 days; middle half 65.0 to 155.0; 95% at least 30 days ahead (n=105) |
| Real tenders in scope | 42653; caught 189 (0.4%); missed 42464 |
| Of those in Viran's dataset | 706 in scope, 10 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 485 | 21% (104) | 0.3% (143 of 42653) | 7.22 |
| balanced | 365 | 391 | 27% (105) | 0.4% (189 of 42653) | 7.36 |
| wide | 540 | 331 | 27% (90) | 0.5% (198 of 42653) | 8.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 391 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 23% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.36 (95% interval 4.32 to 12.55) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.05 (95% interval 9.94 to 73.60) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 96.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-13: before 25% (68 of 274), after 32% (37 of 117)

## Leakage
- Signals with any linked tender: 145. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-13: before 25% (68 of 274), after 32% (37 of 117). Holds.

## Organisations
- 220 organisations in the signals, 219 found as buyers in the corpus (74 exact name, 0 by name inside name, 0 by key words, 145 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-16: VESTBY KOMMUNE, Høring av konkurransegrunnlag for matvarer (2024-111672). [source](https://doffin.no/notices/2024-111672)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-08-16.  
  **Happened** 2024-09-24, 39 days later: VESTBY KOMMUNE, Anskaffelse av matvarer. [doffin:2024-113603](https://doffin.no/notices/2024-113603)
- **Saw** 2024-09-19: KRISTIANSAND KOMMUNE, Lederutviklingsprogram for Kristiansand kommune (2024-113308). [source](https://doffin.no/notices/2024-113308)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-09-19.  
  **Happened** 2024-12-24, 96 days later: KRISTIANSAND KOMMUNE, Rammeavtale for lederutviklingsprogramet til Kristiansand kommune. [doffin:2024-118711](https://doffin.no/notices/2024-118711)
- **Saw** 2024-12-19: UNIVERSITETET I BERGEN, ANSK-24-0444 Markedsundersøkelse (RFI) skadedyrkontroll (2024-118313). [source](https://doffin.no/notices/2024-118313)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-12-19.  
  **Happened** 2025-02-22, 65 days later: UNIVERSITETET I BERGEN, ANSK-25-0491 Løpende tjenestekontrakt skadedyrkontroll. [doffin:2025-102681](https://doffin.no/notices/2025-102681)
- **Saw** 2025-06-05: Politiets fellestjenester, Markedsundersøkelse for landsdekkende elektrikertjenester (2025-108806). [source](https://doffin.no/notices/2025-108806)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-06-05.  
  **Happened** 2025-11-07, 155 days later: Politiets fellestjenester, Rammeavtale for elektrikertjenester. [doffin:2025-116200](https://doffin.no/notices/2025-116200)
- **Saw** 2025-10-15: Statens innkjøpssenter v/DFØ, Markedsundersøkelse (RFI) om hotellovernatting i Norge (2025-114828). [source](https://doffin.no/notices/2025-114828)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-10-15.  
  **Happened** 2026-05-27, 224 days later: Statens innkjøpssenter v/DFØ, Statlig fellesavtale om kjøp av hotellovernatting i Norge. [doffin:2026-109406](https://doffin.no/notices/2026-109406)

Signals with no tender (false alarms): 2023-01-03 Bærum kommune (2023-600335); 2024-01-26 FROGN KOMMUNE (2024-101074); 2024-12-07 Lillestrøm Kommune (2024-117585).
Tenders with no signal (misses): [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118466](https://doffin.no/notices/2026-118466) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
