# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3186 in the file, 2325 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 911 of 2325 (95% interval 37% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.3% (organisation level; after the signal: 39%; n=2325) |
| Baseline 2: matched organisations without the signal | 1.4% (352 control organisations) |
| Same organisations, same length of time just before the signal | 8.2% |
| Lift over random days | 4.73 (95% interval 4.09 to 5.46) |
| Lift over matched organisations | 27.71 (95% interval 19.66 to 39.04) |
| Lead time (signal to tender) | median 107.0 days; middle half 61.0 to 176.0; 92% at least 30 days ahead (n=911) |
| Real tenders in scope | 65929; caught 2681 (4.1%); missed 63248 |
| Of those in Viran's dataset | 942 in scope, 77 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2761 | 29% (807) | 2.6% (1707 of 65929) | 5.10 |
| balanced | 365 | 2325 | 39% (911) | 4.1% (2681 of 65929) | 4.73 |
| wide | 540 | 1994 | 42% (843) | 4.9% (3252 of 65929) | 4.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2325 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 37% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.73 (95% interval 4.09 to 5.46) over a baseline of 8.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.71 (95% interval 19.66 to 39.04) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 107.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-08: before 37% (607 of 1627), after 44% (304 of 698)

## Leakage
- Signals with any linked tender: 1228. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 14 (1.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-08: before 37% (607 of 1627), after 44% (304 of 698). Holds.

## Organisations
- 518 organisations in the signals, 515 found as buyers in the corpus (164 exact name, 2 by name inside name, 0 by key words, 349 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-27: TROMS OG FINNMARK FYLKESKOMMUNE, Markedsundersøkelse/RFI i forbindelse med anskaffelse av bilabonnement (2023-622036). [source](https://doffin.no/notices/2023-622036)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-03-26.  
  **Happened** 2023-09-19, 176 days later: TROMS OG FINNMARK FYLKESKOMMUNE, Konkurranse - Abonnement - Tjenestebiler - Troms fylke. [doffin:2023-360087](https://doffin.no/notices/2023-360087)
- **Saw** 2024-02-14: Universitetet i Oslo, Markedsdialog (RFI) - Leilighetshotell i Oslo (2024-102049). [source](https://doffin.no/notices/2024-102049)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-02-13.  
  **Happened** 2024-11-06, 266 days later: Universitetet i Oslo, Overnatting leilighetshotell - Rammeavtale. [doffin:2024-115798](https://doffin.no/notices/2024-115798)
- **Saw** 2024-09-27: SYKEHUSINNKJØP HF, Invitasjon til markedsdialog - utvikling av VR-animasjoner til Helse Bergen HF (2024-113797). [source](https://doffin.no/notices/2024-113797)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-09-27.  
  **Happened** 2024-11-27, 61 days later: SYKEHUSINNKJØP HF, Utvikling av VR-animasjon for pasientopplæring til Helse Bergen HF. [doffin:2024-117025](https://doffin.no/notices/2024-117025)
- **Saw** 2025-01-07: AVINOR AS, T-192321 - Markedsundersøkelse / RFI - Selvgående mekanisk sandopptaker (2025-100120). [source](https://doffin.no/notices/2025-100120)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-01-07.  
  **Happened** 2025-04-24, 107 days later: AVINOR AS, T-192321 - Rammeavtale for selvgående mekanisk sandopptaker. [doffin:2025-106418](https://doffin.no/notices/2025-106418)
- **Saw** 2025-02-28: KYSTVERKET, Leverandørkonferanse i forbindelse med anskaffelse av e-læringstjenester til Kystverket (2025-103107). [source](https://doffin.no/notices/2025-103107)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-04-04, 35 days later: KYSTVERKET, Rammeavtaler for E-læringstjenester til Kystverket - Kvalifikasjon. [doffin:2025-105363](https://doffin.no/notices/2025-105363)

Signals with no tender (false alarms): 2022-01-05 Statens innkjøpssenter v/DFØ (2022-356226); 2023-08-28 SYKEHUSINNKJØP HF (2023-384860); 2024-11-06 FINNMARK FYLKESKOMMUNE (2024-115902).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
