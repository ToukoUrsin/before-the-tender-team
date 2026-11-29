# PARTIAL: Norway: advisory notices on Doffin not sent to TED, same object (lab)

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 4.25 (95% interval 0.98 to 18.51) over a baseline of 4.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 6.54 (95% interval 1.09 to 39.11) over a baseline of 2.2%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 50 in the file, 36 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 8 of 36 (95% interval 12% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.2% (organisation level; after the signal: 22%; n=36) |
| Baseline 2: matched organisations without the signal | 2.2% (64 control organisations) |
| Same organisations, same length of time just before the signal | 6.2% |
| Lift over random days | 4.25 (95% interval 0.98 to 18.51) |
| Lift over matched organisations | 6.54 (95% interval 1.09 to 39.11) |
| Lead time (signal to tender) | median 151.5 days; middle half 74.8 to 194.5; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 10543; caught 12 (0.1%); missed 10531 |
| Of those in Viran's dataset | 143 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 42 | 14% (6) | 0.1% (7 of 10543) | 3.94 |
| balanced | 365 | 36 | 22% (8) | 0.1% (12 of 10543) | 4.25 |
| wide | 540 | 30 | 17% (5) | 0.1% (12 of 10543) | 3.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 12% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 4.25 (95% interval 0.98 to 18.51) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 6.54 (95% interval 1.09 to 39.11) over a baseline of 2.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-19: before 12% (3 of 25), after 45% (5 of 11)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-19: before 12% (3 of 25), after 45% (5 of 11). Holds.

## Organisations
- 19 organisations in the signals, 19 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 8 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-05: SYKEHUSINNKJØP HF, Markedsdialog: Transkutane målere til Helse Bergen HF (2024-106570). [source](https://doffin.no/notices/2024-106570)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-05-05.  
  **Happened** 2024-11-12, 191 days later: SYKEHUSINNKJØP HF, Transkutane målere til Helse Bergen HF. [doffin:2024-116172](https://doffin.no/notices/2024-116172)
- **Saw** 2024-08-28: Oslo Universitetssykehus HF (hovedenhet), 77059 OUS RMF Legemikroskop: Invitasjon til markedsdialog (2024-112211). [source](https://doffin.no/notices/2024-112211)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-08-28.  
  **Happened** 2025-03-21, 205 days later: Oslo Universitetssykehus HF (hovedenhet), 77059 OUS KLM RMF Legemikroskop. [doffin:2025-104489](https://doffin.no/notices/2025-104489)
- **Saw** 2024-10-10: SYKEHUSINNKJØP HF, Veiledende kunngjøring: anskaffelse av kassettprinter til Akershus universitetssykehus (2024-114413). [source](https://doffin.no/notices/2024-114413)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-10-10.  
  **Happened** 2024-11-09, 30 days later: SYKEHUSINNKJØP HF, Konkurranse: Kassettprinter til Akershus universitetssykehus. [doffin:2024-116058](https://doffin.no/notices/2024-116058)
- **Saw** 2025-02-20: STATSBYGG, RFI - Markedsundersøkelse - 1105601 UiO Livsvitenskap brukerutstyr K930.30 Automatisk koloniteller (2025-102505). [source](https://doffin.no/notices/2025-102505)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-02-20.  
  **Happened** 2025-04-29, 68 days later: STATSBYGG, 1105601 UiO Livsvitenskap brukerutstyr K930.30 Automatisk koloniteller. [doffin:2025-106736](https://doffin.no/notices/2025-106736)
- **Saw** 2025-07-05: SYKEHUSINNKJØP HF, Markedsundersøkelse - HPLC system for kromatografisk analyse av porfyriner til Helse Bergen HF (2025-110714). [source](https://doffin.no/notices/2025-110714)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-07-05.  
  **Happened** 2025-11-05, 123 days later: SYKEHUSINNKJØP HF, HPLC system for kromatografisk analyse av porfyriner til Helse Bergen HF. [doffin:2025-116002](https://doffin.no/notices/2025-116002)

Signals with no tender (false alarms): 2023-01-13 Sykehuset Innlandet HF (2023-699543); 2023-05-19 SYKEHUSINNKJØP HF (2023-613742); 2023-10-17 Sogndal kommune (2023-685619).
Tenders with no signal (misses): [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27; [ted:824776-2026](https://ted.europa.eu/en/notice/-/detail/824776-2026) 2026-11-27; [ted:824986-2026](https://ted.europa.eu/en/notice/-/detail/824986-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
