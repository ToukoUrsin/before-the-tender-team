# DEAD: Asset age from the buyer's own past award: fire engines, 8 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 8 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.99, interval 0.92 to 1.06, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3162 in the file, 2657 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 1059 of 2657 (95% interval 38% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 40%; n=2330) |
| Baseline 2: matched organisations without the signal | 44% (582 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 0.99 (95% interval 0.92 to 1.06) |
| Lift over matched organisations | 0.91 (95% interval 0.86 to 0.97) |
| Lead time (signal to tender) | median 234.0 days; middle half 91.5 to 444.0; 89% at least 30 days ahead (n=1059) |
| Real tenders in scope | 5905; caught 3054 (52%); missed 2851 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2657 | 34% (902) | 42% (2491 of 5905) | 1.01 |
| balanced | 365 | 2657 | 40% (1059) | 52% (3054 of 5905) | 0.99 |
| wide | 730 | 1761 | 48% (838) | 65% (3846 of 5905) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2657 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 38% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.92 to 1.06) over a baseline of 40%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.91 (95% interval 0.86 to 0.97) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 234.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-30: before 39% (731 of 1856), after 41% (328 of 801)

## Leakage
- Signals with any linked tender: 1352. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 30 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3162.

## Out of time
- cut 2023-12-30: before 39% (731 of 1856), after 41% (328 of 801). Does not hold.

## Organisations
- 2712 organisations in the signals, 2245 found as buyers in the corpus (1626 exact name, 537 by name inside name, 82 by key words, 0 by national id); 467 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-04: Gemeinde Sonsbeck, Bau und Lieferung von Fahrgestell und Aufbau für ein HLF 20 gemäß DIN 14530-27 (award notice of 2014-04-04, CPV 34144213). [source](https://ted.europa.eu/en/notice/-/detail/120492-2014)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-04-04.  
  **Happened** 2021-04-30, 26 days later: Gemeinde Sonsbeck — Der Bürgermeister, Bau und Lieferung eines Hilfeleistungs-Löschgruppenfahrzeuges HLF20 gemäß DIN 14530-27 inklusive feuerwehrtechnischer Beladung. [ted:214443-2021](https://ted.europa.eu/en/notice/-/detail/214443-2021)
- **Saw** 2021-04-17: Ministrstvo za obrambo Ljubljana, fire engines (award notice of 2014-04-17, CPV 34144210). [source](https://ted.europa.eu/en/notice/-/detail/135747-2014)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-04-17.  
  **Happened** 2021-12-07, 234 days later: MINISTRSTVO ZA OBRAMBO, NAKUP LETALIŠKIH GASILSKIH VOZIL ZA LETALIŠČE CERKLJE OB KRKI. [ted:623608-2021](https://ted.europa.eu/en/notice/-/detail/623608-2021)
- **Saw** 2023-05-15: Gemeinde Tiefenbach, Beschaffung eines Löschgruppenfahrzeuges LF20 (award notice of 2016-05-14, CPV 34144213). [source](https://ted.europa.eu/en/notice/-/detail/170749-2016)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2025-05-14.  
  **Happened** 2024-07-31, 443 days later: Gemeinde Tiefenbach, Lieferung eines Löschgruppenfahrzeuges LF 10 mit Beladung für die Gemeinde Tiefenbach, Lkr. Landshut. [ted:459232-2024](https://ted.europa.eu/en/notice/-/detail/459232-2024)
- **Saw** 2024-07-01: Gemeindevorstand der Gemeinde Altenstadt, Feuerwehrtechnische Beladung Feuerwehrfahrzeug Rüstwagen (RW) (award notice of 2017-07-01, CPV 34144210). [source](https://ted.europa.eu/en/notice/-/detail/41547-2017)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-09-30, 91 days later: Gemeinde Altenstadt, Beschaffung eines Löschgruppenfahrzeugs LF 20 für die Freiwillige Feuerwehr Altenstadt. [ted:587624-2024](https://ted.europa.eu/en/notice/-/detail/587624-2024)
- **Saw** 2024-07-01: Městská část Praha-Zbraslav, MČ Praha-Zbraslav – Dodávka cisternového hasičského vozu pro JSDH. (award notice of 2017-07-01, CPV 34144212). [source](https://ted.europa.eu/en/notice/-/detail/435945-2017)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2026-03-04, 611 days later: Městská část Praha-Zbraslav, Dodávka cisternové automobilové stříkačky. [ted:150043-2026](https://ted.europa.eu/en/notice/-/detail/150043-2026)

Signals with no tender (false alarms): 2021-01-05 Gemeinde Zachenberg; 2022-07-08 Câmara Municipal de Lisboa; 2023-11-17 Obec Dobřív.
Tenders with no signal (misses): [ted:825603-2026](https://ted.europa.eu/en/notice/-/detail/825603-2026) 2026-11-27; [ted:826426-2026](https://ted.europa.eu/en/notice/-/detail/826426-2026) 2026-11-27; [ted:826993-2026](https://ted.europa.eu/en/notice/-/detail/826993-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
