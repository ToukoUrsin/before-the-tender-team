# PARTIAL: Norway: advisory notices on Doffin not sent to TED, same object (energy)

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PARTIAL.** fails: enough signals (10 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 3.55 (95% interval 0.74 to 17.18) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 11.00 (95% interval 0.69 to 175.87) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-02-27: before 57% (4 of 7), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 13 in the file, 10 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 5 of 10 (95% interval 24% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 50%; n=10) |
| Baseline 2: matched organisations without the signal | 0% (18 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 3.55 (95% interval 0.74 to 17.18) |
| Lift over matched organisations | 11.00 (95% interval 0.69 to 175.87) |
| Lead time (signal to tender) | median 89.0 days; middle half 72.0 to 329.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 6566; caught 10 (0.1%); missed 6556 |
| Of those in Viran's dataset | 177 in scope, 1 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 11 | 27% (3) | 0.1% (4 of 6566) | 2.01 |
| balanced | 365 | 10 | 50% (5) | 0.1% (10 of 6566) | 3.55 |
| wide | 540 | 7 | 57% (4) | 0.1% (10 of 6566) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 10 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 24% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.55 (95% interval 0.74 to 17.18) over a baseline of 10%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 11.00 (95% interval 0.69 to 175.87) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 89.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-27: before 57% (4 of 7), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 6. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-27: before 57% (4 of 7), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 10 organisations in the signals, 10 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 5 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-05: Forsvarsbygg, R01339 - Invitasjon til markedsdialog - biofyringsolje i bulk (2024-108394). [source](https://doffin.no/notices/2024-108394)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-06-05.  
  **Happened** 2025-05-22, 351 days later: Forsvarsbygg, Biofyringsolje i bulk - prekvalifisering - fire selvstendige delkontrakter (R01339, R01712, R01713 og R01714). [doffin:2025-108065](https://doffin.no/notices/2025-108065)
- **Saw** 2024-06-15: Norges vassdrags- og energidirektorat (NVE), RFI -  Forprosjekt Åknes drenering (2024-109057). [source](https://doffin.no/notices/2024-109057)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-06-15.  
  **Happened** 2025-05-10, 329 days later: Norges vassdrags- og energidirektorat (NVE), Åknes dreneringsprosjekt - Geofysiske undersøkelser. [doffin:2025-107219](https://doffin.no/notices/2025-107219)
- **Saw** 2025-01-11: Politiets fellestjenester, Lading elbil (2025-100365). [source](https://doffin.no/notices/2025-100365)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-01-11.  
  **Happened** 2025-03-03, 51 days later: Politiets fellestjenester, Lading elbil. [doffin:2025-103213](https://doffin.no/notices/2025-103213)
- **Saw** 2025-02-27: Anskaffelser i Akershus, Buskerud og Østfold KO, Biofyringsolje, flis og trepellets (2025-102912). [source](https://doffin.no/notices/2025-102912)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-02-27.  
  **Happened** 2025-05-27, 89 days later: Anskaffelser i Akershus, Buskerud og Østfold KO, Rammeavtale for biofyringsolje, flis og trepellets til fyringsanlegg. [doffin:2025-108288](https://doffin.no/notices/2025-108288)
- **Saw** 2025-09-17: Tromsø kommune, Høring - rammeavtale på drivstoff (2025-113325). [source](https://doffin.no/notices/2025-113325)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-09-17.  
  **Happened** 2025-11-28, 72 days later: Tromsø kommune, Rammeavtale på drivstoff. [v:doffin:NO:2025-118504](https://doffin.no/en/Notice/Details/2025-118504) (in Viran's dataset)

Signals with no tender (false alarms): 2023-08-18 Øvre Romerike Innkjøpssamarbeid (2023-314469); 2024-12-13 Nordland fylkeskommune (2024-117807); 2025-02-13 Sandnes kommune (2025-102069).
Tenders with no signal (misses): [doffin:2026-118467](https://doffin.no/notices/2026-118467) 2026-11-28; [doffin:2026-118473](https://doffin.no/notices/2026-118473) 2026-11-28; [ted:825348-2026](https://ted.europa.eu/en/notice/-/detail/825348-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
