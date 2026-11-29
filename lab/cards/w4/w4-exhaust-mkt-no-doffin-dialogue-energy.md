# PARTIAL: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (energy only)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PARTIAL.** fails: enough signals (29 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 3.59 (95% interval 1.01 to 12.71) over a baseline of 7.4%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 33 in the file, 29 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 9 of 29 (95% interval 17% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 31%; n=29) |
| Baseline 2: matched organisations without the signal | 0.7% (59 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 3.59 (95% interval 1.01 to 12.71) |
| Lift over matched organisations | 13.57 (95% interval 1.26 to 145.77) |
| Lead time (signal to tender) | median 120.0 days; middle half 63.0 to 207.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 20142; caught 15 (0.1%); missed 20127 |
| Of those in Viran's dataset | 239 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 32 | 22% (7) | 0.0% (8 of 20142) | 3.87 |
| balanced | 365 | 29 | 31% (9) | 0.1% (15 of 20142) | 3.59 |
| wide | 540 | 25 | 36% (9) | 0.1% (16 of 20142) | 2.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 29 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 17% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.59 (95% interval 1.01 to 12.71) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.57 (95% interval 1.26 to 145.77) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 120.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-08: before 37% (7 of 19), after 20% (2 of 10)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-08: before 37% (7 of 19), after 20% (2 of 10). Holds.

## Organisations
- 25 organisations in the signals, 25 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 16 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-13: Statens vegvesen, Invitasjon til markedsdialog -Anskaffelse av elektrisk kraft med tilhørende tjenester (2022-360887). [source](https://doffin.no/notices/2022-360887)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-01-13.  
  **Happened** 2022-05-13, 120 days later: Statens vegvesen, Kjøp av elektrisk kraft med tilhørende tjenester. [doffin:2022-378134](https://doffin.no/notices/2022-378134)
- **Saw** 2022-03-21: Oslo kommune v/ Utviklings- og kompetanseetaten, RFI Anskaffelse av elektrisk kraft og energioppfølgingsverktøy (2022-379246). [source](https://doffin.no/notices/2022-379246)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-03-21.  
  **Happened** 2022-05-23, 63 days later: Oslo kommune v/ Utviklings- og kompetanseetaten, Elektrisk kraft og energioppfølgingsverktøy. [doffin:2022-357209](https://doffin.no/notices/2022-357209)
- **Saw** 2022-09-01: SYKEHUSINNKJØP HF, Anskaffelse av El-kraft, fysisk levering og porteføljeforvaltning, Helse Nord RHF, Helse Midt-Norge RHF, Helse Vest RHF og Helse Sør Øst RHF - Invitasjon til markedsdialog (2022-936537). [source](https://doffin.no/notices/2022-936537)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-09-01.  
  **Happened** 2023-03-27, 207 days later: SYKEHUSINNKJØP HF, El-kraft - Fysisk levering og porteføljeforvaltning. [doffin:2023-620801](https://doffin.no/notices/2023-620801)
- **Saw** 2022-10-03: Trondheim kommune, RFI: Strøm - Fysisk leveranse og finansiell forvaltning av strøm til Trondheim kommune - Forespørsel om informasjon (2022-975889). [source](https://doffin.no/notices/2022-975889)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-10-03.  
  **Happened** 2022-10-21, 18 days later: Trondheim kommune, Strøm - Fysisk leveranse og finansiell forvaltning av strøm til Trondheim kommune. [doffin:2022-909080](https://doffin.no/notices/2022-909080)
- **Saw** 2024-06-15: Norges vassdrags- og energidirektorat (NVE), RFI -  Forprosjekt Åknes drenering (2024-109057). [source](https://doffin.no/notices/2024-109057)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-06-15.  
  **Happened** 2025-05-10, 329 days later: Norges vassdrags- og energidirektorat (NVE), Åknes dreneringsprosjekt - Geofysiske undersøkelser. [doffin:2025-107219](https://doffin.no/notices/2025-107219)

Signals with no tender (false alarms): 2022-05-07 INNLANDET FYLKESKOMMUNE (2022-382730); 2023-07-01 SYKEHUSINNKJØP HF (2023-629705); 2024-07-15 Stavanger kommune (2024-110917).
Tenders with no signal (misses): [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118467](https://doffin.no/notices/2026-118467) 2026-11-28; [doffin:2026-118473](https://doffin.no/notices/2026-118473) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
