# PARTIAL: TED prior notices with a planned date: medical

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.37 (95% interval 1.33 to 1.42) over a baseline of 62%; need 1.5 with the lower end above 1.2); fails: lead time (median 22.0 days (need 30))

| | |
|---|---|
| Signals | 3755 in the file, 3266 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 85%: 2766 of 3266 (95% interval 83% to 86%) |
| Baseline 1: same organisations, random days away from the signal's own window | 62% (organisation level; after the signal: 85%; n=3266) |
| Baseline 2: matched organisations without the signal | 15% (1343 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 1.37 (95% interval 1.33 to 1.42) |
| Lift over matched organisations | 5.76 (95% interval 5.30 to 6.27) |
| Lead time (signal to tender) | median 22.0 days; middle half 7.0 to 53.0; 42% at least 30 days ahead (n=2766) |
| Real tenders in scope | 66143; caught 6448 (9.8%); missed 59695 |
| Of those in Viran's dataset | 1612 in scope, 223 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3439 | 75% (2577) | 7.8% (5142 of 66143) | 1.46 |
| balanced | 90 | 3266 | 85% (2766) | 9.8% (6448 of 66143) | 1.37 |
| wide | 270 | 2709 | 91% (2459) | 12% (7786 of 66143) | 1.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3266 scoreable signals (need 30)
- PASS **hit rate**: 85%, 95% interval 83% to 86% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.37 (95% interval 1.33 to 1.42) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.76 (95% interval 5.30 to 6.27) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 22.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-09: before 84% (1915 of 2288), after 87% (851 of 978)

## Leakage
- Signals with any linked tender: 3303. Tender on or before the signal (and none after): 51. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 640 (23%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3755.

## Out of time
- cut 2025-09-09: before 84% (1915 of 2288), after 87% (851 of 978). Holds.

## Organisations
- 516 organisations in the signals, 516 found as buyers in the corpus (200 exact name, 1 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-21: VSIA „Paula Stradiņa klīniskā universitātes slimnīca”, Latvia – Medical equipments, pharmaceuticals and personal care products – Funkcionālo gultu piegāde | planned date of the contract notice (BT-127): 2023-12-22 | notice type pin-rtl (706605-2023). [source](https://ted.europa.eu/en/notice/-/detail/706605-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-03-21.  
  **Happened** 2023-11-24, 3 days later: VSIA „Paula Stradiņa klīniskā universitātes slimnīca”, Pārsienamo materiālu un brūču kopšanas piederumu piegāde. [ted:715964-2023](https://ted.europa.eu/en/notice/-/detail/715964-2023)
- **Saw** 2024-07-08: Etelä-Pohjanmaan hyvinvointialue, Finland – Medical equipments, pharmaceuticals and personal care products – TIETOPYYNTÖ: INSULIINIPUMPUT, GLUKOOSIMITTARIT JA MUUT DIABETESTARVIKKEET | planned date of the contract notice (BT-127): 2024-09-02 | notice type pin-only (404104-2024). [source](https://ted.europa.eu/en/notice/-/detail/404104-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-01.  
  **Happened** 2024-08-30, 53 days later: Etelä-Pohjanmaan hyvinvointialue, Piendiagnostiset terveydenhuollon laitteet ja tarvikkeet. [ted:521579-2024](https://ted.europa.eu/en/notice/-/detail/521579-2024)
- **Saw** 2025-02-18: SIA „Rīgas Austrumu klīniskā universitātes slimnīca”, Latvia – Medical equipments, pharmaceuticals and personal care products – Inoperablu ļaundabīgu audzēju augstas precizitātes robotizētas perkutānās termālās ablācijas laboratorija” īstenošanai nepieciešamo ablācijas ģeneratoru noma un saderīgu vienreizlietojamo materiālu iegāde” | planned date of th (108348-2025). [source](https://ted.europa.eu/en/notice/-/detail/108348-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-25.  
  **Happened** 2025-02-25, 7 days later: SIA „Rīgas Austrumu klīniskā universitātes slimnīca”, Robotizētās ablācijas navigācijas iekārtas un komplektācijas noma un ar to saderīgu vienreizlietojamo materiālu iegāde. [ted:125073-2025](https://ted.europa.eu/en/notice/-/detail/125073-2025)
- **Saw** 2025-05-20: Pohjois-Pohjanmaan hyvinvointialue, Finland – Medical equipments – TIETOPYYNTÖ - 202539 Leikkausrobotti pehmytkudoskirurgiaan | planned date of the contract notice (BT-127): 2025-08-01 | notice type pin-only (323595-2025). [source](https://ted.europa.eu/en/notice/-/detail/323595-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-10-30.  
  **Happened** 2025-06-11, 22 days later: Pohjois-Pohjanmaan hyvinvointialue, Intratekaaliset implantoitavat pumput. [ted:376701-2025](https://ted.europa.eu/en/notice/-/detail/376701-2025)
- **Saw** 2025-07-30: HUS-yhtymä, Finland – Operating theatre devices and instruments – Jäykän endoskopian laitteistot ja instrumentaatiot sekä niihin liittyvät tarvikkeet knk-kirurgiaan | planned date of the contract notice (BT-127): 2025-12-22 | notice type pin-only (497493-2025). [source](https://ted.europa.eu/en/notice/-/detail/497493-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-03-22.  
  **Happened** 2025-11-10, 103 days later: HUS-yhtymä, HUS 463-2025 Instrumentit 2025-2030 (DPS). [ted:744334-2025](https://ted.europa.eu/en/notice/-/detail/744334-2025)

Signals with no tender (false alarms): 2023-10-11 Erasmus MC (615714-2023); 2024-09-04 Radboud Universitair Medisch Centrum/Radboudumc (529443-2024); 2025-06-10 Universitätsklinikum des Saarlandes (372040-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824643-2026](https://ted.europa.eu/en/notice/-/detail/824643-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
