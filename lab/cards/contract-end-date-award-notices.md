# PARTIAL: An award notice gives the contract end date and no renewal

**Idea.** When a contract award notice states the end date and no renewal, the buyer's next call for the same thing comes some months before that date.
**Rule.** If an award notice states a contract end date and no renewal, expect the same buyer's new competition in the same CPV class (5 digits) between the award notice and 180 days after the end date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices of 2024 with an end date between 2025-03-01 and 2025-06-30 and zero renewals (TED search API)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (70%, 95% interval 63% to 75% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.21 (95% interval 1.04 to 1.41) over a baseline of 57%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 200 in the file, 200 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 70%: 139 of 200 (95% interval 63% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 57% (organisation level; after the signal: 69%; n=198) |
| Baseline 2: matched organisations without the signal | 28% (488 control organisations) |
| Same organisations, same length of time just before the signal | 78% |
| Lift over random days | 1.21 (95% interval 1.04 to 1.41) |
| Lift over matched organisations | 2.50 (95% interval 1.97 to 3.19) |
| Lead time (signal to tender) | median 64.0 days; middle half 11.5 to 193.5; 61% at least 30 days ahead (n=139) |
| Real tenders in scope | 25530; caught 2740 (11%); missed 22790 |
| Of those in Viran's dataset | 141 in scope, 0 caught |

## What to tune: how many days after the end date we still count
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 200 | 58% (116) | 7.5% (1912 of 25530) | 1.12 |
| balanced | 180 | 200 | 70% (139) | 11% (2740 of 25530) | 1.21 |
| wide | 365 | 200 | 72% (144) | 14% (3558 of 25530) | 1.18 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 200 scoreable signals (need 30)
- FAIL **hit rate**: 70%, 95% interval 63% to 75% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.21 (95% interval 1.04 to 1.41) over a baseline of 57%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.50 (95% interval 1.97 to 3.19) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-20: before 73% (104 of 142), after 60% (35 of 58)

## Leakage
- Signals with any linked tender: 191. Tender on or before the signal (and none after): 42. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 28 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 200.

## Out of time
- cut 2024-09-20: before 73% (104 of 142), after 60% (35 of 58). Holds.

## Organisations
- 122 organisations in the signals, 122 found as buyers in the corpus (35 exact name, 0 by name inside name, 0 by key words, 87 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-24: AMW Towarzystwo Budownicwa Społecznego "KWATERA" Sp. z o.o., Award notice with contract end date 2025-02-28 and no renewal: Świadczenie usługi prania dla internatów i kwater internatowych w Oddziałach Terenowych (...) (47670-2024). [source](https://ted.europa.eu/en/notice/-/detail/47670-2024)  
  **Predicted** If an award notice states a contract end date and no renewal, expect the same buyer's new competition in the same CPV class (5 digits) between the award notice and 180 days after the end date. Window closes 2025-08-27.  
  **Happened** 2024-07-26, 184 days later: AMW Towarzystwo Budownictwa Społecznego "KWATERA" Sp. z o.o., Świadczenie usługi prania dla internatu przy ul. Gen. De Gaulle’a 5 w Malborku. [ted:451725-2024](https://ted.europa.eu/en/notice/-/detail/451725-2024)
- **Saw** 2024-02-23: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Award notice with contract end date 2025-03-21 and no renewal: Kabeltiefbau und Errichtung Fundamente für Signale und OLA Masten Bf. Wittenberge (113818-2024). [source](https://ted.europa.eu/en/notice/-/detail/113818-2024)  
  **Predicted** If an award notice states a contract end date and no renewal, expect the same buyer's new competition in the same CPV class (5 digits) between the award notice and 180 days after the end date. Window closes 2025-09-17.  
  **Happened** 2024-03-05, 11 days later: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Neubau Los 1 HOA 647.1a/2a und Los 2 HOA 662.1a/2a. [ted:133263-2024](https://ted.europa.eu/en/notice/-/detail/133263-2024)
- **Saw** 2024-03-11: ТЕХНИЧЕСКИ УНИВЕРСИТЕТ-ГАБРОВО, Award notice with contract end date 2025-03-31 and no renewal: Доставка на инструменти и части за инструменти за нуждите на Технически университет – Габрово и неговия разпоредител с бюджет. (146511-2024). [source](https://ted.europa.eu/en/notice/-/detail/146511-2024)  
  **Predicted** If an award notice states a contract end date and no renewal, expect the same buyer's new competition in the same CPV class (5 digits) between the award notice and 180 days after the end date. Window closes 2025-09-27.  
  **Happened** 2025-03-07, 361 days later: ТЕХНИЧЕСКИ УНИВЕРСИТЕТ-ГАБРОВО, Периодични доставки на ВиК материали и други за нуждите на Технически университет – Габрово и неговия разпоредител с бюджет. [ted:151318-2025](https://ted.europa.eu/en/notice/-/detail/151318-2025)
- **Saw** 2024-09-09: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Award notice with contract end date 2025-04-04 and no renewal: Ern. Oberbau von Westanleger bis Bahnhof Str. 1542 - km 0,263 bis 3,167 (540111-2024). [source](https://ted.europa.eu/en/notice/-/detail/540111-2024)  
  **Predicted** If an award notice states a contract end date and no renewal, expect the same buyer's new competition in the same CPV class (5 digits) between the award notice and 180 days after the end date. Window closes 2025-10-01.  
  **Happened** 2024-09-11, 2 days later: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Nordkopf Königs Wusterhausen. [ted:546638-2024](https://ted.europa.eu/en/notice/-/detail/546638-2024)
- **Saw** 2024-10-17: Stadt Hemer - Submissionsstelle -, Award notice with contract end date 2025-03-21 and no renewal: Trockenbauarbeiten - Neubau FWGH Becke (628256-2024). [source](https://ted.europa.eu/en/notice/-/detail/628256-2024)  
  **Predicted** If an award notice states a contract end date and no renewal, expect the same buyer's new competition in the same CPV class (5 digits) between the award notice and 180 days after the end date. Window closes 2025-09-17.  
  **Happened** 2024-12-20, 64 days later: Stadt Hemer - Submissionsstelle -, Trockenbauarbeiten Geb.32 - Sanierung KEA. [ted:786067-2024](https://ted.europa.eu/en/notice/-/detail/786067-2024)

Signals with no tender (false alarms): 2024-01-29 Centro de Cálculo de Álava, S.A. - Centro de Cálculo de Álava, S.A. (58459-2024); 2024-03-15 ОБЩИНА СВИЛЕНГРАД (158830-2024); 2024-09-26 Commune de Vétroz - Service technique (577839-2024).
Tenders with no signal (misses): [ted:824637-2026](https://ted.europa.eu/en/notice/-/detail/824637-2026) 2026-11-27; [ted:824886-2026](https://ted.europa.eu/en/notice/-/detail/824886-2026) 2026-11-27; [ted:825072-2026](https://ted.europa.eu/en/notice/-/detail/825072-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/measured.md, 'Contract expiry'; /tmp/viran-b-scripts/endrule.py", "n_signals": 200, "hit_rate": 0.555, "median_lead_days": 199, "baseline": null, "verdict": "PARTIAL", "text": "with eForms end dates the new call came a median 199 days before the end; saved output: 111 of 200 sampled awards had a new call of the same buyer and CPV5 before end + 180 days. No baseline."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
