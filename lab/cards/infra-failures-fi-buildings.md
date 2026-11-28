# PARTIAL: Finland: a public building has to be vacated (indoor air, structure, fire)

**Idea.** When a Finnish public building is declared unusable, its owner tenders temporary modular premises and then the repair or replacement.
**Rule.** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Finnish news (Yle, Kaleva), city indoor-air bulletins, condition surveys and board items

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (11 scoreable signals (need 30)); fails: hit rate (91%, 95% interval 62% to 98% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.82 (95% interval 0.97 to 3.41) over a baseline of 48%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.23 (95% interval 1.07 to 4.67) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-01-27: before 100% (8 of 8), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 14 in the file, 11 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 91%: 10 of 11 (95% interval 62% to 98%) |
| Baseline 1: same organisations, random days away from the signal's own window | 48% (organisation level; after the signal: 91%; n=11) |
| Baseline 2: matched organisations without the signal | 38% (24 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 1.82 (95% interval 0.97 to 3.41) |
| Lift over matched organisations | 2.23 (95% interval 1.07 to 4.67) |
| Lead time (signal to tender) | median 199.5 days; middle half 178.0 to 313.5; 100% at least 30 days ahead (n=10) |
| Real tenders in scope | 29; caught 19 (66%); missed 10 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the premises tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 13 | 23% (3) | 24% (7 of 29) | 1.01 |
| balanced | 365 | 11 | 91% (10) | 66% (19 of 29) | 1.82 |
| wide | 600 | 9 | 100% (9) | 86% (25 of 29) | 1.54 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 11 scoreable signals (need 30)
- FAIL **hit rate**: 91%, 95% interval 62% to 98% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.82 (95% interval 0.97 to 3.41) over a baseline of 48%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.23 (95% interval 1.07 to 4.67) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 14 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 199.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-27: before 100% (8 of 8), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-27: before 100% (8 of 8), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-01: Salon kaupunki, Torikatu daycare: wet base floor, microbial damage (indoor-air bulletin). [source](https://salo.fi/wp-content/uploads/2022/12/2022-12-01-Torikadun-paivakoti-Torikatu-11-sisailmatiedote.pdf)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2023-12-01.  
  **Happened** 2023-06-16, 197 days later: Salon kaupunki, Armfeltin koulun väistötilojen hankinta. [ted:356571-2023](https://ted.europa.eu/en/notice/-/detail/356571-2023)
- **Saw** 2023-03-20: Turun kaupunki, Varissuo school to temporary premises, modular solution as quickly as possible (city board item). [source](https://ah.turku.fi/kh/2023/0320007p/Images/2207422.pdf)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2024-03-19.  
  **Happened** 2023-11-06, 231 days later: Turun kaupunki, Varissuon koulun väistötilat, Talvitie 10, 20610 Turku. [ted:673721-2023](https://ted.europa.eu/en/notice/-/detail/673721-2023)
- **Saw** 2023-12-12: Etelä-Karjalan hyvinvointialue, Armila health station, Lappeenranta: staff symptoms, renovation not economically sensible. [source](https://yle.fi/a/74-20064613)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2024-12-11.  
  **Happened** 2024-06-06, 177 days later: Etelä-Karjalan hyvinvointialue, Etelä-Karjalan hyvinvointialue, tilaelementtien hankinta. [ted:333468-2024](https://ted.europa.eu/en/notice/-/detail/333468-2024)
- **Saw** 2025-01-27: Turun kaupunki, Pansio school condition report. [source](https://www.turku.fi/sites/default/files/document/pansion-koulu-raportti-27.1.2025.pdf)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2026-01-27.  
  **Happened** 2026-01-19, 357 days later: Turun kaupunki, Turun Lyseon ja Rieskalähteen koulujen lisätilat, Paltankatu 2. [ted:35279-2026](https://ted.europa.eu/en/notice/-/detail/35279-2026)
- **Saw** 2025-03-12: Sastamalan kaupunki, Muistola school: indoor-air symptoms, temporary premises sought urgently. [source](https://yle.fi/a/74-20149227)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-04-17, 36 days later: Sastamalan kaupunki, Muistolan koulun väistötilat. [ted:254194-2025](https://ted.europa.eu/en/notice/-/detail/254194-2025)

Signals with no tender (false alarms): 2025-09-25 Kristiinankaupungin kaupunki.
Tenders with no signal (misses): [ted:580084-2026](https://ted.europa.eu/en/notice/-/detail/580084-2026) 2026-08-21; [ted:93971-2026](https://ted.europa.eu/en/notice/-/detail/93971-2026) 2026-02-10; [ted:60530-2026](https://ted.europa.eu/en/notice/-/detail/60530-2026) 2026-01-27.

## Earlier claim
- {"where": "signals_summary.csv row infra-failures; infra-failures.md", "n_signals": null, "hit_rate": null, "median_lead_days": 189, "baseline": null, "verdict": "PARTIAL", "text": "9 hard pairs, lead 36-578 days, median 189; backward: 10 of 12 failure-caused TED temporary-premises procedures had a prior public signal; forward rate not measured"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
