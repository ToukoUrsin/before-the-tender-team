# DEAD: A medical or laboratory tender ends with no winner, and the buyer then buys without a call

**Idea.** Hospitals and laboratories cannot wait for supplies; after a failed tender some buy directly.
**Rule.** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (medical CPV 33, laboratory CPV 38)

**Verdict: DEAD.** almost never followed by a tender: 2.8% of 6000, interval tops out at 3.2%

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.8%: 167 of 6000 (95% interval 2.4% to 3.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 2.8%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.0% (2400 control organisations) |
| Same organisations, same length of time just before the signal | 0.7% |
| Lift over random days | 10.04 (95% interval 6.08 to 16.58) |
| Lift over matched organisations | 72.83 (95% interval 19.83 to 267.42) |
| Lead time (signal to tender) | median 47.0 days; middle half 19.0 to 86.5; 64% at least 30 days ahead (n=167) |
| Real tenders in scope | 19595; caught 209 (1.1%); missed 19386 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 2.1% (128) | 0.8% (161 of 19595) | 11.21 |
| balanced | 180 | 6000 | 2.8% (167) | 1.1% (209 of 19595) | 10.04 |
| wide | 365 | 4611 | 3.0% (138) | 1.2% (232 of 19595) | 6.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 2.8%, 95% interval 2.4% to 3.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.04 (95% interval 6.08 to 16.58) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 72.83 (95% interval 19.83 to 267.42) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 5.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-07: before 2.8% (119 of 4203), after 2.7% (48 of 1797)

## Leakage
- Signals with any linked tender: 206. Tender on or before the signal (and none after): 0. Same procedure as the signal: 14. Share not ahead: 5.3%.
- Hits inside 7 days: 11 (6.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-10-07: before 2.8% (119 of 4203), after 2.7% (48 of 1797). Holds.

## Organisations
- 1915 organisations in the signals, 1915 found as buyers in the corpus (1915 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-18: Region Dalarna, Result notice, no winner in any lot (not stated): Plasmaferesinstrument. [source](https://ted.europa.eu/en/notice/-/detail/228650-2024)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-10-15.  
  **Happened** 2024-08-19, 123 days later: Region Dalarna, Plasmaferesinstrument inkl reagens och förbrukning. [tednc:495084-2024](https://ted.europa.eu/en/notice/-/detail/495084-2024)
- **Saw** 2025-07-09: Lotnicze Pogotowie Ratunkowe, Result notice, no winner in any lot (all tenders rejected): Zakup wraz z dostawą materiałów i środków medycznych, środków opatrunkowych oraz drobnego sprzętu medycznego dla Lotniczego Pogotowia Ratunkowego.. [source](https://ted.europa.eu/en/notice/-/detail/447405-2025)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-01-05.  
  **Happened** 2025-07-28, 19 days later: Lotnicze Pogotowie Ratunkowe, Zakup wraz z dostawą materiałów i środków medycznych, środków opatrunkowych oraz drobnego sprzętu medycznego dla Lotniczego Pogotowia Ratunkowego. [tednc:493172-2025](https://ted.europa.eu/en/notice/-/detail/493172-2025)
- **Saw** 2025-09-01: Bremer Straßenbahn AG, Result notice, no winner in any lot (no tenders received): Lieferung und Montage von Überfahrmessgeräten. [source](https://ted.europa.eu/en/notice/-/detail/568868-2025)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-02-28.  
  **Happened** 2025-11-26, 86 days later: Bremer Straßenbahn AG, Lieferung und Montage von Überfahrmessgeräten. [tednc:783094-2025](https://ted.europa.eu/en/notice/-/detail/783094-2025)
- **Saw** 2025-09-17: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Result notice, no winner in any lot (no tenders received): Dostawa wyposażenia medycznego. [source](https://ted.europa.eu/en/notice/-/detail/607254-2025)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-03-16.  
  **Happened** 2025-11-03, 47 days later: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Dostawa wyposażenia medycznego:
Projekt współfinansowany w ramach Programu  „Narodowy Program Transplantacyjny. Zakup sprzętu i aparatury” - poprzez zakup sprzętu i aparatury dla oddziałów anestezjologii i intensywnej terapii z największą aktywnością donacyjną w 2024 r.”
Zad. 1– Aparat USG dla Oddziału Anestezjologii i Intensywnej Terapii. [tednc:723767-2025](https://ted.europa.eu/en/notice/-/detail/723767-2025)
- **Saw** 2026-05-28: Tartu Ülikool, Result notice, no winner in any lot (other reason): Suure osakese multiparameetriline voolutsütomeeter ja sorteerimissüsteemi ostmine. [source](https://ted.europa.eu/en/notice/-/detail/364366-2026)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-11-24.  
  **Happened** 2026-06-05, 8 days later: Tartu Ülikool, Suure osakese multiparameetriline voolutsütomeeter ja 
sorteerimissüsteemi ostmine. [tednc:385421-2026](https://ted.europa.eu/en/notice/-/detail/385421-2026)

Signals with no tender (false alarms): 2024-01-03 VSIA “Rīgas Psihiatrijas un narkoloģijas centrs”; 2024-12-10 Uniwersyteckie Centrum Kliniczne; 2025-09-12 Uniwersyteckie Centrum Kliniczne.
Tenders with no signal (misses): [tednc:824739-2026](https://ted.europa.eu/en/notice/-/detail/824739-2026) 2026-11-27; [tednc:824881-2026](https://ted.europa.eu/en/notice/-/detail/824881-2026) 2026-11-27; [tednc:824960-2026](https://ted.europa.eu/en/notice/-/detail/824960-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
