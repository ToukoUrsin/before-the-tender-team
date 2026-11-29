# DEAD: Asset age from the buyer's own past award: CT, MRI and radiotherapy units, 13 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 13 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 13th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.04, interval 0.84 to 1.28, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1037 in the file, 844 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 173 of 844 (95% interval 18% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 20%; n=723) |
| Baseline 2: matched organisations without the signal | 20% (421 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.04 (95% interval 0.84 to 1.28) |
| Lift over matched organisations | 1.11 (95% interval 0.92 to 1.35) |
| Lead time (signal to tender) | median 216.0 days; middle half 84.0 to 364.0; 87% at least 30 days ahead (n=173) |
| Real tenders in scope | 1296; caught 497 (38%); missed 799 |
| Of those in Viran's dataset | 17 in scope, 8 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 844 | 18% (149) | 29% (380 of 1296) | 1.06 |
| balanced | 365 | 844 | 20% (173) | 38% (497 of 1296) | 1.04 |
| wide | 730 | 637 | 24% (152) | 55% (708 of 1296) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 844 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 18% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.04 (95% interval 0.84 to 1.28) over a baseline of 19%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.11 (95% interval 0.92 to 1.35) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 216.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-14: before 19% (113 of 593), after 24% (60 of 251)

## Leakage
- Signals with any linked tender: 216. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1037.

## Out of time
- cut 2023-09-14: before 19% (113 of 593), after 24% (60 of 251). Holds.

## Organisations
- 796 organisations in the signals, 628 found as buyers in the corpus (412 exact name, 134 by name inside name, 82 by key words, 0 by national id); 168 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-22: Centrum Onkologii Instytut im. M. Skłodowskiej-Curie Oddział w Krakowie, CT, MRI and radiotherapy units (award notice of 2009-09-22, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/262927-2009)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 13th anniversary of that award. Window closes 2023-09-22.  
  **Happened** 2021-12-15, 84 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie – Państwowy Instytut Badawczy Oddział w Gliwicach, Zakup aparatu HDR dla Narodowego Instytutu Onkologii im. Marii Skłodowskiej–Curie – Państwowego Instytutu Badawczego Oddziału  w Gliwicach. [ted:640020-2021](https://ted.europa.eu/en/notice/-/detail/640020-2021)
- **Saw** 2021-10-08: Wielkopolskie Centrum Onkologii, CT, MRI and radiotherapy units (award notice of 2009-10-08, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/282347-2009)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 13th anniversary of that award. Window closes 2023-10-08.  
  **Happened** 2022-10-07, 364 days later: WIELKOPOLSKIE CENTRUM ONKOLOGII, Rozbudowa zintegrowanej linii radioterapeutycznej. [ted:546886-2022](https://ted.europa.eu/en/notice/-/detail/546886-2022)
- **Saw** 2022-12-17: Zachodniopomorskie Centrum Onkologii, CT, MRI and radiotherapy units (award notice of 2010-12-17, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/376633-2010)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 13th anniversary of that award. Window closes 2024-12-16.  
  **Happened** 2023-07-21, 216 days later: Zachodniopomorskie Centrum Onkologii, PN-14/23 Dostawa, montaż i uruchomienie systemu planowania radioterapii.. [ted:440436-2023](https://ted.europa.eu/en/notice/-/detail/440436-2023)
- **Saw** 2023-07-12: Wielkopolskie Centrum Onkologii, Zakup; dostawa i montaż:1. opcja tomoterapeutyczna dla posiadanego akceleratora wieloenergetycznego; wraz z oprogramowaniem;2. system synchronizacji oddechowej– (award notice of 2011-07-11, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/218719-2011)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 13th anniversary of that award. Window closes 2025-07-11.  
  **Happened** 2023-07-31, 19 days later: WIELKOPOLSKIE CENTRUM ONKOLOGII, Zakup, dostawa, instalacja i uruchomienie wraz z przeszkoleniem systemów planowania radioterapii oraz doposażenia akceleratora. [ted:463193-2023](https://ted.europa.eu/en/notice/-/detail/463193-2023)
- **Saw** 2024-01-05: Salzburger Landeskliniken Betriebsgesellschaft mbH, Röngtentherapiesystem. (award notice of 2012-01-04, CPV 33151200). [source](https://ted.europa.eu/en/notice/-/detail/5264-2012)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 13th anniversary of that award. Window closes 2026-01-04.  
  **Happened** 2025-08-04, 577 days later: Gemeinnützige Salzburger Landeskliniken Betriebsgesellschaft mbH, MT-Brachytherapiegerät. [ted:508157-2025](https://ted.europa.eu/en/notice/-/detail/508157-2025)

Signals with no tender (false alarms): 2021-01-05 CEA/Saclay; 2022-03-01 Szpital Powiatowy w Kętrzynie; 2023-07-26 Fondazione IRCCS Cà Granda Ospedale Maggiore Policlinico.
Tenders with no signal (misses): [ted:821414-2026](https://ted.europa.eu/en/notice/-/detail/821414-2026) 2026-11-26; [ted:822025-2026](https://ted.europa.eu/en/notice/-/detail/822025-2026) 2026-11-26; [ted:822514-2026](https://ted.europa.eu/en/notice/-/detail/822514-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
