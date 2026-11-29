# PARTIAL: NL: water board or province, dike reinforcement plan, step "on display" (Waterschapsblad and Provinciaal blad)

**Idea.** When a Dutch water board or province announces in the Waterschapsblad and Provinciaal blad that a dike reinforcement plan (projectplan Waterwet / projectbesluit) reaches the step where the draft is put on public display (ontwerp, ter inzage), a works call for tenders from the body that builds it, naming the same project, follows.
**Rule.** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Officiele bekendmakingen (Waterschapsblad and Provinciaal blad), search service SRU of the national repository, open, no key

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 6.2% to 20% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 3.40 (95% interval 0.86 to 13.37) over a baseline of 3.0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 19.00 (95% interval 1.12 to 320.91) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-11-16: before 13% (7 of 54), after 8.3% (2 of 24))

| | |
|---|---|
| Signals | 89 in the file, 78 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 9 of 78 (95% interval 6.2% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.0% (organisation level; after the signal: 12%; n=67) |
| Baseline 2: matched organisations without the signal | 0% (74 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.40 (95% interval 0.86 to 13.37) |
| Lift over matched organisations | 19.00 (95% interval 1.12 to 320.91) |
| Lead time (signal to tender) | median 119.0 days; middle half 56.0 to 266.0; 100% at least 30 days ahead (n=9) |
| Real tenders in scope | 788; caught 16 (2.0%); missed 772 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 89 | 12% (11) | 1.9% (15 of 788) | 7.17 |
| balanced | 730 | 78 | 12% (9) | 2.0% (16 of 788) | 3.40 |
| wide | 1095 | 67 | 10% (7) | 2.0% (16 of 788) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 78 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 6.2% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.40 (95% interval 0.86 to 13.37) over a baseline of 3.0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 19.00 (95% interval 1.12 to 320.91) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-11-16: before 13% (7 of 54), after 8.3% (2 of 24)

## Leakage
- Signals with any linked tender: 12. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-11-16: before 13% (7 of 54), after 8.3% (2 of 24). Does not hold.

## Organisations
- 28 organisations in the signals, 28 found as buyers in the corpus (28 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-10: Provincie Limburg, display: Kennisgeving inspraak ontwerp-projectplan, ontwerp-vergunningen, ontwerp-ontheffing, ontwerp-leggerwijziging en m.e.r.-beoordelingsbesluit dijkverbetering Nieuw Bergen (PRB-2021-1816). [source](https://zoek.officielebekendmakingen.nl/prb-2021-1816.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-03-10.  
  **Happened** 2022-02-11, 338 days later: Waterschap Limburg, Dijkversterking Nieuw Bergen. [ted:73363-2022](https://ted.europa.eu/en/notice/-/detail/73363-2022)
- **Saw** 2021-04-19: Hoogheemraadschap van Rijnland, display: Bekendmaking ontwerp projectplan kadeverbetering Hogedijk Aalsmeer fase II te Aalsmeer (WSB-2021-4624). [source](https://zoek.officielebekendmakingen.nl/wsb-2021-4624.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-04-19.  
  **Happened** 2021-05-21, 32 days later: Hoogheemraadschap van Rijnland, Kadeverbetering Aalsmeer 3 Hogedijk (deel 2) (DIG-12184). [ted:252618-2021](https://ted.europa.eu/en/notice/-/detail/252618-2021)
- **Saw** 2021-07-26: Provincie Gelderland, display: Terinzagelegging ontwerp projectplan Dijkversterking Stad Tiel (PRB-2021-6257). [source](https://zoek.officielebekendmakingen.nl/prb-2021-6257.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-07-26.  
  **Happened** 2021-09-20, 56 days later: Waterschap Rivierenland, Dijkversterking Stad Tiel. [ted:472529-2021](https://ted.europa.eu/en/notice/-/detail/472529-2021)
- **Saw** 2021-10-12: Hoogheemraadschap van Rijnland, display: Bekendmaking ontwerp projectplan kadeverbetering Kortsteekterweg te Alphen a/d Rijn (WSB-2021-12279). [source](https://zoek.officielebekendmakingen.nl/wsb-2021-12279.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-10-12.  
  **Happened** 2022-07-05, 266 days later: Hoogheemraadschap van Rijnland, Kadeverbetering Zuid- en Noordeinderpolder Kortsteekterweg (DIG-12700). [ted:360318-2022](https://ted.europa.eu/en/notice/-/detail/360318-2022)
- **Saw** 2023-12-08: Hoogheemraadschap De Stichtse Rijnlanden, display: Hoogheemraadschap De Stichtse Rijnlanden – Ter inzage ontwerp-Projectplan Dijk- en oeververbetering zuidoever GHIJ Willeskop (WSB-2023-15402). [source](https://zoek.officielebekendmakingen.nl/wsb-2023-15402.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2025-12-07.  
  **Happened** 2024-04-05, 119 days later: waterschap Hoogheemraadschap De Stichtse Rijnlanden, Kadeverbetering GHIJ Willeskop zuidzijde. [ted:200629-2024](https://ted.europa.eu/en/notice/-/detail/200629-2024)

Signals with no tender (false alarms): 2021-01-28 Hoogheemraadschap van Delfland (WSB-2021-941); 2021-10-20 Provincie Overijssel (PRB-2021-9633); 2022-11-16 Provincie Zuid-Holland (PRB-2022-13494).
Tenders with no signal (misses): [ted:826117-2026](https://ted.europa.eu/en/notice/-/detail/826117-2026) 2026-11-27; [ted:816041-2026](https://ted.europa.eu/en/notice/-/detail/816041-2026) 2026-11-24; [ted:812817-2026](https://ted.europa.eu/en/notice/-/detail/812817-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
