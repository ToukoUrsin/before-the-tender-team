# PARTIAL: Slovakia: EIA screening decision for a project of the motorway company, the railways or the road administration, then its works tender for the same named scheme

**Idea.** Variant of the screening-decision signal restricted to the three state road and rail bodies.
**Rule.** If the Slovak motorway company, the railways or the state road administration has the screening decision of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-09-13: before 38% (32 of 85), after 8.1% (3 of 37))

| | |
|---|---|
| Signals | 132 in the file, 122 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 35 of 122 (95% interval 21% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.8% (organisation level; after the signal: 30%; n=108) |
| Baseline 2: matched organisations without the signal | 0.2% (8 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 2.93 (95% interval 1.56 to 5.48) |
| Lift over matched organisations | 50.71 (95% interval 4.83 to 533.04) |
| Lead time (signal to tender) | median 284.0 days; middle half 179.0 to 412.5; 97% at least 30 days ahead (n=35) |
| Real tenders in scope | 372; caught 54 (15%); missed 318 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 131 | 19% (25) | 9.1% (34 of 372) | 3.08 |
| balanced | 730 | 122 | 29% (35) | 15% (54 of 372) | 2.93 |
| wide | 1095 | 91 | 38% (35) | 19% (69 of 372) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 122 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 21% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.93 (95% interval 1.56 to 5.48) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 50.71 (95% interval 4.83 to 533.04) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 284.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-13: before 38% (32 of 85), after 8.1% (3 of 37)

## Leakage
- Signals with any linked tender: 44. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-13: before 38% (32 of 85), after 8.1% (3 of 37). Does not hold.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 3 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-01: Slovenská správa ciest, I/66 - 083 Podspády most (164071). [source](https://www.enviroportal.sk/eia/detail/i-66-083-podspady-most)  
  **Predicted** If the Slovak motorway company, the railways or the state road administration has the screening decision of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-04-01.  
  **Happened** 2023-01-04, 643 days later: Slovenská správa ciest, I/66-083 Podspády most. [ted:5150-2023](https://ted.europa.eu/en/notice/-/detail/5150-2023)
- **Saw** 2021-04-26: Slovenská správa ciest, Modernizácia vybraných úsekov ciest I. triedy v TT a NR kraji, I. etapa - I/63 Tôň – Zlatná na Ostrove (164656). [source](https://www.enviroportal.sk/eia/detail/modernizacia-vybranych-usekov-ciest-i-triedy-v-tt-nr-kraji-i-etapa-i-6-1)  
  **Predicted** If the Slovak motorway company, the railways or the state road administration has the screening decision of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-04-26.  
  **Happened** 2021-10-20, 177 days later: Slovenská správa ciest, I/63 Tôň – Zlatná na Ostrove. [ted:531959-2021](https://ted.europa.eu/en/notice/-/detail/531959-2021)
- **Saw** 2021-05-20: Slovenská správa ciest, Modernizácia vybraných úsekov ciest I. triedy v TT a NR kraji, I/51 Golianovo - Vráble (165232). [source](https://www.enviroportal.sk/eia/detail/modernizacia-vybranych-usekov-ciest-i-triedy-v-tt-nr-kraji-i-51-golian)  
  **Predicted** If the Slovak motorway company, the railways or the state road administration has the screening decision of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-05-20.  
  **Happened** 2021-07-16, 57 days later: Slovenská správa ciest, I/51 Golianovo – Vráble. [ted:358462-2021](https://ted.europa.eu/en/notice/-/detail/358462-2021)
- **Saw** 2021-12-02: Slovenská správa ciest, I/78 Oravská Jasenica - most 017 - oznámenie o zmene navrhovanej činnosti (165930). [source](https://www.enviroportal.sk/eia/detail/i-78-oravska-jasenica-most-017-oznamenie-o-zmene-navrhovanej-cinnosti)  
  **Predicted** If the Slovak motorway company, the railways or the state road administration has the screening decision of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-12-02.  
  **Happened** 2023-01-13, 407 days later: Slovenská správa ciest, I/78 Oravská Jasenica - most 017. [ted:24388-2023](https://ted.europa.eu/en/notice/-/detail/24388-2023)
- **Saw** 2022-11-03: Železnice Slovenskej republiky, ŽST Hronský Beňadik – z. Tekovská Breznica – ŽST Nová Baňa, rekonštrukcia dopravnej cesty (166920). [source](https://www.enviroportal.sk/eia/detail/zst-hronsky-benadik-z-tekovska-breznica-zst-nova-bana-rekonstrukcia-do)  
  **Predicted** If the Slovak motorway company, the railways or the state road administration has the screening decision of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2024-11-02.  
  **Happened** 2023-08-14, 284 days later: Železnice Slovenskej republiky, ŽST Hronský Beňadik - z. Tekovská Breznica – ŽST Nová Baňa, rekonštrukcia dopravnej cesty. [ted:494470-2023](https://ted.europa.eu/en/notice/-/detail/494470-2023)

Signals with no tender (false alarms): 2021-01-04 Slovenská správa ciest (161055); 2022-01-12 Slovenská správa ciest (166026); 2023-12-14 Železnice Slovenskej republiky (168498).
Tenders with no signal (misses): [ted:802102-2026](https://ted.europa.eu/en/notice/-/detail/802102-2026) 2026-11-18; [ted:782951-2026](https://ted.europa.eu/en/notice/-/detail/782951-2026) 2026-11-11; [ted:784027-2026](https://ted.europa.eu/en/notice/-/detail/784027-2026) 2026-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
