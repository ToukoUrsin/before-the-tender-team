# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (titles with RFI and no dialogue word)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1292 in the file, 951 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 353 of 951 (95% interval 34% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.1% (organisation level; after the signal: 37%; n=951) |
| Baseline 2: matched organisations without the signal | 2.4% (315 control organisations) |
| Same organisations, same length of time just before the signal | 6.3% |
| Lift over random days | 6.04 (95% interval 4.65 to 7.84) |
| Lift over matched organisations | 14.92 (95% interval 9.94 to 22.39) |
| Lead time (signal to tender) | median 103.0 days; middle half 59.0 to 173.0; 93% at least 30 days ahead (n=353) |
| Real tenders in scope | 48767; caught 789 (1.6%); missed 47978 |
| Of those in Viran's dataset | 724 in scope, 27 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1136 | 28% (321) | 1.1% (556 of 48767) | 6.59 |
| balanced | 365 | 951 | 37% (353) | 1.6% (789 of 48767) | 6.04 |
| wide | 540 | 792 | 39% (309) | 1.9% (932 of 48767) | 4.70 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 951 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 34% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.04 (95% interval 4.65 to 7.84) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.92 (95% interval 9.94 to 22.39) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 103.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-07: before 35% (232 of 666), after 42% (121 of 285)

## Leakage
- Signals with any linked tender: 478. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-07: before 35% (232 of 666), after 42% (121 of 285). Holds.

## Organisations
- 257 organisations in the signals, 254 found as buyers in the corpus (88 exact name, 1 by name inside name, 0 by key words, 165 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-21: Universitetet i Bergen, ANSK-22-0515 Tjenestekontrakt Avfallshåndtering - høring (RFI) (2022-677967). [source](https://doffin.no/notices/2022-677967)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-12-21.  
  **Happened** 2023-04-03, 103 days later: UNIVERSITETET I BERGEN, ANSK-22-0515 Tjenestekontrakt Avfallshåndtering. [doffin:2023-685227](https://doffin.no/notices/2023-685227)
- **Saw** 2024-09-12: Forsvarsbygg, Markedsundersøkelse (RFI) – Rammeavtale LED-armatur (2024-112952). [source](https://doffin.no/notices/2024-112952)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-09-12.  
  **Happened** 2024-10-17, 35 days later: Forsvarsbygg, 101009 - Hele Landet LED - Rena del 2. [doffin:2024-114796](https://doffin.no/notices/2024-114796)
- **Saw** 2025-02-08: Oslo kommune v/ Gravplassetaten, RFI - Nytt fagsystem for Gravplassetaten (2025-101804). [source](https://doffin.no/notices/2025-101804)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-02-08.  
  **Happened** 2025-04-08, 59 days later: Oslo kommune v/ Gravplassetaten, Kjøp av nytt fagsystem for Gravplassetaten. [doffin:2025-105559](https://doffin.no/notices/2025-105559)
- **Saw** 2025-02-26: Trøndelag fylkeskommune, RFI: Nye nettsider for Trøndelag fylkeskommune (2025-102881). [source](https://doffin.no/notices/2025-102881)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-02-26.  
  **Happened** 2025-08-18, 173 days later: Trøndelag fylkeskommune, Nye nettsider (CMS) for Trøndelag fylkeskommune. [doffin:2025-111837](https://doffin.no/notices/2025-111837)
- **Saw** 2025-05-03: Utlendingsdirektoratet, Request for information (RFI): Tilbakevending og retur til Ukraina (2025-106847). [source](https://doffin.no/notices/2025-106847)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-05-03.  
  **Happened** 2026-01-20, 262 days later: Utlendingsdirektoratet, Rammeavtale assistanse Oslo lufthavn (OSL) – for overføringsflyktninger eller ved retur/tilbakevending til hjemland. [doffin:2026-101401](https://doffin.no/notices/2026-101401)

Signals with no tender (false alarms): 2022-01-07 Ruter As (Forsyning) (2022-333977); 2023-07-11 Bane NOR SF (2023-602888); 2024-11-13 ARBEIDS- OG VELFERDSETATEN (2024-116258).
Tenders with no signal (misses): [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118467](https://doffin.no/notices/2026-118467) 2026-11-28; [doffin:2026-118468](https://doffin.no/notices/2026-118468) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
