# PARTIAL: Czechia: public bus operators by number of buses older than 12 years (national vehicle register, open data)

**Idea.** The Czech vehicle register gives every bus with its first-registration date and its operator's registration number. An operator with many buses older than 12 years should publish a bus purchase tender within a year; one with few old buses should not.
**Rule.** If a Czech public bus operator has 20 or more buses older than 12 years, expect its bus purchase tender (CPV 34121*) within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.16 (95% interval 0.74 to 1.81) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.17 (95% interval 1.19 to 3.95) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 102 in the file, 55 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 24 of 55 (95% interval 31% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 44%; n=55) |
| Baseline 2: matched organisations without the signal | 20% (14 control organisations) |
| Same organisations, same length of time just before the signal | 44% |
| Lift over random days | 1.16 (95% interval 0.74 to 1.81) |
| Lift over matched organisations | 2.17 (95% interval 1.19 to 3.95) |
| Lead time (signal to tender) | median 126.0 days; middle half 41.2 to 272.5; 79% at least 30 days ahead (n=24) |
| Real tenders in scope | 125; caught 116 (93%); missed 9 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: number of buses older than 12 years (confidence = that number / 20, capped at 1): 20+, 5+, any
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 35 | 51% (18) | 70% (88 of 125) | 1.22 |
| balanced | 0.25 | 55 | 44% (24) | 93% (116 of 125) | 1.16 |
| wide | 0.0 | 68 | 38% (26) | 96% (120 of 125) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 31% to 57% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.16 (95% interval 0.74 to 1.81) over a baseline of 38%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.17 (95% interval 1.19 to 3.95) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 43% (12 of 28), after 44% (12 of 27)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.2%). Signals dated by an archive copy or an estimate: 102. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 43% (12 of 28), after 44% (12 of 27). Holds.

## Organisations
- 36 organisations in the signals, 36 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 36 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Dopravní podnik města České Budějovice, a.s., 34 of 99 buses operated by Dopravní podnik města České Budějovice, a.s. are older than 12 years on 2024-02-05 (CZ-BUSOLD-25166115-2024). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public bus operator has 20 or more buses older than 12 years, expect its bus purchase tender (CPV 34121*) within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-02-04.  
  **Happened** 2024-03-06, 30 days later: Dopravní podnik města České Budějovice, a.s., Dodávka 6 ks nízkopodlažních článkových mild-hybridních autobusů. [ted:138538-2024](https://ted.europa.eu/en/notice/-/detail/138538-2024)
- **Saw** 2024-02-05: DOPRAVNÍ PODNIK měst Mostu a Litvínova, a.s., 24 of 95 buses operated by DOPRAVNÍ PODNIK měst Mostu a Litvínova, a.s. are older than 12 years on 2024-02-05 (CZ-BUSOLD-62242504-2024). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public bus operator has 20 or more buses older than 12 years, expect its bus purchase tender (CPV 34121*) within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-02-04.  
  **Happened** 2024-10-30, 268 days later: DOPRAVNÍ PODNIK měst Mostu a Litvínova, a.s., Dodávka zájezdového autobusu. [ted:661177-2024](https://ted.europa.eu/en/notice/-/detail/661177-2024)
- **Saw** 2025-02-05: Dopravní podnik měst Chomutova a Jirkova a.s., 13 of 40 buses operated by Dopravní podnik měst Chomutova a Jirkova a.s. are older than 12 years on 2025-02-05 (CZ-BUSOLD-64053466-2025). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public bus operator has 20 or more buses older than 12 years, expect its bus purchase tender (CPV 34121*) within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-02-05.  
  **Happened** 2025-06-10, 125 days later: Dopravní podnik měst Chomutova a Jirkova a.s., Rámcová dohoda na dodávku až 9 ks autobusů na CNG kategorie 12 m a 18 m. [ted:370017-2025](https://ted.europa.eu/en/notice/-/detail/370017-2025)
- **Saw** 2025-02-05: Dopravní společnost Zlín-Otrokovice, s.r.o., 24 of 46 buses operated by Dopravní společnost Zlín-Otrokovice, s.r.o. are older than 12 years on 2025-02-05 (CZ-BUSOLD-60730153-2025). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public bus operator has 20 or more buses older than 12 years, expect its bus purchase tender (CPV 34121*) within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-02-05.  
  **Happened** 2025-02-28, 23 days later: Dopravní společnost Zlín-Otrokovice, s.r.o., Dodávka autobusů 2025 II. [ted:134199-2025](https://ted.europa.eu/en/notice/-/detail/134199-2025)
- **Saw** 2025-02-05: Dopravní podnik Karlovy Vary, a.s., 31 of 265 buses operated by Dopravní podnik Karlovy Vary, a.s. are older than 12 years on 2025-02-05 (CZ-BUSOLD-48364282-2025). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public bus operator has 20 or more buses older than 12 years, expect its bus purchase tender (CPV 34121*) within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-02-05.  
  **Happened** 2025-12-19, 317 days later: Dopravní podnik Karlovy Vary, a.s., Dodávka 4 elektrobusů kategorie 12 m pro MHD Karlovy Vary. [ted:846731-2025](https://ted.europa.eu/en/notice/-/detail/846731-2025)

Signals with no tender (false alarms): 2024-02-05 Dopravní podnik hl. m. Prahy, akciová společnost (CZ-BUSOLD-00005886-2024); 2025-02-05 Dopravní podnik města Hradce Králové, a.s. (CZ-BUSOLD-25267213-2025); 2024-02-05 Transdev Slezsko a.s. (CZ-BUSOLD-45192081-2024).
Tenders with no signal (misses): [ted:286527-2026](https://ted.europa.eu/en/notice/-/detail/286527-2026) 2026-04-27; [ted:207453-2026](https://ted.europa.eu/en/notice/-/detail/207453-2026) 2026-03-26; [ted:131568-2026](https://ted.europa.eu/en/notice/-/detail/131568-2026) 2026-02-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
