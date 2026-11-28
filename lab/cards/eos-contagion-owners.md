# PARTIAL: Another hospital's notice says your scanner model is end of service

**Idea.** When one hospital's tender states that a device model is end of service, every other known owner of that model should tender a replacement soon.
**Rule.** If a TED notice states that a device model is end of service, expect every other buyer known to own that model to publish a supply notice for the same device class within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices: the first notice stating end of service for a model, plus earlier notices of other buyers naming the same model (strict model match)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 0.83 (95% interval 0.45 to 1.53) over a baseline of 31%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.12 (95% interval 0.57 to 2.18) over a baseline of 23%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-01-11: before 23% (5 of 22), after 29% (8 of 28))

| | |
|---|---|
| Signals | 121 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 13 of 50 (95% interval 16% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 26%; n=50) |
| Baseline 2: matched organisations without the signal | 23% (460 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 0.83 (95% interval 0.45 to 1.53) |
| Lift over matched organisations | 1.12 (95% interval 0.57 to 2.18) |
| Lead time (signal to tender) | median 93.0 days; middle half 23.0 to 225.0; 69% at least 30 days ahead (n=13) |
| Real tenders in scope | 19644; caught 60 (0.3%); missed 19584 |
| Of those in Viran's dataset | 219 in scope, 0 caught |

## What to tune: how long we wait for the replacement tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 50 | 16% (8) | 0.2% (36 of 19644) | 0.80 |
| balanced | 365 | 50 | 26% (13) | 0.3% (60 of 19644) | 0.83 |
| wide | 540 | 22 | 27% (6) | 0.4% (73 of 19644) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 16% to 40% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.83 (95% interval 0.45 to 1.53) over a baseline of 31%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.12 (95% interval 0.57 to 2.18) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-11: before 23% (5 of 22), after 29% (8 of 28)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 121.

## Out of time
- cut 2024-01-11: before 23% (5 of 22), after 29% (8 of 28). Does not hold.

## Organisations
- 116 organisations in the signals, 116 found as buyers in the corpus (116 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-13: Specjalistyczny Szpital im.E.Szczeklika w Tarnowie, vzw Jessa Ziekenhuis stated in TED notice 91700-2023 that Philips Allura Xper is end of service; this owner named a Philips Allura Xper in its own TED notice 6412-2023 of 2023-01-04 (6412-2023). [source](https://ted.europa.eu/en/notice/-/detail/91700-2023)  
  **Predicted** If a TED notice states that a device model is end of service, expect every other buyer known to own that model to publish a supply notice for the same device class within 365 days. Window closes 2024-02-13.  
  **Happened** 2023-05-17, 93 days later: Specjalistyczny Szpital im.E.Szczeklika w Tarnowie, Dostawa systemu angiograficznego z wyposażeniem. [ted:293227-2023](https://ted.europa.eu/en/notice/-/detail/293227-2023)
- **Saw** 2025-06-18: Klinikum Dortmund gGmbH, Klinikum Altenburger Land GmbH stated in TED notice 392156-2025 that Siemens Artis zee/zeego is end of service; this owner named a Siemens Artis zee/zeego in its own TED notice 206003-2023 of 2023-04-07 (206003-2023). [source](https://ted.europa.eu/en/notice/-/detail/392156-2025)  
  **Predicted** If a TED notice states that a device model is end of service, expect every other buyer known to own that model to publish a supply notice for the same device class within 365 days. Window closes 2026-06-18.  
  **Happened** 2025-07-11, 23 days later: Klinikum Dortmund, Klinikum Dortmund: Durchleuchtungs- und Angiographieanlagen, CT, Upgrades CT&MRT. [ted:452042-2025](https://ted.europa.eu/en/notice/-/detail/452042-2025)
- **Saw** 2025-06-18: Podhalański Szpital Specjalistyczny im. Jana Pawła II, Klinikum Altenburger Land GmbH stated in TED notice 392156-2025 that Siemens Artis zee/zeego is end of service; this owner named a Siemens Artis zee/zeego in its own TED notice 601522-2023 of 2023-10-06 (601522-2023). [source](https://ted.europa.eu/en/notice/-/detail/392156-2025)  
  **Predicted** If a TED notice states that a device model is end of service, expect every other buyer known to own that model to publish a supply notice for the same device class within 365 days. Window closes 2026-06-18.  
  **Happened** 2026-01-29, 225 days later: Podhalański Szpital Specjalistyczny im. Jana Pawła II w Nowym Targu, Dostawa i dzierżawa sprzętu do Pracowni Hemodynamiki. [ted:66159-2026](https://ted.europa.eu/en/notice/-/detail/66159-2026)
- **Saw** 2025-06-18: Wojskowy Instytut Medyczny, Klinikum Altenburger Land GmbH stated in TED notice 392156-2025 that Siemens Artis zee/zeego is end of service; this owner named a Siemens Artis zee/zeego in its own TED notice 141545-2023 of 2023-03-08 (141545-2023). [source](https://ted.europa.eu/en/notice/-/detail/392156-2025)  
  **Predicted** If a TED notice states that a device model is end of service, expect every other buyer known to own that model to publish a supply notice for the same device class within 365 days. Window closes 2026-06-18.  
  **Happened** 2025-06-25, 7 days later: Wojskowy Instytut Medyczny – Państwowy Instytut Badawczy, Dostawa angiografu wraz z wykonaniem prac remontowo – adaptacyjnych pomieszczeń  Wojskowego Instytutu Medycznego - PIB. [ted:408183-2025](https://ted.europa.eu/en/notice/-/detail/408183-2025)
- **Saw** 2025-06-18: Pohjois-Savon hyvinvointialue, Klinikum Altenburger Land GmbH stated in TED notice 392156-2025 that Siemens Artis zee/zeego is end of service; this owner named a Siemens Artis zee/zeego in its own TED notice 77225-2025 of 2025-02-05 (77225-2025). [source](https://ted.europa.eu/en/notice/-/detail/392156-2025)  
  **Predicted** If a TED notice states that a device model is end of service, expect every other buyer known to own that model to publish a supply notice for the same device class within 365 days. Window closes 2026-06-18.  
  **Happened** 2026-02-02, 229 days later: Servica Oy, Toimenpidekardiologian tarvikkeet. [ted:72689-2026](https://ted.europa.eu/en/notice/-/detail/72689-2026)

Signals with no tender (false alarms): 2023-02-13 AZIENDA ULSS N. 7 PEDEMONTANA (57158-2023); 2024-01-11 SPITALUL CLINIC JUDETEAN MURES (61172-2023); 2025-06-18 Inwestycje Medyczne Łódzkiego sp. z o.o. (794701-2023).
Tenders with no signal (misses): [ted:824755-2026](https://ted.europa.eu/en/notice/-/detail/824755-2026) 2026-11-27; [ted:824879-2026](https://ted.europa.eu/en/notice/-/detail/824879-2026) 2026-11-27; [ted:824978-2026](https://ted.europa.eu/en/notice/-/detail/824978-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/eos-contagion.md; work/eos-contagion/stage2_strict.json", "n_signals": 50, "hit_rate": 0.12, "median_lead_days": null, "baseline": 0.24, "verdict": "DEAD", "text": "strict owners, 365 days: 6 of 50 tendered the class (12%) vs 22 of 93 control owners of models without a statement (24%); 180 days 3/50 vs 18/93; 540 days 6/22 vs 17/52. No contagion effect."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
