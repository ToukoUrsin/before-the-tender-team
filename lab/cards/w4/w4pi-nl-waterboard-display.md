# PARTIAL: NL: water board, project plan under the Water Act, step "on display" (Waterschapsblad)

**Idea.** When a Dutch water board announces in the Waterschapsblad that a project plan under the Water Act (projectplan Waterwet) or project decision (projectbesluit) reaches the step where the draft is put on public display (ontwerp, ter inzage), a works call for tenders from the body that builds it, naming the same project, follows.
**Rule.** If a Dutch water board announces that a project plan under the Water Act reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Officiele bekendmakingen (Waterschapsblad), search service SRU of the national repository, open, no key

**Verdict: PARTIAL.** fails: hit rate (4.4%, 95% interval 2.7% to 7.1% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.82 (95% interval 1.08 to 7.35) over a baseline of 1.8%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 353 in the file, 342 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.4%: 15 of 342 (95% interval 2.7% to 7.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.8% (organisation level; after the signal: 5.3%; n=284) |
| Baseline 2: matched organisations without the signal | 0% (67 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 2.82 (95% interval 1.08 to 7.35) |
| Lift over matched organisations | 31.00 (95% interval 1.86 to 516.06) |
| Lead time (signal to tender) | median 167.0 days; middle half 102.5 to 258.5; 93% at least 30 days ahead (n=15) |
| Real tenders in scope | 523; caught 22 (4.2%); missed 501 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 353 | 4.5% (16) | 3.6% (19 of 523) | 4.01 |
| balanced | 730 | 342 | 4.4% (15) | 4.2% (22 of 523) | 2.82 |
| wide | 1095 | 307 | 3.6% (11) | 4.6% (24 of 523) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 342 scoreable signals (need 30)
- FAIL **hit rate**: 4.4%, 95% interval 2.7% to 7.1% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.82 (95% interval 1.08 to 7.35) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.86 to 516.06) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 167.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-14: before 2.5% (6 of 239), after 8.7% (9 of 103)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-02-14: before 2.5% (6 of 239), after 8.7% (9 of 103). Holds.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-11: Waterschap Limburg, display: Kennisgeving inspraak ontwerp-projectplan, ontwerp-vergunningen, ontwerp-ontheffing, ontwerp-leggerwijziging en m.e.r.-beoordelingsbesluit dijkverbetering Nieuw Bergen (WSB-2021-2846). [source](https://zoek.officielebekendmakingen.nl/wsb-2021-2846.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-03-11.  
  **Happened** 2022-02-11, 337 days later: Waterschap Limburg, Dijkversterking Nieuw Bergen. [ted:73363-2022](https://ted.europa.eu/en/notice/-/detail/73363-2022)
- **Saw** 2021-04-19: Hoogheemraadschap van Rijnland, display: Bekendmaking ontwerp projectplan kadeverbetering Hogedijk Aalsmeer fase II te Aalsmeer (WSB-2021-4624). [source](https://zoek.officielebekendmakingen.nl/wsb-2021-4624.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-04-19.  
  **Happened** 2021-05-21, 32 days later: Hoogheemraadschap van Rijnland, Kadeverbetering Aalsmeer 3 Hogedijk (deel 2) (DIG-12184). [ted:252618-2021](https://ted.europa.eu/en/notice/-/detail/252618-2021)
- **Saw** 2022-06-23: Waterschap Limburg, display: Kennisgeving inspraak ontwerp-projectplan, ontwerp-omgevingsvergunning, ontwerp-leggerwijziging en m.e.r.-beoordelingsbesluit dijkverbetering Belfeld (WSB-2022-7150). [source](https://zoek.officielebekendmakingen.nl/wsb-2022-7150.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2024-06-22.  
  **Happened** 2023-03-01, 251 days later: Waterschap Limburg, Dijkversterking Belfeld. [ted:125029-2023](https://ted.europa.eu/en/notice/-/detail/125029-2023)
- **Saw** 2023-11-29: Waterschap Aa en Maas, display: Ontwerp-projectplan Herinrichting Lage Raam (WSB-2023-14838). [source](https://zoek.officielebekendmakingen.nl/wsb-2023-14838.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2025-11-28.  
  **Happened** 2024-05-14, 167 days later: Waterschap Aa en Maas, Herinrichting Lage Raam en Hooge Raam / Halsche Beek. [ted:282216-2024](https://ted.europa.eu/en/notice/-/detail/282216-2024)
- **Saw** 2024-09-26: Waterschap Vallei en Veluwe, display: Kennisgeving terinzagelegging ontwerp-projectbesluit dijkversterking Grebbedijk (WSB-2024-20275). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-20275.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-09-26.  
  **Happened** 2025-01-03, 99 days later: Waterschap Vallei en Veluwe, Gebiedsontwikkeling Grebbedijk. [ted:3527-2025](https://ted.europa.eu/en/notice/-/detail/3527-2025)

Signals with no tender (false alarms): 2021-01-12 Waterschap Aa en Maas (WSB-2021-283); 2021-11-11 Waterschap Zuiderzeeland (WSB-2021-13794); 2023-01-09 Hoogheemraadschap van Schieland en de Krimpenerwaard (WSB-2023-205).
Tenders with no signal (misses): [ted:826117-2026](https://ted.europa.eu/en/notice/-/detail/826117-2026) 2026-11-27; [ted:816041-2026](https://ted.europa.eu/en/notice/-/detail/816041-2026) 2026-11-24; [ted:808040-2026](https://ted.europa.eu/en/notice/-/detail/808040-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
