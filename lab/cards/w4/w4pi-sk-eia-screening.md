# PARTIAL: Slovakia: decision from the EIA screening procedure (rozhodnutie zo zisťovacieho konania) for a project of a public buyer, then its works tender for the same named scheme

**Idea.** When a Slovak public body (motorway company, railways, road administration, region, city, water company, utility) has the screening decision (rozhodnutie zo zisťovacieho konania) of its project published in the national EIA register, the works tender for the same named scheme follows.
**Rule.** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-10-17: before 17% (44 of 264), after 6.2% (7 of 113))

| | |
|---|---|
| Signals | 489 in the file, 377 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 51 of 377 (95% interval 10% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 14%; n=314) |
| Baseline 2: matched organisations without the signal | 0% (100 control organisations) |
| Same organisations, same length of time just before the signal | 4.5% |
| Lift over random days | 3.73 (95% interval 1.99 to 6.99) |
| Lift over matched organisations | 103.00 (95% interval 6.38 to 1662.97) |
| Lead time (signal to tender) | median 293.0 days; middle half 181.5 to 399.0; 98% at least 30 days ahead (n=51) |
| Real tenders in scope | 2539; caught 121 (4.8%); missed 2418 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 444 | 9.0% (40) | 2.5% (64 of 2539) | 2.81 |
| balanced | 730 | 377 | 14% (51) | 4.8% (121 of 2539) | 3.73 |
| wide | 1095 | 275 | 17% (48) | 6.4% (162 of 2539) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 377 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 10% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.73 (95% interval 1.99 to 6.99) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 103.00 (95% interval 6.38 to 1662.97) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 293.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-17: before 17% (44 of 264), after 6.2% (7 of 113)

## Leakage
- Signals with any linked tender: 72. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-17: before 17% (44 of 264), after 6.2% (7 of 113). Does not hold.

## Organisations
- 175 organisations in the signals, 175 found as buyers in the corpus (25 exact name, 0 by name inside name, 0 by key words, 150 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-01: Slovenská správa ciest, I/66 - 083 Podspády most (164071). [source](https://www.enviroportal.sk/eia/detail/i-66-083-podspady-most)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-04-01.  
  **Happened** 2023-01-04, 643 days later: Slovenská správa ciest, I/66-083 Podspády most. [ted:5150-2023](https://ted.europa.eu/en/notice/-/detail/5150-2023)
- **Saw** 2021-04-15: Železnice Slovenskej republiky, „ŽSR, ŽST Dvory nad Žitavou rekonštrukcia výhybiek č. 14, 15, 16, 17, 18, 19, 20“ - Oznámenie o zmene navrhovanej činnosti (164671). [source](https://www.enviroportal.sk/eia/detail/-zsr-zst-dvory-nad-zitavou-rekonstrukcia-vyhybiek-c-14-15-16-17-18-19-)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-04-15.  
  **Happened** 2021-10-13, 181 days later: Železnice Slovenskej republiky, ŽSR, ŽST Dvory nad Žitavou,  rekonštrukcia výhybiek č. 14, 15, 16, 17, 18, 19, 20. [ted:520330-2021](https://ted.europa.eu/en/notice/-/detail/520330-2021)
- **Saw** 2022-03-03: Západoslovenská vodárenská spoločnosť, a.s., Kolárovo – obnova a dobudovanie kanalizácie (165815). [source](https://www.enviroportal.sk/eia/detail/kolarovo-obnova-dobudovanie-kanalizacie)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2024-03-02.  
  **Happened** 2022-12-21, 293 days later: Západoslovenská vodárenská spoločnosť, a.s., Kolárovo - dobudovanie kanalizácie a intenzifikácia ČOV. [ted:712973-2022](https://ted.europa.eu/en/notice/-/detail/712973-2022)
- **Saw** 2023-06-15: BB - TRADE, s.r.o., Modernizácia prekladiskového terminálu INTERPORT v Haniske pri Košiciach (167782). [source](https://www.enviroportal.sk/eia/detail/modernizacia-prekladiskoveho-terminalu-interport-v-haniske-pri-kosicia)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-06-14.  
  **Happened** 2024-07-10, 391 days later: BB - TRADE, s.r.o., Výber zhotoviteľa na stavbe „Modernizácia prekladiskového terminálu INTERPORT v Haniske pri Košiciach“. [ted:412501-2024](https://ted.europa.eu/en/notice/-/detail/412501-2024)
- **Saw** 2024-10-07: Slovenská správa ciest, Cesta I/65 Stará Kremnička – Protihluková stena (169439). [source](https://www.enviroportal.sk/eia/detail/cesta-i-65-stara-kremnicka-protihlukova-stena)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-10-07.  
  **Happened** 2024-12-23, 77 days later: Slovenská správa ciest, I/65 Stará Kremnička – rekonštrukcia mostov  (most ev. č. 65 – 059 a most ev. č. 65 – 060). [ted:790379-2024](https://ted.europa.eu/en/notice/-/detail/790379-2024)

Signals with no tender (false alarms): 2021-01-04 Slovenská správa ciest (161055); 2022-04-28 MARIANUM - Pohrebníctvo mesta Bratislavy (165884); 2023-10-05 Obec Kračúnovce (167525).
Tenders with no signal (misses): [ted:824625-2026](https://ted.europa.eu/en/notice/-/detail/824625-2026) 2026-11-27; [ted:826099-2026](https://ted.europa.eu/en/notice/-/detail/826099-2026) 2026-11-27; [ted:826323-2026](https://ted.europa.eu/en/notice/-/detail/826323-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
