# PARTIAL: Finland: a public building has to be vacated (indoor air, structure, fire)

**Idea.** When a Finnish public building is declared unusable, its owner tenders temporary modular premises and then the repair or replacement.
**Rule.** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle news search, one fixed query: 'väistötila' (temporary premises), articles 2021-01-01 to 2025-12-31

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 0.83 to 2.44) over a baseline of 19%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.05 (95% interval 0.65 to 1.71) over a baseline of 26%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 89 in the file, 89 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 24 of 89 (95% interval 19% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 27%; n=89) |
| Baseline 2: matched organisations without the signal | 26% (20 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 1.42 (95% interval 0.83 to 2.44) |
| Lift over matched organisations | 1.05 (95% interval 0.65 to 1.71) |
| Lead time (signal to tender) | median 138.5 days; middle half 64.8 to 210.2; 92% at least 30 days ahead (n=24) |
| Real tenders in scope | 70; caught 39 (56%); missed 31 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the premises tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 89 | 15% (13) | 40% (28 of 70) | 1.22 |
| balanced | 365 | 89 | 27% (24) | 56% (39 of 70) | 1.42 |
| wide | 600 | 78 | 35% (27) | 73% (51 of 70) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 89 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 19% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 0.83 to 2.44) over a baseline of 19%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.05 (95% interval 0.65 to 1.71) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 138.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-29: before 29% (18 of 62), after 22% (6 of 27)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-29: before 29% (18 of 62), after 22% (6 of 27). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (34 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-11: Lahden kaupunki, 400 lapsen kouluvuosi alkoi uudessa Rakokiven monitoimitalossa Lahdessa [rakokiven monitoimitalo] (3-12054331). [source](https://yle.fi/uutiset/3-12054331)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2022-08-11.  
  **Happened** 2021-12-27, 138 days later: Lahden kaupunki, Mukkulan koulun väistötilat, Lahti. [ted:665580-2021](https://ted.europa.eu/en/notice/-/detail/665580-2021)
- **Saw** 2021-08-20: Oulun kaupunki, Oulun teatterin syksyn esityskausi käynnistyy väistötilassa kaupunginvarikolla  [oulun teatteri] (3-12065892). [source](https://yle.fi/uutiset/3-12065892)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2022-08-20.  
  **Happened** 2021-10-20, 61 days later: Oulun kaupunki, Hiukkavaaran tilaelementtipäiväkodin vuokraus 2022. [ted:533239-2021](https://ted.europa.eu/en/notice/-/detail/533239-2021)
- **Saw** 2022-08-22: Kaarinan kaupunki, Kaarinassa lukiolaisten paluu lähiopetukseen viivästyy viikolla – väistötilat eivät valmistu ajoissa [kaarinan lukio] (3-12588139). [source](https://yle.fi/uutiset/3-12588139)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2023-08-22.  
  **Happened** 2023-04-24, 245 days later: Liedon Kaupunki, Liedon Keskikankareen moduulipäiväkoti leasingrahoituksella. [ted:242605-2023](https://ted.europa.eu/en/notice/-/detail/242605-2023)
- **Saw** 2023-06-30: Tuusulan kunta, Tuusulan Riihikallion koulu alkaa poikkeusjärjestelyin elokuussa muun muassa Rykmentinpuistossa ja koulukeskuksessa [riihikallion koulu] (74-20039179). [source](https://yle.fi/a/74-20039179)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2024-06-29.  
  **Happened** 2024-01-25, 209 days later: Tuusulan kunta, Hyökkälän koulun väistötilojen ja Hyrylän yläasteen puhtauspalvelut. [ted:50069-2024](https://ted.europa.eu/en/notice/-/detail/50069-2024)
- **Saw** 2025-03-12: Sastamalan kaupunki, Muistolan koulussa opettajat ja oppilaat kärsivät sisäilmaongelmista – väistötiloja etsitään pikaisesti [muistolan koulu] (74-20149227). [source](https://yle.fi/a/74-20149227)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-04-17, 36 days later: Sastamalan kaupunki, Muistolan koulun väistötilat. [ted:254194-2025](https://ted.europa.eu/en/notice/-/detail/254194-2025)

Signals with no tender (false alarms): 2021-01-13 Kokkolan kaupunki (3-11732995); 2022-12-05 Porin kaupunki (74-20007060); 2024-04-17 Salon kaupunki (74-20084205).
Tenders with no signal (misses): [ted:397274-2026](https://ted.europa.eu/en/notice/-/detail/397274-2026) 2026-06-10; [ted:392694-2026](https://ted.europa.eu/en/notice/-/detail/392694-2026) 2026-06-09; [ted:318032-2026](https://ted.europa.eu/en/notice/-/detail/318032-2026) 2026-05-08.

## Earlier claim
- {"where": "signals_summary.csv row infra-failures; infra-failures.md", "n_signals": null, "hit_rate": null, "median_lead_days": 189, "baseline": null, "verdict": "PARTIAL", "text": "9 hard pairs, lead 36-578 days, median 189; backward: 10 of 12 failure-caused TED temporary-premises procedures had a prior public signal; forward rate not measured"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
