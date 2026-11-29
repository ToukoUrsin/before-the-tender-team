# PARTIAL: NL: province, provincial integration plan, step "on display" (Provinciaal blad)

**Idea.** When a Dutch province announces in the Provinciaal blad that a provincial integration plan (inpassingsplan), project decision, or co-ordinated water-board project plan reaches the step where the draft is put on public display (ontwerp, ter inzage), a works call for tenders from the body that builds it, naming the same project, follows.
**Rule.** If a Dutch province announces that a provincial integration plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Officiele bekendmakingen (Provinciaal blad), search service SRU of the national repository, open, no key

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 6.0% to 21% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 3.40 (95% interval 0.87 to 13.28) over a baseline of 3.5%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 17.00 (95% interval 1.00 to 288.91) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-06-09: before 15% (7 of 48), after 4.8% (1 of 21))

| | |
|---|---|
| Signals | 79 in the file, 69 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 8 of 69 (95% interval 6.0% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 14%; n=57) |
| Baseline 2: matched organisations without the signal | 0% (55 control organisations) |
| Same organisations, same length of time just before the signal | 7.4% |
| Lift over random days | 3.40 (95% interval 0.87 to 13.28) |
| Lift over matched organisations | 17.00 (95% interval 1.00 to 288.91) |
| Lead time (signal to tender) | median 175.0 days; middle half 54.5 to 354.5; 88% at least 30 days ahead (n=8) |
| Real tenders in scope | 803; caught 16 (2.0%); missed 787 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 78 | 10% (8) | 1.5% (12 of 803) | 3.47 |
| balanced | 730 | 69 | 12% (8) | 2.0% (16 of 803) | 3.40 |
| wide | 1095 | 53 | 13% (7) | 2.0% (16 of 803) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 69 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 6.0% to 21% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.40 (95% interval 0.87 to 13.28) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 1.00 to 288.91) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 175.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-09: before 15% (7 of 48), after 4.8% (1 of 21)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-09: before 15% (7 of 48), after 4.8% (1 of 21). Does not hold.

## Organisations
- 22 organisations in the signals, 22 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-10: Provincie Limburg, display: Kennisgeving inspraak ontwerp-projectplan, ontwerp-vergunningen, ontwerp-ontheffing, ontwerp-leggerwijziging en m.e.r.-beoordelingsbesluit dijkverbetering Nieuw Bergen (PRB-2021-1816). [source](https://zoek.officielebekendmakingen.nl/prb-2021-1816.html)  
  **Predicted** If a Dutch province announces that a provincial integration plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-03-10.  
  **Happened** 2022-02-11, 338 days later: Waterschap Limburg, Dijkversterking Nieuw Bergen. [ted:73363-2022](https://ted.europa.eu/en/notice/-/detail/73363-2022)
- **Saw** 2021-04-07: Provincie Gelderland, display: Publicatie ontwerp projectplan Waterwet en ontwerpbesluiten Dijkverbetering Rijnkade (PRB-2021-2550). [source](https://zoek.officielebekendmakingen.nl/prb-2021-2550.html)  
  **Predicted** If a Dutch province announces that a provincial integration plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-04-07.  
  **Happened** 2022-05-16, 404 days later: Waterschap Rijn en IJssel, Dijkversterking Rijnkade Arnhem (HWBP 21A). [ted:258330-2022](https://ted.europa.eu/en/notice/-/detail/258330-2022)
- **Saw** 2021-09-30: Provincie Noord-Brabant, display: Kennisgeving ontwerp-projectplan Waterwet, inclusief m.e.r.-beoordeling, en ontwerp-besluiten omgevingsvergunning en ontheffing Wet natuurbescherming ten behoeve van het project Verbetering Regionale Keringen Mark, Dintel en Vliet, (PRB-2021-8631). [source](https://zoek.officielebekendmakingen.nl/prb-2021-8631.html)  
  **Predicted** If a Dutch province announces that a provincial integration plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-09-30.  
  **Happened** 2021-11-19, 50 days later: Waterschap Brabantse Delta, Verbeteringen regionale keringen Mark-Dintel-Vliet, deelgebied 1, 2 en 3. [ted:588732-2021](https://ted.europa.eu/en/notice/-/detail/588732-2021)
- **Saw** 2022-09-01: Provincie Zuid-Holland, display: Kennisgeving ontwerp projectplan oeververvanging T6 Noord – Oude Wetering, Woudwetering en Heimanswetering (PRB-2022-10451). [source](https://zoek.officielebekendmakingen.nl/prb-2022-10451.html)  
  **Predicted** If a Dutch province announces that a provincial integration plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2024-08-31.  
  **Happened** 2022-09-07, 6 days later: Provincie Zuid-Holland, Oeververvanging T6 Noord. [ted:486102-2022](https://ted.europa.eu/en/notice/-/detail/486102-2022)
- **Saw** 2024-09-26: Provincie Gelderland, display: Gedeputeerde Staten van Gelderland maken bekend dat zij de ontwerpbesluiten voor de dijkversterking Grebbedijk ter inzage leggen. (PRB-2024-14542). [source](https://zoek.officielebekendmakingen.nl/prb-2024-14542.html)  
  **Predicted** If a Dutch province announces that a provincial integration plan reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-09-26.  
  **Happened** 2025-01-03, 99 days later: Waterschap Vallei en Veluwe, Gebiedsontwikkeling Grebbedijk. [ted:3527-2025](https://ted.europa.eu/en/notice/-/detail/3527-2025)

Signals with no tender (false alarms): 2021-01-20 Provincie Zeeland (PRB-2021-298); 2022-04-21 Provincie Gelderland (PRB-2022-4555); 2023-06-09 Provincie Gelderland (PRB-2023-6519).
Tenders with no signal (misses): [ted:826117-2026](https://ted.europa.eu/en/notice/-/detail/826117-2026) 2026-11-27; [ted:816041-2026](https://ted.europa.eu/en/notice/-/detail/816041-2026) 2026-11-24; [ted:812817-2026](https://ted.europa.eu/en/notice/-/detail/812817-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
