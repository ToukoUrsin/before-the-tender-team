# PROVEN: Norway: advisory notices on Doffin not sent to TED, same object

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1454 in the file, 1018 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 261 of 1018 (95% interval 23% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 26%; n=1018) |
| Baseline 2: matched organisations without the signal | 0.8% (284 control organisations) |
| Same organisations, same length of time just before the signal | 5.5% |
| Lift over random days | 5.66 (95% interval 4.19 to 7.64) |
| Lift over matched organisations | 29.38 (95% interval 15.15 to 56.99) |
| Lead time (signal to tender) | median 83.0 days; middle half 52.0 to 142.0; 90% at least 30 days ahead (n=261) |
| Real tenders in scope | 51863; caught 489 (0.9%); missed 51374 |
| Of those in Viran's dataset | 874 in scope, 23 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1236 | 21% (259) | 0.7% (360 of 51863) | 6.56 |
| balanced | 365 | 1018 | 26% (261) | 0.9% (489 of 51863) | 5.66 |
| wide | 540 | 850 | 27% (229) | 1.0% (538 of 51863) | 5.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1018 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 23% to 28% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.66 (95% interval 4.19 to 7.64) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.38 (95% interval 15.15 to 56.99) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-18: before 24% (172 of 712), after 29% (89 of 306)

## Leakage
- Signals with any linked tender: 363. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-18: before 24% (172 of 712), after 29% (89 of 306). Holds.

## Organisations
- 374 organisations in the signals, 370 found as buyers in the corpus (107 exact name, 1 by name inside name, 0 by key words, 262 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-29: INNLANDET FYLKESKOMMUNE, Skilt/foliering til bygg/eiendommer og foliering av kjøretøy (2024-109975). [source](https://doffin.no/notices/2024-109975)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-06-29.  
  **Happened** 2024-09-20, 83 days later: INNLANDET FYLKESKOMMUNE, Skilt/foliering til bygg/eiendommer og foliering av kjøretøy. [doffin:2024-113393](https://doffin.no/notices/2024-113393)
- **Saw** 2024-08-30: Tromsø kommune, Høring på rammeavtale på Ferske brød-, bakeri- og konditorvarer (2024-112308). [source](https://doffin.no/notices/2024-112308)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-08-30.  
  **Happened** 2024-10-21, 52 days later: Tromsø kommune, Rammeavtale på Ferske brød-, -bakeri-,og konditorvarer. [doffin:2024-114982](https://doffin.no/notices/2024-114982)
- **Saw** 2024-10-10: SYKEHUSINNKJØP HF, Veiledende kunngjøring: anskaffelse av kassettprinter til Akershus universitetssykehus (2024-114413). [source](https://doffin.no/notices/2024-114413)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-10-10.  
  **Happened** 2024-11-09, 30 days later: SYKEHUSINNKJØP HF, Konkurranse: Kassettprinter til Akershus universitetssykehus. [doffin:2024-116058](https://doffin.no/notices/2024-116058)
- **Saw** 2024-12-17: INNLANDET FYLKESKOMMUNE, RFI - Anskaffelse av Elektromateriell primært til bruk i undervisningen (2024-118114). [source](https://doffin.no/notices/2024-118114)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-12-17.  
  **Happened** 2025-05-08, 142 days later: INNLANDET FYLKESKOMMUNE, Anskaffelse av elektromateriell til undervisning. [doffin:2025-107111](https://doffin.no/notices/2025-107111)
- **Saw** 2025-11-06: Oslo kommune v/ Bymiljøetaten, Request for Information - Anskaffelse av verktøy for innsamling, sammenstilling og analyse på trafikkdata (2025-116058). [source](https://doffin.no/notices/2025-116058)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-11-06.  
  **Happened** 2026-06-19, 225 days later: Oslo kommune v/ Bymiljøetaten, 65-BYM-2026 - Analyseverktøy for bruk i mobilitetsplanlegging. [doffin:2026-110915](https://doffin.no/notices/2026-110915)

Signals with no tender (false alarms): 2023-01-02 Kristiansund kommune (2023-611031); 2024-01-26 SYKEHUSINNKJØP HF (2024-101070); 2024-12-14 Sandnes kommune (2024-118001).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
