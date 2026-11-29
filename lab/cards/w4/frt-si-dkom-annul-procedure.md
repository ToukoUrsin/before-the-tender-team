# PARTIAL: Slovenia: the review commission annuls the whole procedure

**Idea.** When the Slovenian review body annuls the whole award procedure, the purchase is still needed, so the same buyer publishes a new call for the same object.
**Rule.** If the review commission annuls a whole award procedure (operative part 'razveljavi postopek oddaje javnega narocila'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being published.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Slovenian National Review Commission (Drzavna revizijska komisija, DKOM), published decisions

**Verdict: PARTIAL.** fails: lead time (median 21.0 days (need 30))

| | |
|---|---|
| Signals | 47 in the file, 43 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 20 of 43 (95% interval 33% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 47%; n=43) |
| Baseline 2: matched organisations without the signal | 0.9% (97 control organisations) |
| Same organisations, same length of time just before the signal | 60% |
| Lift over random days | 2.44 (95% interval 1.23 to 4.83) |
| Lift over matched organisations | 22.78 (95% interval 2.88 to 180.35) |
| Lead time (signal to tender) | median 21.0 days; middle half 12.2 to 31.5; 30% at least 30 days ahead (n=20) |
| Real tenders in scope | 7706; caught 67 (0.9%); missed 7639 |
| Of those in Viran's dataset | 56 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 46 | 41% (19) | 0.7% (52 of 7706) | 4.15 |
| balanced | 240 | 43 | 47% (20) | 0.9% (67 of 7706) | 2.44 |
| wide | 365 | 38 | 53% (20) | 1.0% (78 of 7706) | 2.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 33% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.44 (95% interval 1.23 to 4.83) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 22.78 (95% interval 2.88 to 180.35) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 47 of 47 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 21.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-24: before 43% (13 of 30), after 54% (7 of 13)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (15%). Signals dated by an archive copy or an estimate: 47. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-24: before 43% (13 of 30), after 54% (7 of 13). Holds.

## Organisations
- 42 organisations in the signals, 42 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 24 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-31: SPLOŠNA BOLNIŠNICA DR. JOŽETA POTRČA PTUJ, The review commission annuls the whole procedure | challenged notice 514283-2021: Uvedba novega, v slovenski zdravstveni prostor integriranega informacijskega sistema za podporo zdravstvu (018-185/2021). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2021122409532451/)  
  **Predicted** If the review commission annuls a whole award procedure (operative part 'razveljavi postopek oddaje javnega narocila'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being published. Window closes 2022-08-28.  
  **Happened** 2022-01-21, 21 days later: SPLOŠNA BOLNIŠNICA DR. JOŽETA POTRČA PTUJ, Uvedba novega, v slovenski zdravstveni prostor integriranega informacijskega sistema za podporo zdravstvu. [ted:34424-2022](https://ted.europa.eu/en/notice/-/detail/34424-2022)
- **Saw** 2022-10-06: MINISTRSTVO ZA INFRASTRUKTURO, The review commission annuls the whole procedure | challenged notice 398357-2021: Izbira koncesionarjev za izvajanje gospodarske javne službe javni linijski prevoz potnikov na območju Republike Slovenije (018-040/2022). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2022092910280972/)  
  **Predicted** If the review commission annuls a whole award procedure (operative part 'razveljavi postopek oddaje javnega narocila'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being published. Window closes 2023-06-03.  
  **Happened** 2023-01-10, 96 days later: MINISTRSTVO ZA INFRASTRUKTURO, Izbira koncesionarjev za izvajanje gospodarske javne službe javni linijski prevoz potnikov na območju Republike Slovenije. [ted:17198-2023](https://ted.europa.eu/en/notice/-/detail/17198-2023)
- **Saw** 2024-02-22: UNIVERZA V LJUBLJANI, The review commission annuls the whole procedure | challenged notice 453138-2023: Novogradnja UL VF (018-004/2024). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2024021508471027/)  
  **Predicted** If the review commission annuls a whole award procedure (operative part 'razveljavi postopek oddaje javnega narocila'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being published. Window closes 2024-10-19.  
  **Happened** 2024-02-26, 4 days later: UNIVERZA V LJUBLJANI, Novogradnja UL VF. [ted:116075-2024](https://ted.europa.eu/en/notice/-/detail/116075-2024)
- **Saw** 2025-07-03: MINISTRSTVO ZA ZDRAVJE, The review commission annuls the whole procedure | challenged notice 243036-2025: Prenova informacijskega sistema za potrebe Dispečerske službe zdravstva in mobilnih enot nujne medicinske pomoči (018-052/2025). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2025062612132815/)  
  **Predicted** If the review commission annuls a whole award procedure (operative part 'razveljavi postopek oddaje javnega narocila'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being published. Window closes 2026-02-28.  
  **Happened** 2025-07-10, 7 days later: MINISTRSTVO ZA ZDRAVJE, Prenova informacijskega sistema za potrebe Dispečerske službe zdravstva in mobilnih enot nujne medicinske pomoči. [ted:451686-2025](https://ted.europa.eu/en/notice/-/detail/451686-2025)
- **Saw** 2026-03-23: DRAVSKE ELEKTRARNE MARIBOR d.o.o., The review commission annuls the whole procedure | challenged notice 599733-2025: Gradbena dela za potrebe rekonstrukcije HE Formin in jezu Markovci - LOT A (018-137/2025). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2026031613515154/)  
  **Predicted** If the review commission annuls a whole award procedure (operative part 'razveljavi postopek oddaje javnega narocila'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being published. Window closes 2026-11-18.  
  **Happened** 2026-04-23, 31 days later: DRAVSKE ELEKTRARNE MARIBOR d.o.o., Gradbena dela za potrebe rekonstrukcije HE Formin in jezu Markovci - LOT A. [ted:278897-2026](https://ted.europa.eu/en/notice/-/detail/278897-2026)

Signals with no tender (false alarms): 2021-05-03 Ministrstvo za izobraževanje, znanost in šport (018-051/2021); 2022-10-24 Občina Kamnik (018-092/2022); 2023-08-07 MINISTRSTVO ZA NOTRANJE ZADEVE (018-082/2023).
Tenders with no signal (misses): [ted:825199-2026](https://ted.europa.eu/en/notice/-/detail/825199-2026) 2026-11-27; [ted:825575-2026](https://ted.europa.eu/en/notice/-/detail/825575-2026) 2026-11-27; [ted:826367-2026](https://ted.europa.eu/en/notice/-/detail/826367-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
