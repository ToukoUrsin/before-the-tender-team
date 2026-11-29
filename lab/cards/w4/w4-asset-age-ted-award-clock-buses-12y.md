# DEAD: Asset age from the buyer's own past award: buses, 12 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 12 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.01, interval 0.88 to 1.16, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1123 in the file, 806 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 280 of 806 (95% interval 32% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 35%; n=718) |
| Baseline 2: matched organisations without the signal | 48% (483 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.01 (95% interval 0.88 to 1.16) |
| Lift over matched organisations | 0.73 (95% interval 0.65 to 0.82) |
| Lead time (signal to tender) | median 249.0 days; middle half 117.8 to 454.2; 93% at least 30 days ahead (n=280) |
| Real tenders in scope | 1429; caught 681 (48%); missed 748 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 806 | 29% (237) | 35% (507 of 1429) | 0.98 |
| balanced | 365 | 806 | 35% (280) | 48% (681 of 1429) | 1.01 |
| wide | 730 | 591 | 41% (244) | 67% (964 of 1429) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 806 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 32% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.01 (95% interval 0.88 to 1.16) over a baseline of 35%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.73 (95% interval 0.65 to 0.82) over a baseline of 48%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 249.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-11: before 33% (187 of 564), after 38% (93 of 242)

## Leakage
- Signals with any linked tender: 353. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1123.

## Out of time
- cut 2023-09-11: before 33% (187 of 564), after 38% (93 of 242). Does not hold.

## Organisations
- 853 organisations in the signals, 612 found as buyers in the corpus (454 exact name, 93 by name inside name, 65 by key words, 0 by national id); 241 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-31: Universitatea de Stiinte Agronomice si Medicina Veterinara Bucuresti, buses (award notice of 2011-01-31, CPV 34121000). [source](https://ted.europa.eu/en/notice/-/detail/36336-2011)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2024-01-31.  
  **Happened** 2022-05-25, 114 days later: Universitatea de Stiinte Agronomice si Medicina Veterinara din Bucuresti, Autocar nou cu motor Euro VI si min 57 de locuri. [ted:279194-2022](https://ted.europa.eu/en/notice/-/detail/279194-2022)
- **Saw** 2022-06-14: HofBus GmbH, buses (award notice of 2011-06-14, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/191399-2011)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2024-06-13.  
  **Happened** 2024-02-13, 609 days later: HofBus GmbH, Busbeschaffung 2024. [ted:91183-2024](https://ted.europa.eu/en/notice/-/detail/91183-2024)
- **Saw** 2023-03-14: Dopravní podnik měst Chomutova a Jirkova, buses (award notice of 2012-03-13, CPV 34121200). [source](https://ted.europa.eu/en/notice/-/detail/95485-2012)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2025-03-13.  
  **Happened** 2023-04-26, 43 days later: Dopravní podnik měst Chomutova a Jirkova a.s., Dodávka autobusů pro Dopravní podnik měst Chomutova a Jirkova a. s.. [ted:246740-2023](https://ted.europa.eu/en/notice/-/detail/246740-2023)
- **Saw** 2023-08-03: DOPRAVNÍ PODNIK měst Mostu a Litvínova; a. s., buses (award notice of 2012-08-02, CPV 34121400). [source](https://ted.europa.eu/en/notice/-/detail/258683-2012)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2025-08-02.  
  **Happened** 2024-10-30, 454 days later: DOPRAVNÍ PODNIK měst Mostu a Litvínova, a.s., Dodávka zájezdového autobusu. [ted:661177-2024](https://ted.europa.eu/en/notice/-/detail/661177-2024)
- **Saw** 2024-04-22: Sun S.p.A., Lotto 1 - CIG 4817662C70 - Autobus urbani metri 15 (award notice of 2013-04-22, CPV 34121400). [source](https://ted.europa.eu/en/notice/-/detail/134427-2013)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2026-04-22.  
  **Happened** 2024-12-27, 249 days later: SUN S.p.A., 2/2024 - FORNITURA DI N. 2 AUTOSNODATI URBANI, CLASSE I, 18 METRI CIRCA, A PIANALE INTEGRALMENTE RIBASSATO, ALIMENTATI A METANO, DESTINATI AL TRASPORTO PUBBLICO LOCALE. [ted:796035-2024](https://ted.europa.eu/en/notice/-/detail/796035-2024)

Signals with no tender (false alarms): 2021-01-04 Communauté d'agglomération de Pau Pyrénées; 2022-02-01 Javni Holding Ljubljana; d.o.o.; 2023-07-04 DB FuhrparkService GmbH.
Tenders with no signal (misses): [ted:823016-2026](https://ted.europa.eu/en/notice/-/detail/823016-2026) 2026-11-26; [ted:820318-2026](https://ted.europa.eu/en/notice/-/detail/820318-2026) 2026-11-25; [ted:816375-2026](https://ted.europa.eu/en/notice/-/detail/816375-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
