# PROVEN: Norway: Doffin planning notices for medical and laboratory purchases, matched to a later competition notice by buyer and three title words

**Idea.** A Norwegian hospital buyer publishes an advisory notice or a market dialogue for medical or laboratory equipment on Doffin; the same buyer later publishes the competition with three of the same distinctive title words.
**Rule.** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin, Norway's national notice portal (all notice types, EU-level and national)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 929 in the file, 667 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 164 of 667 (95% interval 21% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.8% (organisation level; after the signal: 25%; n=667) |
| Baseline 2: matched organisations without the signal | 0.0% (136 control organisations) |
| Same organisations, same length of time just before the signal | 3.3% |
| Lift over random days | 8.49 (95% interval 5.37 to 13.42) |
| Lift over matched organisations | 235.00 (95% interval 22.52 to 2452.25) |
| Lead time (signal to tender) | median 121.5 days; middle half 66.8 to 197.0; 92% at least 30 days ahead (n=164) |
| Real tenders in scope | 30312; caught 286 (0.9%); missed 30026 |
| Of those in Viran's dataset | 511 in scope, 12 caught |

## What to tune: how long we wait for the competition notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 800 | 18% (144) | 0.7% (208 of 30312) | 7.65 |
| balanced | 365 | 667 | 25% (164) | 0.9% (286 of 30312) | 8.49 |
| wide | 540 | 548 | 26% (145) | 1.0% (311 of 30312) | 6.62 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 667 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 21% to 28% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.49 (95% interval 5.37 to 13.42) over a baseline of 2.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 235.00 (95% interval 22.52 to 2452.25) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-04: before 25% (118 of 469), after 23% (46 of 198)

## Leakage
- Signals with any linked tender: 244. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-04: before 25% (118 of 469), after 23% (46 of 198). Holds.

## Organisations
- 99 organisations in the signals, 99 found as buyers in the corpus (53 exact name, 0 by name inside name, 0 by key words, 46 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-03: SYKEHUSINNKJØP HF, Veiledende kunngjøring: Vaksinasjonsutstyr for pandemi til Helsedirektoratet | advisory notice | also on TED (DOFFIN:2023-100470). [source](https://doffin.no/notices/2023-100470)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2024-11-02.  
  **Happened** 2023-12-06, 33 days later: SYKEHUSINNKJØP HF, Vaksinasjonsutstyr for pandemi til Helsedirektoratet. [doffin:2023-101875](https://doffin.no/notices/2023-101875)
- **Saw** 2024-03-06: Ålesund kommune, Markedsundersøkelse (RFI) - Service, vedlikehold og reparasjon av medisinsk teknisk utstyr, Ålesund kommune | advisory notice | also on TED (DOFFIN:2024-103293). [source](https://doffin.no/notices/2024-103293)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2025-03-06.  
  **Happened** 2024-11-07, 246 days later: Ålesund kommune, Anskaffelse - Service, periodisk kontroll og reparasjon av medisinsk teknisk utstyr, 2024. [doffin:2024-115974](https://doffin.no/notices/2024-115974)
- **Saw** 2024-08-26: ARBEIDS- OG VELFERDSETATEN, 24/24124 Veiledende kunngjøring - elektrisk terrengvogn med ett eller to hjul | advisory notice | also on TED (DOFFIN:2024-112094). [source](https://doffin.no/notices/2024-112094)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2025-08-26.  
  **Happened** 2024-10-31, 66 days later: ARBEIDS- OG VELFERDSETATEN, 24-24124 Elektrisk terrengvogn med ett eller to hjul. [doffin:2024-115593](https://doffin.no/notices/2024-115593)
- **Saw** 2025-07-18: ARBEIDS- OG VELFERDSETATEN, 25/46230 Veiledende kunngjøring - Sitteputer med trykksårforebyggende egenskaper | advisory notice | also on TED (DOFFIN:2025-111214). [source](https://doffin.no/notices/2025-111214)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2026-07-18.  
  **Happened** 2026-01-30, 196 days later: ARBEIDS- OG VELFERDSETATEN, 25/46230 Sitteputer med trykksårforebyggende egenskaper. [doffin:2026-102194](https://doffin.no/notices/2026-102194)
- **Saw** 2025-10-27: SYKEHUSINNKJØP HF, Markedsundersøkelse: Kanyler og utstyr til venøs blodprøvetaking til Helseforetakene i Vest | advisory notice | also on TED (DOFFIN:2025-115436). [source](https://doffin.no/notices/2025-115436)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2026-10-27.  
  **Happened** 2026-02-25, 121 days later: SYKEHUSINNKJØP HF, Kanyler og utstyr til venøs blodprøvetaking til foretakene i Helse Vest. [doffin:2026-103823](https://doffin.no/notices/2026-103823)

Signals with no tender (false alarms): 2023-01-04 SYKEHUSINNKJØP HF (DOFFIN:2023-623269); 2024-03-01 Avinor AS (DOFFIN:2024-103054); 2025-02-14 SYKEHUSINNKJØP HF (DOFFIN:2025-102179).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118471](https://doffin.no/notices/2026-118471) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/no-doffin-notices.jsonl (64946 tenders). Thresholds: lab/bench.py, top of file.
