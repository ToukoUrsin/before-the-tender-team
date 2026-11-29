# PROVEN: Norway: advisory notices on Doffin also sent to TED, same object (comparison)

**Idea.** The same kind of notice, but the buyer also sent it to TED, where it shows as a prior information notice.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4714 in the file, 3374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 1461 of 3374 (95% interval 42% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.4% (organisation level; after the signal: 43%; n=3373) |
| Baseline 2: matched organisations without the signal | 1.2% (357 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 4.59 (95% interval 4.11 to 5.14) |
| Lift over matched organisations | 34.71 (95% interval 25.65 to 46.98) |
| Lead time (signal to tender) | median 100.0 days; middle half 56.0 to 170.0; 90% at least 30 days ahead (n=1461) |
| Real tenders in scope | 55700; caught 3526 (6.3%); missed 52174 |
| Of those in Viran's dataset | 927 in scope, 117 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4084 | 34% (1388) | 4.4% (2454 of 55700) | 5.08 |
| balanced | 365 | 3374 | 43% (1461) | 6.3% (3526 of 55700) | 4.59 |
| wide | 540 | 2844 | 45% (1278) | 7.1% (3967 of 55700) | 3.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3374 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 42% to 45% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.59 (95% interval 4.11 to 5.14) over a baseline of 9.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 34.71 (95% interval 25.65 to 46.98) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 100.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 41% (980 of 2365), after 48% (481 of 1009)

## Leakage
- Signals with any linked tender: 2039. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 22 (1.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-28: before 41% (980 of 2365), after 48% (481 of 1009). Holds.

## Organisations
- 660 organisations in the signals, 656 found as buyers in the corpus (201 exact name, 2 by name inside name, 0 by key words, 453 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-04: Sandnes kommune, Markedsundersøkelse - FDVU-løsning (2023-663285). [source](https://doffin.no/notices/2023-663285)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2024-07-03.  
  **Happened** 2023-08-04, 31 days later: Sandnes kommune, Mateenhet til biokullanlegg. [doffin:2023-356335](https://doffin.no/notices/2023-356335)
- **Saw** 2024-01-30: Oslo kommune v/ Utviklings- og kompetanseetaten, Samkjøpsavtale for flyttetjenester (2024-101268). [source](https://doffin.no/notices/2024-101268)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-01-29.  
  **Happened** 2024-10-15, 259 days later: Oslo kommune v/ Utviklings- og kompetanseetaten, Samkjøpsavtale for kjøp av flyttetjenester. [doffin:2024-114672](https://doffin.no/notices/2024-114672)
- **Saw** 2024-05-10: Trondheim kommune, Markedsdialog - konseptvalgutredning - opprydding forurensing i Trondheim ved Killingdal/Ilsvika (2024-106883). [source](https://doffin.no/notices/2024-106883)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-05-10.  
  **Happened** 2024-07-05, 56 days later: Trondheim kommune, 99671826 - Killingdal - Konseptvalgsutredning - Redusere forurensing til Trondheimsfjorden ved Killingdal/Ilsvika. [doffin:2024-110470](https://doffin.no/notices/2024-110470)
- **Saw** 2024-07-09: Kolumbus AS, Veiledende kunngjøring for anskaffelse av Billettkontroll (2024-110680). [source](https://doffin.no/notices/2024-110680)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-07-09.  
  **Happened** 2024-10-17, 100 days later: Kolumbus AS, Billettkontroll. [doffin:2024-114812](https://doffin.no/notices/2024-114812)
- **Saw** 2025-10-14: Trøndelag fylkeskommune, Varsling om anbudskonkurranse for rammeavtale på Trelast, byggevarer, malevarer, vegg- og gulvbelegg (2025-114755). [source](https://doffin.no/notices/2025-114755)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-10-14.  
  **Happened** 2026-04-02, 170 days later: Trøndelag fylkeskommune, Rammeavtale byggevarer. [doffin:2026-106255](https://doffin.no/notices/2026-106255)

Signals with no tender (false alarms): 2023-01-03 Fredrikstad kommune (2023-601810); 2023-11-27 Oslo Universitetssykehus HF (hovedenhet) (2023-101447); 2024-12-30 Oslo Universitetssykehus HF (hovedenhet) (2024-118730).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
