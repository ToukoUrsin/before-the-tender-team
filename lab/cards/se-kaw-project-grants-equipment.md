# DEAD: Sweden: Knut and Alice Wallenberg Foundation project grants, then a lab-equipment tender

**Idea.** When the Wallenberg foundation gives a Swedish university a five-year project grant of SEK 20 to 40 million, that university soon tenders laboratory or scientific equipment.
**Rule.** If a Swedish university hosts a new Knut and Alice Wallenberg Foundation project grant, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the round is announced.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Knut and Alice Wallenberg Foundation: research project grant lists 2024 and 2026 (the call runs every second year)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.89 to 1.12, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 97% of random days are followed by one inside the window, so the best possible lift is 1.03 and the measured one is 1.00

| | |
|---|---|
| Signals | 60 in the file, 30 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 97%: 29 of 30 (95% interval 83% to 99%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 97%; n=30) |
| Baseline 2: matched organisations without the signal | 99% (38 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.89 to 1.12) |
| Lift over matched organisations | 0.98 (95% interval 0.89 to 1.08) |
| Lead time (signal to tender) | median 42.0 days; middle half 35.0 to 44.0; 100% at least 30 days ahead (n=29) |
| Real tenders in scope | 356; caught 216 (61%); missed 140 |
| Of those in Viran's dataset | 27 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 30 | 97% (29) | 38% (135 of 356) | 0.99 |
| balanced | 540 | 30 | 97% (29) | 61% (216 of 356) | 1.00 |
| wide | 730 | 30 | 100% (30) | 85% (304 of 356) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30 scoreable signals (need 30)
- PASS **hit rate**: 97%, 95% interval 83% to 99% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.89 to 1.12) over a baseline of 97%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.98 (95% interval 0.89 to 1.08) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-10-15: before 97% (29 of 30), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-15: before 97% (29 of 30), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 12 organisations in the signals, 12 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-15: Karolinska Institutet, KAW project grant 2024, SEK 34,000,000 over five years: New chronic pain mechanisms: Spatiotemporal dynamics of dysregulated proteins in inflammatory pain (KAW-P2024-12). [source](https://kaw.wallenberg.org/en/press/sek-835-million-grants-30-excellent-research-projects)  
  **Predicted** If a Swedish university hosts a new Knut and Alice Wallenberg Foundation project grant, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the round is announced. Window closes 2026-04-08.  
  **Happened** 2024-11-26, 42 days later: Karolinska Institutet, System For Measuring Binding Kinetics Directly To Cells. [ted:720121-2024](https://ted.europa.eu/en/notice/-/detail/720121-2024)
- **Saw** 2024-10-15: Stockholms universitet, KAW project grant 2024, SEK 25,000,000 over five years: Rewriting Cosmic Reionization with Next-Generation Early Universe Observations (KAW-P2024-25). [source](https://kaw.wallenberg.org/en/press/sek-835-million-grants-30-excellent-research-projects)  
  **Predicted** If a Swedish university hosts a new Knut and Alice Wallenberg Foundation project grant, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the round is announced. Window closes 2026-04-08.  
  **Happened** 2024-11-19, 35 days later: Stockholms universitet, Cryostat. [ted:705120-2024](https://ted.europa.eu/en/notice/-/detail/705120-2024)
- **Saw** 2024-10-15: Lunds universitet, KAW project grant 2024, SEK 35,000,000 over five years: Neoantigen discovery with cellular reprogramming (KAW-P2024-14). [source](https://kaw.wallenberg.org/en/press/sek-835-million-grants-30-excellent-research-projects)  
  **Predicted** If a Swedish university hosts a new Knut and Alice Wallenberg Foundation project grant, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the round is announced. Window closes 2026-04-08.  
  **Happened** 2024-11-28, 44 days later: Lunds universitet, A field monitoring and control system based on probes using the nuclear magnetic resonance (NMR) technique. [ted:727283-2024](https://ted.europa.eu/en/notice/-/detail/727283-2024)
- **Saw** 2024-10-15: Uppsala universitet, KAW project grant 2024, SEK 26,000,000 over five years: CLUPEA -unravelling molecular mechanisms behind adaptation to environmental heterogeneity and change (KAW-P2024-05). [source](https://kaw.wallenberg.org/en/press/sek-835-million-grants-30-excellent-research-projects)  
  **Predicted** If a Swedish university hosts a new Knut and Alice Wallenberg Foundation project grant, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the round is announced. Window closes 2026-04-08.  
  **Happened** 2024-11-18, 34 days later: Uppsala universitet, AI-fuelled wide field microscope. [ted:702627-2024](https://ted.europa.eu/en/notice/-/detail/702627-2024)
- **Saw** 2024-10-15: Chalmers Tekniska Högskola Aktiebolag, KAW project grant 2024, SEK 25,000,000 over five years: From Atoms to Devices: Understanding Interface Phenomena for Better Perovskite Optoelectronics (KAW-P2024-26). [source](https://kaw.wallenberg.org/en/press/sek-835-million-grants-30-excellent-research-projects)  
  **Predicted** If a Swedish university hosts a new Knut and Alice Wallenberg Foundation project grant, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the round is announced. Window closes 2026-04-08.  
  **Happened** 2024-12-17, 63 days later: Chalmers Tekniska Högskola Aktiebolag, Arbitrary shape laser based micromachining system. [ted:771551-2024](https://ted.europa.eu/en/notice/-/detail/771551-2024)

Signals with no tender (false alarms): 2024-10-15 Naturhistoriska riksmuseet (KAW-P2024-08).
Tenders with no signal (misses): [ted:783792-2026](https://ted.europa.eu/en/notice/-/detail/783792-2026) 2026-11-11; [ted:785149-2026](https://ted.europa.eu/en/notice/-/detail/785149-2026) 2026-11-11; [ted:775760-2026](https://ted.europa.eu/en/notice/-/detail/775760-2026) 2026-11-09.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
