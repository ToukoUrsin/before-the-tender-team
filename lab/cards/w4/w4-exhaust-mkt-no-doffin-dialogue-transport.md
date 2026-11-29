# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (transport only)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 267 in the file, 203 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 54 of 203 (95% interval 21% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.3% (organisation level; after the signal: 27%; n=203) |
| Baseline 2: matched organisations without the signal | 1.1% (151 control organisations) |
| Same organisations, same length of time just before the signal | 7.4% |
| Lift over random days | 3.55 (95% interval 2.08 to 6.04) |
| Lift over matched organisations | 20.19 (95% interval 6.04 to 67.45) |
| Lead time (signal to tender) | median 108.0 days; middle half 65.5 to 157.8; 93% at least 30 days ahead (n=54) |
| Real tenders in scope | 32537; caught 123 (0.4%); missed 32414 |
| Of those in Viran's dataset | 468 in scope, 5 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 231 | 20% (46) | 0.2% (78 of 32537) | 4.31 |
| balanced | 365 | 203 | 27% (54) | 0.4% (123 of 32537) | 3.55 |
| wide | 540 | 175 | 29% (50) | 0.4% (137 of 32537) | 3.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 203 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 21% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.55 (95% interval 2.08 to 6.04) over a baseline of 7.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.19 (95% interval 6.04 to 67.45) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 108.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-19: before 25% (36 of 142), after 30% (18 of 61)

## Leakage
- Signals with any linked tender: 74. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-19: before 25% (36 of 142), after 30% (18 of 61). Holds.

## Organisations
- 98 organisations in the signals, 98 found as buyers in the corpus (39 exact name, 0 by name inside name, 0 by key words, 59 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-11: Universitetet i Oslo, RFI Busstransport (2023-313713). [source](https://doffin.no/notices/2023-313713)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-08-10.  
  **Happened** 2023-09-26, 46 days later: Universitetet i Oslo, Busstransport. [doffin:2023-341253](https://doffin.no/notices/2023-341253)
- **Saw** 2023-09-27: KYSTVERKET, Markedsdialog (RFI) - Tilbringertjeneste av los med helikopter (2023-334460). [source](https://doffin.no/notices/2023-334460)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-09-26.  
  **Happened** 2024-06-12, 259 days later: KYSTVERKET, Tilbringertjeneste av los med helikopter. [doffin:2024-108825](https://doffin.no/notices/2024-108825)
- **Saw** 2024-03-08: Trondheim kommune, Markedsdialog - 3-akslet gassdrevet feiebil til Trondheim bydrift (2024-103487). [source](https://doffin.no/notices/2024-103487)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-03-08.  
  **Happened** 2024-08-12, 157 days later: Trondheim kommune, 2024 - Anskaffelse av 3-akslet gassfeiebil til Trondheim Bydrift (Prekvalifisering). [doffin:2024-111511](https://doffin.no/notices/2024-111511)
- **Saw** 2024-09-03: Helse Midt-Norge RHF, Markedsdialog - Pasientreiser Helse Nord-Trøndelag HF (2024-112460). [source](https://doffin.no/notices/2024-112460)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-09-03.  
  **Happened** 2024-11-06, 64 days later: Helse Midt-Norge RHF, Pasientreiser Helse Nord-Trøndelag HF. [doffin:2024-115868](https://doffin.no/notices/2024-115868)
- **Saw** 2025-01-07: AVINOR AS, T-192321 - Markedsundersøkelse / RFI - Selvgående mekanisk sandopptaker (2025-100120). [source](https://doffin.no/notices/2025-100120)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-01-07.  
  **Happened** 2025-04-24, 107 days later: AVINOR AS, T-192321 - Rammeavtale for selvgående mekanisk sandopptaker. [doffin:2025-106418](https://doffin.no/notices/2025-106418)

Signals with no tender (false alarms): 2022-01-07 Ruter As (Forsyning) (2022-333977); 2023-06-15 ARBEIDS- OG VELFERDSETATEN (2023-688199); 2024-10-23 Ruter As (2024-115129).
Tenders with no signal (misses): [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118467](https://doffin.no/notices/2026-118467) 2026-11-28; [doffin:2026-118468](https://doffin.no/notices/2026-118468) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
