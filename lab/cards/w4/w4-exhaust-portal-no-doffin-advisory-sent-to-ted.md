# DEAD: Norway: advisory notices on Doffin that are also sent to TED (comparison)

**Idea.** The same kind of notice, but the buyer also sent it to TED, where it shows as a prior information notice.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: DEAD.** these organisations publish such a tender anyway: 69% of random days are followed by one inside the window, so the best possible lift is 1.45 and the measured one is 1.25

| | |
|---|---|
| Signals | 4714 in the file, 3374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 86%: 2895 of 3374 (95% interval 85% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 86%; n=3371) |
| Baseline 2: matched organisations without the signal | 25% (336 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.25 (95% interval 1.21 to 1.28) |
| Lift over matched organisations | 3.40 (95% interval 3.20 to 3.61) |
| Lead time (signal to tender) | median 45.0 days; middle half 10.0 to 111.0; 59% at least 30 days ahead (n=2895) |
| Real tenders in scope | 35365; caught 12325 (35%); missed 23040 |
| Of those in Viran's dataset | 927 in scope, 439 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4084 | 75% (3075) | 27% (9431 of 35365) | 1.29 |
| balanced | 365 | 3374 | 86% (2895) | 35% (12325 of 35365) | 1.25 |
| wide | 540 | 2844 | 89% (2534) | 39% (13626 of 35365) | 1.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3374 scoreable signals (need 30)
- PASS **hit rate**: 86%, 95% interval 85% to 87% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.25 (95% interval 1.21 to 1.28) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.40 (95% interval 3.20 to 3.61) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 85% (2003 of 2365), after 88% (892 of 1009)

## Leakage
- Signals with any linked tender: 4015. Tender on or before the signal (and none after): 0. Same procedure as the signal: 18. Share not ahead: 0.1%.
- Hits inside 7 days: 607 (21%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-28: before 85% (2003 of 2365), after 88% (892 of 1009). Holds.

## Organisations
- 660 organisations in the signals, 656 found as buyers in the corpus (200 exact name, 3 by name inside name, 0 by key words, 453 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-17: Stavanger kommune, Intensjonskunngjøring (2023-608630). [source](https://doffin.no/notices/2023-608630)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2024-01-17.  
  **Happened** 2023-01-27, 10 days later: Stavanger kommune, Framework agreement for holding questionnaires. [ted:55707-2023](https://ted.europa.eu/en/notice/-/detail/55707-2023)
- **Saw** 2023-03-21: Oslo kommune v/ Utviklings- og kompetanseetaten, Catering - Markedsundersøkelse (reservert kontrakt) (2023-649268). [source](https://doffin.no/notices/2023-649268)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2024-03-20.  
  **Happened** 2023-05-05, 45 days later: Oslo kommune v/ Utviklings- og kompetanseetaten, Co-purchasing contract for catering (reserved contract). [ted:269286-2023](https://ted.europa.eu/en/notice/-/detail/269286-2023)
- **Saw** 2024-01-30: AVINOR AS, RFI. Teknologiske løsninger for reisevaneundersøkelser (RVU) (2024-101255). [source](https://doffin.no/notices/2024-101255)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2025-01-29.  
  **Happened** 2024-08-19, 202 days later: AVINOR AS, Avinor AS - T-191419 - Procurement - Flight Inspection Services (Negotiated Procedure) (NO). [ted:496710-2024](https://ted.europa.eu/en/notice/-/detail/496710-2024)
- **Saw** 2024-03-13: STATSBYGG, RFI - Invitasjon til markedsdialog - 1105601 UiO Livsvitenskap brukerutstyr K907 H2O2 desinfeksjonsutstyr (2024-103738). [source](https://doffin.no/notices/2024-103738)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2025-03-13.  
  **Happened** 2024-07-02, 111 days later: STATSBYGG, 1105601 UiO Life Sciences user equipment K930.06.02 CO2 incubators. [ted:392260-2024](https://ted.europa.eu/en/notice/-/detail/392260-2024)
- **Saw** 2024-04-24: SYKEHUSINNKJØP HF, Høring av dokumenter - Hofteproteser til sykehusene i Helse Vest (2024-105955). [source](https://doffin.no/notices/2024-105955)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is also sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2025-04-24.  
  **Happened** 2024-04-26, 2 days later: SYKEHUSINNKJØP HF, ByggHgsd2020 BT2 – Anskaffelse av sikkerhetskabinett til Helse Fonna HF. [doffin:2024-106046](https://doffin.no/notices/2024-106046)

Signals with no tender (false alarms): 2023-01-03 Fredrikstad kommune (2023-601810); 2023-10-02 ARBEIDS- OG VELFERDSETATEN (2023-336982); 2024-12-13 Oslo Universitetssykehus HF (hovedenhet) (2024-117848).
Tenders with no signal (misses): [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28; [doffin:2026-118475](https://doffin.no/notices/2026-118475) 2026-11-28; [doffin:2026-118471](https://doffin.no/notices/2026-118471) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-national-competitions.jsonl (15212 tenders). Thresholds: lab/bench.py, top of file.
