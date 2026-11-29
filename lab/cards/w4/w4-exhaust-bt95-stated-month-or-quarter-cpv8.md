# PROVEN: TED next-notice field: the buyer names a day, month or quarter (same 8-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 22990 in the file, 17162 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 9013 of 17162 (95% interval 52% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 52%; n=17131) |
| Baseline 2: matched organisations without the signal | 9.7% (6602 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.76 (95% interval 1.72 to 1.81) |
| Lift over matched organisations | 5.40 (95% interval 5.15 to 5.66) |
| Lead time (signal to tender) | median 376.0 days; middle half 323.0 to 723.0; 99% at least 30 days ahead (n=9013) |
| Real tenders in scope | 405359; caught 14943 (3.7%); missed 390416 |
| Of those in Viran's dataset | 1870 in scope, 26 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 17844 | 41% (7322) | 2.7% (11019 of 405359) | 1.82 |
| balanced | 90 | 17162 | 53% (9013) | 3.7% (14943 of 405359) | 1.76 |
| wide | 270 | 15512 | 63% (9706) | 4.9% (19975 of 405359) | 1.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17162 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 52% to 53% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.76 (95% interval 1.72 to 1.81) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.40 (95% interval 5.15 to 5.66) over a baseline of 9.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 376.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-09: before 49% (5921 of 12034), after 60% (3092 of 5128)

## Leakage
- Signals with any linked tender: 11203. Tender on or before the signal (and none after): 12. Same procedure as the signal: 14. Share not ahead: 0.1%.
- Hits inside 7 days: 34 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 22990.

## Out of time
- cut 2022-12-09: before 49% (5921 of 12034), after 60% (3092 of 5128). Holds.

## Organisations
- 7804 organisations in the signals, 7804 found as buyers in the corpus (4176 exact name, 4 by name inside name, 1 by key words, 3623 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-03: Nadleśnictwo Krynki, Kompleksowy projekt ochrony gatunków i siedlisk przyrodniczych na obszarach zarządzanych przez PGL Lasy Państwowe | Estimated timing for further notices: II kwartał 2022 roku. | parsed window 2022-04-01..2022-06-30 (quarter) (219932-2021). [source](https://ted.europa.eu/en/notice/-/detail/219932-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2022-08-14.  
  **Happened** 2022-03-22, 323 days later: Nadleśnictwo Krynki, Kompleksowy projekt ochrony gatunków i siedlisk przyrodniczych na obszarach zarządzanych przez PGL Lasy Państwowe. [ted:149528-2022](https://ted.europa.eu/en/notice/-/detail/149528-2022)
- **Saw** 2022-02-04: Szpitale Pomorskie Sp. z o.o., SUKCESYWNE DOSTAWY URZĄDZEŃ DO ELEKTROTERAPII SERCA DO LOKALIZACJI W WEJHEROWIE | Estimated timing for further notices: Styczeń 2023 | parsed window 2023-01-01..2023-01-31 (month) (60476-2022). [source](https://ted.europa.eu/en/notice/-/detail/60476-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2023-04-16.  
  **Happened** 2023-02-15, 376 days later: Szpitale Pomorskie Sp. z o.o., SUKCESYWNE DOSTAWY URZĄDZEŃ DO ELEKTROTERAPII SERCA DO LOKALIZACJI W WEJHEROWIE. [ted:96506-2023](https://ted.europa.eu/en/notice/-/detail/96506-2023)
- **Saw** 2022-03-25: MITTELDEUTSCHER RUNDFUNK, Servicevertrag - Systembetrieb von Linux-Systemen und der Containerinfrastruktur | Estimated timing for further notices: 2. Quartal 2025 bzw. 2026 | parsed window 2025-04-01..2025-06-30 (quarter) (156557-2022). [source](https://ted.europa.eu/en/notice/-/detail/156557-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-07-11, 1204 days later: Mitteldeutscher Rundfunk (MDR) - AdöR, Einführung eines ARD Distribution Media Asset Management Systems (D-MAM). [ted:452435-2025](https://ted.europa.eu/en/notice/-/detail/452435-2025)
- **Saw** 2022-06-01: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Почистване на сградния фонд на МБАЛ „НКБ” ЕАД | Estimated timing for further notices: месец май 2024г. | parsed window 2024-05-01..2024-05-31 (month) (293579-2022). [source](https://ted.europa.eu/en/notice/-/detail/293579-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-05-24, 723 days later: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Почистване на сградния фонд на МБАЛ „НКБ” ЕАД. [ted:305841-2024](https://ted.europa.eu/en/notice/-/detail/305841-2024)
- **Saw** 2022-06-03: ОБЩИНА ВАРНА, Доставка на копирна хартия, амбалажна хартия, .................и други извън списъка на чл.12, ал.1, т.1 от ЗОП за нуждите на община Варна и второстеп | Estimated timing for further notices: март 2023г. | parsed window 2023-03-01..2023-03-31 (month) (296496-2022). [source](https://ted.europa.eu/en/notice/-/detail/296496-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2023-06-14.  
  **Happened** 2023-01-18, 229 days later: ОБЩИНА ВАРНА, „ Доставка на касови книги, приходни ордери, касови и сторни бележки, авансови отчети, папки, класьори, кутии, кашoни, кламери, кабари и други включени в списъка на чл.12, ал.1, т.1 от ЗОП “. [ted:32812-2023](https://ted.europa.eu/en/notice/-/detail/32812-2023)

Signals with no tender (false alarms): 2023-01-30 Zespół Opieki Zdrowotnej w Dębicy (59898-2023); 2021-04-16 Laboratoire national de métrologie et d'essais (188351-2021); 2022-02-04 centre hospitalier universitaire (60331-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
