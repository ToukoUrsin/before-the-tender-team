# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (notices also sent to TED)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2561 in the file, 1967 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 792 of 1967 (95% interval 38% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.9% (organisation level; after the signal: 40%; n=1967) |
| Baseline 2: matched organisations without the signal | 2.0% (375 control organisations) |
| Same organisations, same length of time just before the signal | 8.5% |
| Lift over random days | 4.49 (95% interval 3.86 to 5.22) |
| Lift over matched organisations | 20.27 (95% interval 14.79 to 27.77) |
| Lead time (signal to tender) | median 110.0 days; middle half 60.0 to 177.2; 92% at least 30 days ahead (n=792) |
| Real tenders in scope | 62367; caught 2465 (4.0%); missed 59902 |
| Of those in Viran's dataset | 894 in scope, 72 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2288 | 30% (690) | 2.5% (1552 of 62367) | 4.64 |
| balanced | 365 | 1967 | 40% (792) | 4.0% (2465 of 62367) | 4.49 |
| wide | 540 | 1714 | 43% (735) | 4.8% (3021 of 62367) | 3.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1967 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 38% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.49 (95% interval 3.86 to 5.22) over a baseline of 8.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.27 (95% interval 14.79 to 27.77) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 110.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-28: before 38% (519 of 1378), after 46% (273 of 589)

## Leakage
- Signals with any linked tender: 1046. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 14 (1.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-28: before 38% (519 of 1378), after 46% (273 of 589). Holds.

## Organisations
- 454 organisations in the signals, 452 found as buyers in the corpus (146 exact name, 2 by name inside name, 0 by key words, 304 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-18: Forsvaret v/Forsvarets logistikkorganisasjon, RFI/behov for markedsinformasjon i anskaffelse av merker, distinksjoner og navnestriper (2022-352897). [source](https://doffin.no/notices/2022-352897)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-03-18.  
  **Happened** 2022-12-13, 270 days later: Forsvaret v/Forsvarets logistikkorganisasjon, Anskaffelse av merker, distinksjoner og navnestriper. [doffin:2022-666915](https://doffin.no/notices/2022-666915)
- **Saw** 2022-04-04: Trondheim kommune, Leverandørkonferanse for Aktivitetsportal for helse og velferd (2022-358082). [source](https://doffin.no/notices/2022-358082)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-04-04.  
  **Happened** 2022-06-03, 60 days later: Trondheim kommune, Aktivitetsportal for samarbeid mellom Trondheim kommune og frivillige. [doffin:2022-305990](https://doffin.no/notices/2022-305990)
- **Saw** 2022-10-26: Viken fylkeskommune, RFI - Parkeringsløsning for fylkeshusene i Drammen og Sarpsborg (2022-959336). [source](https://doffin.no/notices/2022-959336)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-10-26.  
  **Happened** 2022-11-30, 35 days later: Viken fylkeskommune, Parkeringsløsning for fylkeshusene i Drammen og Sarpsborg. [doffin:2022-650931](https://doffin.no/notices/2022-650931)
- **Saw** 2024-04-10: Oslo kommune v/ Utviklings- og kompetanseetaten, RFI Service management verktøy (2024-105100). [source](https://doffin.no/notices/2024-105100)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-04-10.  
  **Happened** 2024-10-04, 177 days later: Oslo kommune v/ Utviklings- og kompetanseetaten, Avtale for kjøp av service management verktøy. [doffin:2024-114204](https://doffin.no/notices/2024-114204)
- **Saw** 2024-10-25: SYKEHUSINNKJØP HF, Fysisk leverandørkonferanse: Kanyler og kateter til epidural-, spinal- og regionalanestesi og vaskesett (2024-115265). [source](https://doffin.no/notices/2024-115265)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-10-25.  
  **Happened** 2025-02-12, 110 days later: SYKEHUSINNKJØP HF, Kanyler og kateter til epidural-, spinal- og regionalanestesi og vaskesett til helseforetakene i Helse Vest. [doffin:2025-101998](https://doffin.no/notices/2025-101998)

Signals with no tender (false alarms): 2022-01-05 Statens innkjøpssenter v/DFØ (2022-356226); 2023-05-26 Sykehusbygg HF (2023-607377); 2024-09-17 SYKEHUSINNKJØP HF (2024-113181).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
