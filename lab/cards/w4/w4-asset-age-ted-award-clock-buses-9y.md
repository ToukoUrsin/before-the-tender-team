# DEAD: Asset age from the buyer's own past award: buses, 9 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 9 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.98, interval 0.87 to 1.10, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1231 in the file, 941 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 377 of 941 (95% interval 37% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 40%; n=819) |
| Baseline 2: matched organisations without the signal | 47% (459 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 0.98 (95% interval 0.87 to 1.10) |
| Lift over matched organisations | 0.85 (95% interval 0.77 to 0.94) |
| Lead time (signal to tender) | median 245.0 days; middle half 117.0 to 425.0; 93% at least 30 days ahead (n=377) |
| Real tenders in scope | 1695; caught 889 (52%); missed 806 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 941 | 35% (329) | 41% (692 of 1695) | 0.99 |
| balanced | 365 | 941 | 40% (377) | 52% (889 of 1695) | 0.98 |
| wide | 730 | 681 | 46% (314) | 67% (1137 of 1695) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 941 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 37% to 43% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.98 (95% interval 0.87 to 1.10) over a baseline of 41%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.85 (95% interval 0.77 to 0.94) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 245.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-16: before 39% (260 of 659), after 41% (117 of 282)

## Leakage
- Signals with any linked tender: 467. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1231.

## Out of time
- cut 2023-10-16: before 39% (260 of 659), after 41% (117 of 282). Does not hold.

## Organisations
- 857 organisations in the signals, 638 found as buyers in the corpus (509 exact name, 82 by name inside name, 47 by key words, 0 by national id); 219 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-14: Limoges Métropole, buses (award notice of 2013-08-14, CPV 34121200). [source](https://ted.europa.eu/en/notice/-/detail/277692-2013)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2023-08-14.  
  **Happened** 2021-10-04, 51 days later: communaute d agl limoges metropole, travaux de construction D'Un second depot D'Exploitation des transports urbains de limoges metropole - lOTS 6 ET 7. [ted:498714-2021](https://ted.europa.eu/en/notice/-/detail/498714-2021)
- **Saw** 2022-07-17: Einkaufsgemeinschaft der Unternehmen KVG Stade GmbH & Co.KG; Kraftverkehr GmbH -KVG- Lüneburg; Verkehrsbetrieb Osthannover GmbH; Eisenbahnen- und Verkehrsbetriebe Elbe-Weser GmbH -EVB-; Verkehrsbetriebe Bachstein GmbH; CeBus GmbH & Co.KG; HofBus GmbH; Verkehrsgesellschaft Landkreis Gifhorn mbH, buses (award notice of 2014-07-17, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/247575-2014)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2024-07-16.  
  **Happened** 2024-02-13, 576 days later: HofBus GmbH, Busbeschaffung 2024. [ted:91183-2024](https://ted.europa.eu/en/notice/-/detail/91183-2024)
- **Saw** 2023-04-09: Regionale Verkehrsgesellschaft Dahme – Spreewald mbH, 6 Busse 12m (award notice of 2015-04-08, CPV 34121400). [source](https://ted.europa.eu/en/notice/-/detail/125299-2015)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2025-04-08.  
  **Happened** 2023-08-04, 117 days later: Regionale Verkehrsgesellschaft Dahme-Spreewald mbH, 16 BEV-Niederflurlinienbusse Kl1 12m. [ted:472259-2023](https://ted.europa.eu/en/notice/-/detail/472259-2023)
- **Saw** 2023-10-30: Przedsiębiorstwo Komunikacji Miejskiej Sp. z o.o., buses (award notice of 2015-10-29, CPV 34121000). [source](https://ted.europa.eu/en/notice/-/detail/382713-2015)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2025-10-29.  
  **Happened** 2024-07-01, 245 days later: Przedsiębiorstwo Komunikacji Miejskiej Sp. z o.o., Dostawa dziesięciu fabrycznie nowych zeroemisyjnych autobusów komunikacji miejskiej w 2025 roku dla PKM, Sp. z o.o. z siedzibą w Gliwicach. [ted:388915-2024](https://ted.europa.eu/en/notice/-/detail/388915-2024)
- **Saw** 2024-07-26: Verkehrsgesellschaft Südharz mbH, buses (award notice of 2016-07-26, CPV 34121400). [source](https://ted.europa.eu/en/notice/-/detail/264142-2016)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2026-07-26.  
  **Happened** 2025-09-24, 425 days later: VGS Verkehrsgesellschaft Südharz mbH, Niederflurbusse. [ted:624605-2025](https://ted.europa.eu/en/notice/-/detail/624605-2025)

Signals with no tender (false alarms): 2021-01-04 Cté d'agglomération du Boulonnais; 2022-06-11 Berliner Verkehrsbetriebe/Anstalt des öffentlichen Rechts; 2023-08-22 Brest Métropole.
Tenders with no signal (misses): [ted:823016-2026](https://ted.europa.eu/en/notice/-/detail/823016-2026) 2026-11-26; [ted:818683-2026](https://ted.europa.eu/en/notice/-/detail/818683-2026) 2026-11-25; [ted:820318-2026](https://ted.europa.eu/en/notice/-/detail/820318-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
