# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in CZE

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.21 (95% interval 0.93 to 1.58) over a baseline of 48%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 102 in the file, 97 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 56 of 97 (95% interval 48% to 67%) |
| Baseline 1: same organisations, random days away from the signal's own window | 48% (organisation level; after the signal: 58%; n=97) |
| Baseline 2: matched organisations without the signal | 4.1% (139 control organisations) |
| Same organisations, same length of time just before the signal | 62% |
| Lift over random days | 1.21 (95% interval 0.93 to 1.58) |
| Lift over matched organisations | 12.56 (95% interval 5.01 to 31.45) |
| Lead time (signal to tender) | median 357.0 days; middle half 198.5 to 569.8; 96% at least 30 days ahead (n=56) |
| Real tenders in scope | 9674; caught 83 (0.9%); missed 9591 |
| Of those in Viran's dataset | 22 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 97 | 37% (36) | 0.4% (43 of 9674) | 0.96 |
| balanced | 90 | 97 | 58% (56) | 0.9% (83 of 9674) | 1.21 |
| wide | 270 | 96 | 65% (62) | 1.3% (124 of 9674) | 1.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 97 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 48% to 67% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.21 (95% interval 0.93 to 1.58) over a baseline of 48%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.56 (95% interval 5.01 to 31.45) over a baseline of 4.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 357.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-31: before 48% (33 of 69), after 82% (23 of 28)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 102.

## Out of time
- cut 2022-10-31: before 48% (33 of 69), after 82% (23 of 28). Holds.

## Organisations
- 43 organisations in the signals, 43 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 38 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-14: Technické služby města Olomouce, a.s., Odpady objemné a na skládku | Estimated timing for further notices: Září 2021. | parsed window 2021-09-01..2021-09-30 (month) (183626-2021). [source](https://ted.europa.eu/en/notice/-/detail/183626-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2021-12-14.  
  **Happened** 2021-10-22, 191 days later: Technické služby města Olomouce, a.s., Ostatní odpady. [ted:537837-2021](https://ted.europa.eu/en/notice/-/detail/537837-2021)
- **Saw** 2021-04-14: Technické služby města Olomouce, a.s., Elektromontážní práce na zařízeních veřejného osvětlení ve správě zadavatele | Estimated timing for further notices: Srpen 2022 | parsed window 2022-08-01..2022-08-31 (month) (183620-2021). [source](https://ted.europa.eu/en/notice/-/detail/183620-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-11-14.  
  **Happened** 2022-10-21, 555 days later: Technické služby města Olomouce, a.s., Elektromontážní práce na zařízeních veřejného osvětlení ve správě zadavatele. [ted:580433-2022](https://ted.europa.eu/en/notice/-/detail/580433-2022)
- **Saw** 2021-10-22: Technické služby města Olomouce, a.s., Ostatní odpady | Estimated timing for further notices: 10.2023 | parsed window 2023-10-01..2023-10-31 (month) (537837-2021). [source](https://ted.europa.eu/en/notice/-/detail/537837-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-11-03, 742 days later: Technické služby města Olomouce, a.s., Odstranění vybraných druhů odpadů kategorie nebezpečné a ostatní. [ted:668260-2023](https://ted.europa.eu/en/notice/-/detail/668260-2023)
- **Saw** 2022-06-20: Lesy České republiky, s.p., Dodávky pletiv a souvisejícího sortimentu pro podzim 2022 (rámcová dohoda) | Estimated timing for further notices: Oznámení o výsledku F03 31.8.2022 | parsed window 2022-08-31..2022-08-31 (date) (329518-2022). [source](https://ted.europa.eu/en/notice/-/detail/329518-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-11-29.  
  **Happened** 2022-08-03, 44 days later: Lesy České republiky, s.p., Dodávky pletiv a souvisejícího sortimentu pro podzim 2022 (rámcová dohoda) II. zadání. [ted:422720-2022](https://ted.europa.eu/en/notice/-/detail/422720-2022)
- **Saw** 2023-02-20: Údržba silnic Karlovarského kraje, a.s., Dodávka asfaltové emulze pro rok 2023 | Estimated timing for further notices: 15. 2. 2024 | parsed window 2024-02-01..2024-02-29 (month) (105506-2023). [source](https://ted.europa.eu/en/notice/-/detail/105506-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-05-15.  
  **Happened** 2024-02-12, 357 days later: Údržba silnic Karlovarského kraje, a.s., Dodávka asfaltové emulze pro rok 2024. [ted:88861-2024](https://ted.europa.eu/en/notice/-/detail/88861-2024)

Signals with no tender (false alarms): 2023-02-10 Město Nový Bor (88748-2023); 2021-09-20 České dráhy, a.s. (474632-2021); 2022-01-07 MVDr. Václav Osička (6130-2022).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27; [ted:825072-2026](https://ted.europa.eu/en/notice/-/detail/825072-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
