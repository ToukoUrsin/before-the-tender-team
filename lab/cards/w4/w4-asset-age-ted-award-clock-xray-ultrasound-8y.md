# DEAD: Asset age from the buyer's own past award: X-ray and ultrasound devices, 8 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 8 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought X-ray and ultrasound devices, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.92 to 1.09, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1913 in the file, 1693 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 742 of 1693 (95% interval 41% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 44%; n=1446) |
| Baseline 2: matched organisations without the signal | 44% (828 control organisations) |
| Same organisations, same length of time just before the signal | 46% |
| Lift over random days | 1.00 (95% interval 0.92 to 1.09) |
| Lift over matched organisations | 1.02 (95% interval 0.94 to 1.10) |
| Lead time (signal to tender) | median 144.5 days; middle half 56.0 to 346.8; 87% at least 30 days ahead (n=742) |
| Real tenders in scope | 6467; caught 2996 (46%); missed 3471 |
| Of those in Viran's dataset | 88 in scope, 13 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1693 | 40% (673) | 37% (2373 of 6467) | 1.02 |
| balanced | 365 | 1693 | 44% (742) | 46% (2996 of 6467) | 1.00 |
| wide | 730 | 1213 | 50% (610) | 58% (3773 of 6467) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1693 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 41% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.92 to 1.09) over a baseline of 44%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.02 (95% interval 0.94 to 1.10) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 144.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-25: before 46% (547 of 1187), after 39% (195 of 506)

## Leakage
- Signals with any linked tender: 857. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1913.

## Out of time
- cut 2023-10-25: before 46% (547 of 1187), after 39% (195 of 506). Does not hold.

## Organisations
- 1261 organisations in the signals, 1109 found as buyers in the corpus (885 exact name, 146 by name inside name, 78 by key words, 0 by national id); 152 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-28: Krakowski Szpital Specjalistyczny im. Jana Pawła II, . (award notice of 2014-04-28, CPV 33111730). [source](https://ted.europa.eu/en/notice/-/detail/146122-2014)  
  **Predicted** If a buyer's TED award notice shows it bought X-ray and ultrasound devices, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-04-28.  
  **Happened** 2021-05-21, 23 days later: Krakowski Szpital Specjalistyczny im. Jana Pawła II, Dostawa wyrobów medycznych do wysokospecjalistycznych procedur kardiologicznych i naczyniowych. [ted:253936-2021](https://ted.europa.eu/en/notice/-/detail/253936-2021)
- **Saw** 2023-02-04: Region Nordjylland, X-ray and ultrasound devices (award notice of 2016-02-04, CPV 33111620). [source](https://ted.europa.eu/en/notice/-/detail/41910-2016)  
  **Predicted** If a buyer's TED award notice shows it bought X-ray and ultrasound devices, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2025-02-03.  
  **Happened** 2024-07-08, 520 days later: Region Nordjylland, PET-CT til Nyt Aalborg Universitetshospital(NAU). [ted:404800-2024](https://ted.europa.eu/en/notice/-/detail/404800-2024)
- **Saw** 2023-02-22: B-A-Z Megyei Kórház és Egyetemi Oktató Kórház, 110. ajánlati rész (award notice of 2016-02-22, CPV 33111710). [source](https://ted.europa.eu/en/notice/-/detail/65208-2016)  
  **Predicted** If a buyer's TED award notice shows it bought X-ray and ultrasound devices, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2025-02-21.  
  **Happened** 2023-04-19, 56 days later: Szabolcs-Szatmár-Bereg Megyei Kórházak és Egyetemi Oktatókórház, Onkológiai és Kardiológiai Eszközök Beszerzése. [ted:230840-2023](https://ted.europa.eu/en/notice/-/detail/230840-2023)
- **Saw** 2024-07-01: Steiermärkische Krankenanstaltengesellschaft m.b.H., Röntgen C-Bogen (award notice of 2017-07-01, CPV 33111000). [source](https://ted.europa.eu/en/notice/-/detail/1796-2017)  
  **Predicted** If a buyer's TED award notice shows it bought X-ray and ultrasound devices, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-11-22, 144 days later: Steiermärkische Krankenanstaltengesellschaft m.b.H., 314041_RK2020_93.305A Röntgenaufnahmegeräte. [ted:715111-2024](https://ted.europa.eu/en/notice/-/detail/715111-2024)
- **Saw** 2024-07-01: Fakultní nemocnice Královské Vinohrady, FNKV – Ultrazvukové přístroje (award notice of 2017-07-01, CPV 33112000). [source](https://ted.europa.eu/en/notice/-/detail/368451-2017)  
  **Predicted** If a buyer's TED award notice shows it bought X-ray and ultrasound devices, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-06-12, 346 days later: Fakultní nemocnice Královské Vinohrady, Dodávka 2 kusů echokardiografů pro FNKV. [ted:380105-2025](https://ted.europa.eu/en/notice/-/detail/380105-2025)

Signals with no tender (false alarms): 2021-01-06 CHU de Bordeaux; 2022-07-22 VšĮ Respublikinė Klaipėdos ligoninė; 2023-10-18 DRK Krankenhaus Neuwied.
Tenders with no signal (misses): [ted:825124-2026](https://ted.europa.eu/en/notice/-/detail/825124-2026) 2026-11-27; [ted:825921-2026](https://ted.europa.eu/en/notice/-/detail/825921-2026) 2026-11-27; [ted:826521-2026](https://ted.europa.eu/en/notice/-/detail/826521-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
