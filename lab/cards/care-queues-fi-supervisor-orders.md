# DEAD: Finland: the supervisor orders or fines a county over care queues

**Idea.** A wellbeing county ordered or fined for breaching the care guarantee has to buy care from outside quickly.
**Rule.** If the supervisor orders or fines a Finnish wellbeing county over care queues, expect a competition notice from that county for purchased health care (CPV 851 or 852, care wording) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Valvira (from 2026 Lupa- ja valvontavirasto) orders of 2024-03-20 and conditional fines of 2025-10-09 on wellbeing counties, as listed in the earlier run's rate script

**Verdict: DEAD.** these organisations publish such a tender anyway: 70% of random days are followed by one inside the window, so the best possible lift is 1.42 and the measured one is 1.36

| | |
|---|---|
| Signals | 26 in the file, 26 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 96%: 25 of 26 (95% interval 81% to 99%) |
| Baseline 1: same organisations, random days away from the signal's own window | 70% (organisation level; after the signal: 96%; n=26) |
| Baseline 2: matched organisations without the signal | 70% (10 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.36 (95% interval 1.04 to 1.77) |
| Lift over matched organisations | 1.36 (95% interval 1.04 to 1.78) |
| Lead time (signal to tender) | median 48.0 days; middle half 21.0 to 97.0; 64% at least 30 days ahead (n=25) |
| Real tenders in scope | 216; caught 134 (62%); missed 82 |
| Of those in Viran's dataset | 11 in scope, 4 caught |

## What to tune: how long we wait for the purchase
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 26 | 77% (20) | 19% (41 of 216) | 1.59 |
| balanced | 365 | 26 | 96% (25) | 62% (134 of 216) | 1.36 |
| wide | 540 | 15 | 100% (15) | 80% (172 of 216) | 1.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 26 scoreable signals (need 30)
- PASS **hit rate**: 96%, 95% interval 81% to 99% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.36 (95% interval 1.04 to 1.77) over a baseline of 70%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.36 (95% interval 1.04 to 1.78) over a baseline of 70%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-20: before 100% (15 of 15), after 91% (10 of 11)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-20: before 100% (15 of 15), after 91% (10 of 11). Holds.

## Organisations
- 15 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-20: Pohjois-Pohjanmaan hyvinvointialue, Valvira order of 2024-03-20 to Pohjois-Pohjanmaa wellbeing county: bring non-urgent specialised care within the legal waiting limit. [source](https://valvira.fi/)  
  **Predicted** If the supervisor orders or fines a Finnish wellbeing county over care queues, expect a competition notice from that county for purchased health care (CPV 851 or 852, care wording) within 365 days. Window closes 2025-03-20.  
  **Happened** 2024-05-07, 48 days later: Pohjois-Pohjanmaan hyvinvointialue, Vuokratyövoiman hankinta leikkaussalitoimintaan. [ted:269021-2024](https://ted.europa.eu/en/notice/-/detail/269021-2024)
- **Saw** 2024-03-20: Varsinais-Suomen hyvinvointialue, Valvira order of 2024-03-20 to Varsinais-Suomi wellbeing county: bring non-urgent specialised care within the legal waiting limit. [source](https://valvira.fi/)  
  **Predicted** If the supervisor orders or fines a Finnish wellbeing county over care queues, expect a competition notice from that county for purchased health care (CPV 851 or 852, care wording) within 365 days. Window closes 2025-03-20.  
  **Happened** 2024-03-29, 9 days later: Varsinais-Suomen hyvinvointialue, VARHA 7938/02.07.00.00/2024: Varsinais-Suomen hyvinvointialueen hammaslaboratoriopalvelut. [ted:189283-2024](https://ted.europa.eu/en/notice/-/detail/189283-2024)
- **Saw** 2024-03-20: Pohjois-Karjalan hyvinvointialue, Valvira order of 2024-03-20 to Pohjois-Karjala wellbeing county: bring non-urgent specialised care within the legal waiting limit. [source](https://valvira.fi/)  
  **Predicted** If the supervisor orders or fines a Finnish wellbeing county over care queues, expect a competition notice from that county for purchased health care (CPV 851 or 852, care wording) within 365 days. Window closes 2025-03-20.  
  **Happened** 2024-09-03, 167 days later: Pohjois-Karjalan hankintatoimi, Hammastekniset proteettiset työt, Siun sote. [ted:526190-2024](https://ted.europa.eu/en/notice/-/detail/526190-2024)
- **Saw** 2025-10-09: Pohjois-Pohjanmaan hyvinvointialue, Valvira conditional fine announced 2025-10-09 on Pohjois-Pohjanmaa wellbeing county for breaching the care guarantee. [source](https://valvira.fi/)  
  **Predicted** If the supervisor orders or fines a Finnish wellbeing county over care queues, expect a competition notice from that county for purchased health care (CPV 851 or 852, care wording) within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-10-30, 21 days later: Pohjois-Pohjanmaan hyvinvointialue, Seulontamammografian, vartalon alueen tietokonetomografian ja natiiviröntgentutkimuksien lausuntopalvelujen hankinta. [ted:716558-2025](https://ted.europa.eu/en/notice/-/detail/716558-2025)
- **Saw** 2025-10-09: Pohjois-Savon hyvinvointialue, Valvira conditional fine announced 2025-10-09 on Pohjois-Savo wellbeing county for breaching the care guarantee. [source](https://valvira.fi/)  
  **Predicted** If the supervisor orders or fines a Finnish wellbeing county over care queues, expect a competition notice from that county for purchased health care (CPV 851 or 852, care wording) within 365 days. Window closes 2026-10-09.  
  **Happened** 2026-01-14, 97 days later: Sansia Oy, Silmälasit, erityistyölasit, optisesti hiotut suojalasit ja näöntutkimukset. [ted:22793-2026](https://ted.europa.eu/en/notice/-/detail/22793-2026)

Signals with no tender (false alarms): 2025-10-09 Pohjois-Karjalan hyvinvointialue.
Tenders with no signal (misses): [ted:826098-2026](https://ted.europa.eu/en/notice/-/detail/826098-2026) 2026-11-27; [ted:813653-2026](https://ted.europa.eu/en/notice/-/detail/813653-2026) 2026-11-23; [ted:795902-2026](https://ted.europa.eu/en/notice/-/detail/795902-2026) 2026-11-16.

## Earlier claim
- {"where": "signals/proof/care-queues.md; signals/proof/care-queues/rate_fi.py", "n_signals": 26, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "fined counties do open purchased-care procedures soon after (best case 36 days), but counted over all Finnish TED notices they tendered no more after the fines than before, nor more than counties not fined; the signal says which specialties to watch, not whether a tender comes"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
