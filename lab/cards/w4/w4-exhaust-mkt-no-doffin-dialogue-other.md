# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (other only)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1192 in the file, 847 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 380 of 847 (95% interval 42% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 45%; n=846) |
| Baseline 2: matched organisations without the signal | 2.9% (314 control organisations) |
| Same organisations, same length of time just before the signal | 6.3% |
| Lift over random days | 6.02 (95% interval 4.69 to 7.72) |
| Lift over matched organisations | 15.28 (95% interval 10.30 to 22.66) |
| Lead time (signal to tender) | median 103.5 days; middle half 62.0 to 175.2; 94% at least 30 days ahead (n=380) |
| Real tenders in scope | 55286; caught 815 (1.5%); missed 54471 |
| Of those in Viran's dataset | 814 in scope, 38 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1029 | 34% (347) | 1.1% (582 of 55286) | 6.63 |
| balanced | 365 | 847 | 45% (380) | 1.5% (815 of 55286) | 6.02 |
| wide | 540 | 717 | 47% (335) | 1.7% (930 of 55286) | 5.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 847 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 42% to 48% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.02 (95% interval 4.69 to 7.72) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.28 (95% interval 10.30 to 22.66) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 103.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-16: before 42% (250 of 594), after 51% (130 of 253)

## Leakage
- Signals with any linked tender: 513. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-16: before 42% (250 of 594), after 51% (130 of 253). Holds.

## Organisations
- 304 organisations in the signals, 301 found as buyers in the corpus (111 exact name, 2 by name inside name, 0 by key words, 188 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-06: Viken Vest Innkjøpssamarbeid (VVI), (2023-3178) Nye møbler, rammeavtale, RFI (2023-656228). [source](https://doffin.no/notices/2023-656228)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-10-05.  
  **Happened** 2023-12-07, 62 days later: Viken Vest Innkjøpssamarbeid (VVI), (2023-3178) Nye møbler, rammeavtale. [doffin:2023-101916](https://doffin.no/notices/2023-101916)
- **Saw** 2024-02-14: Universitetet i Oslo, Markedsdialog (RFI) - Leilighetshotell i Oslo (2024-102049). [source](https://doffin.no/notices/2024-102049)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-02-13.  
  **Happened** 2024-11-06, 266 days later: Universitetet i Oslo, Overnatting leilighetshotell - Rammeavtale. [doffin:2024-115798](https://doffin.no/notices/2024-115798)
- **Saw** 2024-09-11: Forsvarsbygg, Markedsundersøkelse (RFI) – Rammeavtale LED-armatur (2024-112882). [source](https://doffin.no/notices/2024-112882)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-09-11.  
  **Happened** 2024-10-17, 36 days later: Forsvarsbygg, 101009 - Hele Landet LED - Rena del 2. [doffin:2024-114796](https://doffin.no/notices/2024-114796)
- **Saw** 2024-11-13: Møre og Romsdal Fylkeskommune, 2024-111 Sikker utskrift markedsdialog (2024-116242). [source](https://doffin.no/notices/2024-116242)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-11-13.  
  **Happened** 2025-05-07, 175 days later: Møre og Romsdal Fylkeskommune, 2025-045 Sikker utskrift. [doffin:2025-107032](https://doffin.no/notices/2025-107032)
- **Saw** 2025-11-05: SYKEHUSINNKJØP HF, Markedsdialog og høring Rammeavtale Sentrifuger til Helseforetakene i Helse Midt-Norge (2025-115957). [source](https://doffin.no/notices/2025-115957)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-11-05.  
  **Happened** 2026-02-16, 103 days later: SYKEHUSINNKJØP HF, Sentrifuger til helseforetakene i Helse Midt-Norge og Helse Nord. [doffin:2026-103167](https://doffin.no/notices/2026-103167)

Signals with no tender (false alarms): 2022-01-05 Statens innkjøpssenter v/DFØ (2022-356226); 2023-11-06 Viken fylkeskommune (2023-100554); 2024-11-06 FINNMARK FYLKESKOMMUNE (2024-115902).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118466](https://doffin.no/notices/2026-118466) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
