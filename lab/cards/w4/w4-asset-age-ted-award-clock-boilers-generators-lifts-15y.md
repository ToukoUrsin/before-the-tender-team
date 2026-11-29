# PARTIAL: Asset age from the buyer's own past award: boilers, generators and lifts, 15 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 15 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought boilers, generators and lifts, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: PARTIAL.** fails: hit rate (9.1%, 95% interval 6.6% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.12 (95% interval 0.67 to 1.86) over a baseline of 8.4%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.90 (95% interval 0.58 to 1.41) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-02-17: before 9.1% (23 of 254), after 9.3% (10 of 108))

| | |
|---|---|
| Signals | 542 in the file, 362 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.1%: 33 of 362 (95% interval 6.6% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.4% (organisation level; after the signal: 9.4%; n=299) |
| Baseline 2: matched organisations without the signal | 10% (380 control organisations) |
| Same organisations, same length of time just before the signal | 8.7% |
| Lift over random days | 1.12 (95% interval 0.67 to 1.86) |
| Lift over matched organisations | 0.90 (95% interval 0.58 to 1.41) |
| Lead time (signal to tender) | median 235.0 days; middle half 67.0 to 361.0; 79% at least 30 days ahead (n=33) |
| Real tenders in scope | 350; caught 56 (16%); missed 294 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 362 | 8.6% (31) | 14% (48 of 350) | 1.41 |
| balanced | 365 | 362 | 9.1% (33) | 16% (56 of 350) | 1.12 |
| wide | 730 | 217 | 11% (24) | 19% (66 of 350) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 362 scoreable signals (need 30)
- FAIL **hit rate**: 9.1%, 95% interval 6.6% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.67 to 1.86) over a baseline of 8.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.90 (95% interval 0.58 to 1.41) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 235.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-17: before 9.1% (23 of 254), after 9.3% (10 of 108)

## Leakage
- Signals with any linked tender: 41. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (9.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 542.

## Out of time
- cut 2024-02-17: before 9.1% (23 of 254), after 9.3% (10 of 108). Does not hold.

## Organisations
- 505 organisations in the signals, 340 found as buyers in the corpus (205 exact name, 91 by name inside name, 44 by key words, 0 by national id); 165 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-30: Stadt Nürnberg; U-Bahnbauamt, boilers, generators and lifts (award notice of 2009-04-29, CPV 42416400). [source](https://ted.europa.eu/en/notice/-/detail/119397-2009)  
  **Predicted** If a buyer's TED award notice shows it bought boilers, generators and lifts, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-04-29.  
  **Happened** 2023-12-21, 235 days later: Stadt Nürnberg, U-Bahnbauamt, U-Bahn Nürnberg U3 SW BA 2.2 - Aufzugsanlagen. [ted:775379-2023](https://ted.europa.eu/en/notice/-/detail/775379-2023)
- **Saw** 2023-05-19: CA Toulon Provence Méditerranée, boilers, generators and lifts (award notice of 2009-05-18, CPV 42416100). [source](https://ted.europa.eu/en/notice/-/detail/137240-2009)  
  **Predicted** If a buyer's TED award notice shows it bought boilers, generators and lifts, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-05-18.  
  **Happened** 2024-09-25, 495 days later: Toulon Habitat Méditerranée - OPH de la métropole Toulon Provence Méditerranée, Marché d'entretien, de désincarcération et de dépannage d'ascenseurs équipant le parc de Toulon Habitat Méditerranée. [ted:577707-2024](https://ted.europa.eu/en/notice/-/detail/577707-2024)
- **Saw** 2023-05-26: Kliniken Landkreis Heidenheim gGmbH, boilers, generators and lifts (award notice of 2009-05-25, CPV 42416100). [source](https://ted.europa.eu/en/notice/-/detail/142953-2009)  
  **Predicted** If a buyer's TED award notice shows it bought boilers, generators and lifts, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-05-25.  
  **Happened** 2023-08-01, 67 days later: Kliniken Landkreis Heidenheim gGmbH, 0041 - Klinikum Heidenheim, BA3a - Förderanlagen. [ted:465261-2023](https://ted.europa.eu/en/notice/-/detail/465261-2023)
- **Saw** 2024-01-15: Stadt Nürnberg; U-Bahnbauamt, boilers, generators and lifts (award notice of 2010-01-14, CPV 42416100). [source](https://ted.europa.eu/en/notice/-/detail/11651-2010)  
  **Predicted** If a buyer's TED award notice shows it bought boilers, generators and lifts, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2026-01-14.  
  **Happened** 2024-01-22, 7 days later: Stadt Nürnberg, U-Bahnbauamt, U-Bahn Nürnberg U3 SW BA 2.2 - Aufzugsanlagen. [ted:42036-2024](https://ted.europa.eu/en/notice/-/detail/42036-2024)
- **Saw** 2024-03-09: Wodociągi Białostockie Sp. z o.o. w Białymstoku, boilers, generators and lifts (award notice of 2010-03-09, CPV 31120000). [source](https://ted.europa.eu/en/notice/-/detail/75235-2010)  
  **Predicted** If a buyer's TED award notice shows it bought boilers, generators and lifts, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2026-03-09.  
  **Happened** 2025-03-05, 361 days later: Wodociągi Białostockie Sp. z o.o., Dostawę, montaż i uruchomienie agregatów kogeneracyjnych w istniejącej kotłowni na terenie Oczyszczalni Ścieków w Białymstoku.. [ted:144515-2025](https://ted.europa.eu/en/notice/-/detail/144515-2025)

Signals with no tender (false alarms): 2021-01-08 Azienda Ospedaliero Universitaria Pisana; 2023-01-16 Spitalul Judetean de Urgenta "Sf. Pantelimon" Focsani; 2024-01-29 CEA - Centre de Cadarache.
Tenders with no signal (misses): [ted:821937-2026](https://ted.europa.eu/en/notice/-/detail/821937-2026) 2026-11-26; [ted:816729-2026](https://ted.europa.eu/en/notice/-/detail/816729-2026) 2026-11-24; [ted:798572-2026](https://ted.europa.eu/en/notice/-/detail/798572-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
