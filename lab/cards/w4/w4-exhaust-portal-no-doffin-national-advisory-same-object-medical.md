# PARTIAL: Norway: advisory notices on Doffin not sent to TED, same object (medical)

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.76 (95% interval 1.12 to 6.82) over a baseline of 8.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 83 in the file, 64 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 15 of 64 (95% interval 15% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.0% (organisation level; after the signal: 23%; n=64) |
| Baseline 2: matched organisations without the signal | 0% (49 control organisations) |
| Same organisations, same length of time just before the signal | 9.1% |
| Lift over random days | 2.76 (95% interval 1.12 to 6.82) |
| Lift over matched organisations | 31.00 (95% interval 1.89 to 507.32) |
| Lead time (signal to tender) | median 62.0 days; middle half 28.5 to 86.0; 67% at least 30 days ahead (n=15) |
| Real tenders in scope | 10891; caught 54 (0.5%); missed 10837 |
| Of those in Viran's dataset | 192 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 74 | 26% (19) | 0.3% (36 of 10891) | 4.91 |
| balanced | 365 | 64 | 23% (15) | 0.5% (54 of 10891) | 2.76 |
| wide | 540 | 52 | 27% (14) | 0.6% (64 of 10891) | 3.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 64 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 15% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.76 (95% interval 1.12 to 6.82) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.89 to 507.32) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-28: before 18% (8 of 45), after 37% (7 of 19)

## Leakage
- Signals with any linked tender: 27. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (6.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-28: before 18% (8 of 45), after 37% (7 of 19). Holds.

## Organisations
- 22 organisations in the signals, 22 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-12: SYKEHUSINNKJØP HF, Markedsdialog CTG til nye Hammerfest sykehus (2024-103618). [source](https://doffin.no/notices/2024-103618)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-03-12.  
  **Happened** 2024-05-13, 62 days later: SYKEHUSINNKJØP HF, Elektronisk tøyskap/tøyløsning til Nye Hammerfest sykehus. [doffin:2024-107018](https://doffin.no/notices/2024-107018)
- **Saw** 2024-10-18: SYKEHUSINNKJØP HF, Markedsundersøkelse: Tredemølle med rampe for rullestol, mulighet for vektavlastning og korrigeringsdrag (2024-114852). [source](https://doffin.no/notices/2024-114852)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-10-18.  
  **Happened** 2024-11-15, 28 days later: SYKEHUSINNKJØP HF, Tredemølle med rampe for rullestol, mulighet for vektavlastning av bruker og korrigeringsdrag for bevegelse til Helse Stavanger HF. [doffin:2024-116385](https://doffin.no/notices/2024-116385)
- **Saw** 2024-11-21: SYKEHUSINNKJØP HF, Markedsdialog: Analgesiapparater til Helse Førde HF (2024-116713). [source](https://doffin.no/notices/2024-116713)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-11-21.  
  **Happened** 2025-02-11, 82 days later: SYKEHUSINNKJØP HF, Analgesiapparater til Helse Førde HF. [doffin:2025-101916](https://doffin.no/notices/2025-101916)
- **Saw** 2025-04-29: SYKEHUSINNKJØP HF, Hyperbare Sprøytepumper til Helse Nord HF (2025-106661). [source](https://doffin.no/notices/2025-106661)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-04-29.  
  **Happened** 2025-05-10, 11 days later: SYKEHUSINNKJØP HF, Hyperbare sprøytepumper til Universitetssykehuset Nord Norge HF, Tromsø. [doffin:2025-107194](https://doffin.no/notices/2025-107194)
- **Saw** 2025-10-04: SYKEHUSINNKJØP HF, Markedsundersøkelse: Urodynamisk utstyr til Helse Bergen HF (2025-114239). [source](https://doffin.no/notices/2025-114239)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-10-04.  
  **Happened** 2026-01-20, 108 days later: SYKEHUSINNKJØP HF, Urodynamisk utstyr til Helse Bergen HF. [doffin:2026-101487](https://doffin.no/notices/2026-101487)

Signals with no tender (false alarms): 2023-01-05 Sykehuset Innlandet HF (2023-614532); 2023-07-05 Helse Sør-Øst RHF (2023-671744); 2024-03-02 SYKEHUSINNKJØP HF (2024-103099).
Tenders with no signal (misses): [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27; [ted:824776-2026](https://ted.europa.eu/en/notice/-/detail/824776-2026) 2026-11-27; [ted:824986-2026](https://ted.europa.eu/en/notice/-/detail/824986-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
