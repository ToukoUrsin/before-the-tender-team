# DEAD: Germany: Frankfurt am Main investment programme lines that name a school and hold money for it

**Idea.** The city publishes its whole investment programme as open data: one line per named measure with the money per year. A school line with money in the current or the next budget year should be followed by a works or design call naming the school.
**Rule.** If the city's investment programme names a school and holds money for it in the current or the next budget year, expect a works or design call (CPV 45 or 71) from the city naming that school within 548 days of the day the list was public.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Stadt Frankfurt am Main, Haushaltsplan 2024/2025 Investitionsprogramm (open data CSV)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.40, interval 0.12 to 1.31, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 55 in the file, 55 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.5%: 3 of 55 (95% interval 1.9% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 5.5%; n=55) |
| Baseline 2: matched organisations without the signal | 0.4% (5 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 0.40 (95% interval 0.12 to 1.31) |
| Lift over matched organisations | 5.00 (95% interval 0.39 to 63.36) |
| Lead time (signal to tender) | median 196.0 days; middle half 111.5 to 246.0; 67% at least 30 days ahead (n=3) |
| Real tenders in scope | 321; caught 8 (2.5%); missed 313 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 55 | 1.8% (1) | 1.2% (4 of 321) | 0.30 |
| balanced | 365 | 55 | 5.5% (3) | 2.5% (8 of 321) | 0.40 |
| wide | 548 | 55 | 9.1% (5) | 5.0% (16 of 321) | 0.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55 scoreable signals (need 30)
- FAIL **hit rate**: 5.5%, 95% interval 1.9% to 15% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.40 (95% interval 0.12 to 1.31) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.39 to 63.36) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 196.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-05-14: before 5.5% (3 of 55), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-14: before 5.5% (3 of 55), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-14: Stadt Frankfurt am Main, Investitionsprogramm line 5.002484: Julius-Leber-Schule AS, Umbau und Sanierung der Seilerstr. 36 (steuerliche Abrechnung BgA GB 1041 = Proj.def. 5.009050) | Soll 2025 1664000, Plan 2026 1754000. [source](https://offenedaten.frankfurt.de/dcat/dataset/de-he-frankfurtam-haushaltsplan_20242025_investitionsprogramm)  
  **Predicted** If the city's investment programme names a school and holds money for it in the current or the next budget year, expect a works or design call (CPV 45 or 71) from the city naming that school within 548 days of the day the list was public. Window closes 2026-05-14.  
  **Happened** 2025-11-26, 196 days later: Amt für Bau und Immobilien, Außenstelle-Julius-Leber-Schule_Lüftungsinstallation. [ted:783230-2025](https://ted.europa.eu/en/notice/-/detail/783230-2025)
- **Saw** 2025-05-14: Stadt Frankfurt am Main, Investitionsprogramm line 5.008268: Gymnasium R?merhof, Neubau am endg?ltigen Standort  (s. auch Proj. def. 5.010624 -steuerliche Abrechnung BgA GB 1041- u. 5.010659 -Cafeteria-) | Soll 2025 10000000, Plan 2026 5000000. [source](https://offenedaten.frankfurt.de/dcat/dataset/de-he-frankfurtam-haushaltsplan_20242025_investitionsprogramm)  
  **Predicted** If the city's investment programme names a school and holds money for it in the current or the next budget year, expect a works or design call (CPV 45 or 71) from the city naming that school within 548 days of the day the list was public. Window closes 2026-05-14.  
  **Happened** 2025-06-10, 27 days later: Stadt Frankfurt am Main - Amt für Bau und Immobilien, Neubau Gymnasium Römerhof Erschließung. [ted:371326-2025](https://ted.europa.eu/en/notice/-/detail/371326-2025)
- **Saw** 2025-05-14: Stadt Frankfurt am Main, Investitionsprogramm line 5.007223: Schule am Hang, Gesamtsanierung und Erweiterung inkl. Abriss und Auslagerung und Neubau einer zweiten Turnhalle  (BgA Vereinsnutzung Sporthallen = Proj.def. 5.009153, Cafeteria = 5.009847) | Soll 2025 4000000, Plan 2026 3000000. [source](https://offenedaten.frankfurt.de/dcat/dataset/de-he-frankfurtam-haushaltsplan_20242025_investitionsprogramm)  
  **Predicted** If the city's investment programme names a school and holds money for it in the current or the next budget year, expect a works or design call (CPV 45 or 71) from the city naming that school within 548 days of the day the list was public. Window closes 2026-05-14.  
  **Happened** 2026-03-06, 296 days later: Stadt Frankfurt am Main - Amt für Bau und Immobilien, Küchentechnik Schule am Hang. [ted:158329-2026](https://ted.europa.eu/en/notice/-/detail/158329-2026)

Signals with no tender (false alarms): 2025-05-14 Stadt Frankfurt am Main; 2025-05-14 Stadt Frankfurt am Main; 2025-05-14 Stadt Frankfurt am Main.
Tenders with no signal (misses): [ted:808005-2026](https://ted.europa.eu/en/notice/-/detail/808005-2026) 2026-11-20; [ted:800747-2026](https://ted.europa.eu/en/notice/-/detail/800747-2026) 2026-11-18; [ted:796995-2026](https://ted.europa.eu/en/notice/-/detail/796995-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
