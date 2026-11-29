# DEAD: Norway: advisory notices on Doffin that are never sent to TED

**Idea.** A Norwegian buyer posts an advisory notice (veiledende kunngjøring: plan, market dialogue, request for information) on Doffin only; the call for competition follows from the same buyer.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: DEAD.** these organisations publish such a tender anyway: 67% of random days are followed by one inside the window, so the best possible lift is 1.50 and the measured one is 1.16

| | |
|---|---|
| Signals | 1454 in the file, 1018 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 788 of 1018 (95% interval 75% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 67% (organisation level; after the signal: 77%; n=1018) |
| Baseline 2: matched organisations without the signal | 29% (288 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 1.16 (95% interval 1.10 to 1.22) |
| Lift over matched organisations | 2.65 (95% interval 2.39 to 2.93) |
| Lead time (signal to tender) | median 44.0 days; middle half 13.0 to 107.0; 60% at least 30 days ahead (n=788) |
| Real tenders in scope | 33097; caught 6371 (19%); missed 26726 |
| Of those in Viran's dataset | 874 in scope, 213 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1236 | 68% (845) | 14% (4648 of 33097) | 1.25 |
| balanced | 365 | 1018 | 77% (788) | 19% (6371 of 33097) | 1.16 |
| wide | 540 | 850 | 80% (684) | 23% (7521 of 33097) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1018 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 75% to 80% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.16 (95% interval 1.10 to 1.22) over a baseline of 67%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.65 (95% interval 2.39 to 2.93) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 44.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-18: before 75% (535 of 712), after 83% (253 of 306)

## Leakage
- Signals with any linked tender: 1107. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 125 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-18: before 75% (535 of 712), after 83% (253 of 306). Holds.

## Organisations
- 374 organisations in the signals, 370 found as buyers in the corpus (107 exact name, 1 by name inside name, 0 by key words, 262 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-16: Gjøvikregionen - Anskaffelser, 223045 Omsorgstilbud enkeltbruker ØTK, intensjonskunngjøring (2023-100991). [source](https://doffin.no/notices/2023-100991)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2024-11-15.  
  **Happened** 2024-05-24, 190 days later: Gjøvikregionen - Anskaffelser, 223098 Bo og omsorgstjeneste for enkeltbruker Søndre Land kommune. [doffin:2024-107650](https://doffin.no/notices/2024-107650)
- **Saw** 2024-03-16: Sandnes kommune, Markedsundersøkelse: Rammeavtaler areal og teknisk planlegging (2024-103959). [source](https://doffin.no/notices/2024-103959)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2025-03-16.  
  **Happened** 2024-04-29, 44 days later: Sandnes kommune, Framework agreements for consultancy services: General planning/regulation, detailed development plan and technical planning.. [ted:254256-2024](https://ted.europa.eu/en/notice/-/detail/254256-2024)
- **Saw** 2025-03-11: Trondheim kommune, Invitasjon til dialog - anskaffelse av elektronisk stoffkartotek Innkjøpstjenesten - Oppdrag (2025-103734). [source](https://doffin.no/notices/2025-103734)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2026-03-11.  
  **Happened** 2025-03-24, 13 days later: Trondheim kommune, Framework agreement RPA consultancy services 2025. [ted:187779-2025](https://ted.europa.eu/en/notice/-/detail/187779-2025)
- **Saw** 2025-07-12: Politiets fellestjenester, Markedsundersøkelse for rørlegger og elektrikertjenester (2025-111053). [source](https://doffin.no/notices/2025-111053)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2026-07-12.  
  **Happened** 2025-10-27, 107 days later: Politiets fellestjenester, Services connected to the cooling and ventilation system.. [ted:706403-2025](https://ted.europa.eu/en/notice/-/detail/706403-2025)
- **Saw** 2025-08-22: AVINOR AS, Avinor Flysikring (ANS) – T-192865 – Anskaffelse av simulatorsystem (2025-112091). [source](https://doffin.no/notices/2025-112091)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition in the same CPV group (first 3 digits) on Doffin or TED within 365 days. Window closes 2026-08-22.  
  **Happened** 2025-08-25, 3 days later: AVINOR AS, RFI Avinor Flysikring (ANS) – T-192865 - Procurement of a simulator system. [ted:553765-2025](https://ted.europa.eu/en/notice/-/detail/553765-2025)

Signals with no tender (false alarms): 2023-01-09 TRØNDELAG FYLKESKOMMUNE (2023-680953); 2023-09-25 Stad kommune (2023-339454); 2024-10-22 Troms fylkeskommune (2024-115015).
Tenders with no signal (misses): [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28; [doffin:2026-118475](https://doffin.no/notices/2026-118475) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-national-competitions.jsonl (15212 tenders). Thresholds: lab/bench.py, top of file.
