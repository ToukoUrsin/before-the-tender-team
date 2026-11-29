# PROVEN: TED next-notice field: the buyer names a day, month or quarter (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 22764 in the file, 17025 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 6377 of 17025 (95% interval 37% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 37%; n=16999) |
| Baseline 2: matched organisations without the signal | 1.4% (6575 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 2.27 (95% interval 2.18 to 2.36) |
| Lift over matched organisations | 27.17 (95% interval 23.90 to 30.90) |
| Lead time (signal to tender) | median 371.0 days; middle half 332.0 to 684.0; 99% at least 30 days ahead (n=6377) |
| Real tenders in scope | 403751; caught 7770 (1.9%); missed 395981 |
| Of those in Viran's dataset | 1855 in scope, 14 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 17695 | 28% (5013) | 1.4% (5539 of 403751) | 2.40 |
| balanced | 90 | 17025 | 37% (6377) | 1.9% (7770 of 403751) | 2.27 |
| wide | 270 | 15400 | 45% (7000) | 2.4% (9855 of 403751) | 1.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17025 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 37% to 38% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.27 (95% interval 2.18 to 2.36) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.17 (95% interval 23.90 to 30.90) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 371.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-12: before 34% (4112 of 11930), after 44% (2265 of 5095)

## Leakage
- Signals with any linked tender: 7992. Tender on or before the signal (and none after): 9. Same procedure as the signal: 12. Share not ahead: 0.1%.
- Hits inside 7 days: 11 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 22764.

## Out of time
- cut 2022-12-12: before 34% (4112 of 11930), after 44% (2265 of 5095). Holds.

## Organisations
- 7745 organisations in the signals, 7745 found as buyers in the corpus (4126 exact name, 4 by name inside name, 1 by key words, 3614 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-29: departement des pyrenees-orientales, action D'Insertion : Accompagnement Individualise Et Personnalise (Aip) | Estimated timing for further notices: septembre 2024 | parsed window 2024-09-01..2024-09-30 (month) (491830-2021). [source](https://ted.europa.eu/en/notice/-/detail/491830-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-16, 1083 days later: CONSEIL DEPARTEMENTAL DES PYRENEES-ORIENTALES, ACTION D'INSERTION : ACCOMPAGNEMENT INDIVIDUALISE ET PERSONNALISE (AIP). [ted:553473-2024](https://ted.europa.eu/en/notice/-/detail/553473-2024)
- **Saw** 2022-04-20: AMW Towarzystwo Budownicwa Społecznego "KWATERA" Sp. z o.o., Wykonywanie usług sprzątania nieruchomości zabudowanej położonej przy ul. Tymiankowej 5, 7, 9, 11, 13, 15 w Osielsku | Estimated timing for further notices: II kwartał 2024 r. | parsed window 2024-04-01..2024-06-30 (quarter) (209974-2022). [source](https://ted.europa.eu/en/notice/-/detail/209974-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-03-04, 684 days later: AMW Towarzystwo Budownictwa Społecznego "KWATERA" Sp. z o.o., Wykonywanie usług sprzątania nieruchomości zabudowanej położonej przy ul. Na Skarpie 49-54 w Lesznie.. [ted:132153-2024](https://ted.europa.eu/en/notice/-/detail/132153-2024)
- **Saw** 2022-10-07: ОБЩИНА ТЕРВЕЛ, Определяне на изпълнител за обществен превоз на пътници по автобусна линия КОЛАРЦИ – ДОБРИЧ - КОЛАРЦИ | Estimated timing for further notices: юли-август 2023 г. | parsed window 2023-08-01..2023-08-31 (month) (548643-2022). [source](https://ted.europa.eu/en/notice/-/detail/548643-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-10-13, 371 days later: ОБЩИНА ТЕРВЕЛ, Определяне на изпълнител за обществен превоз на пътници по автобусна линия ЗЪРНЕВО – ДОБРИЧ - ЗЪРНЕВО. [ted:618707-2023](https://ted.europa.eu/en/notice/-/detail/618707-2023)
- **Saw** 2023-03-08: Lasy Państwowe Nadleśnictwo Cybinka, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Cybinka w roku 2023 – IV przetarg nieograniczony | Estimated timing for further notices: Październik 2023 | parsed window 2023-10-01..2023-10-31 (month) (141860-2023). [source](https://ted.europa.eu/en/notice/-/detail/141860-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-10-27, 233 days later: Lasy Państwowe Nadleśnictwo Cybinka w Cybince, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Cybinka w roku 2024. [ted:651570-2023](https://ted.europa.eu/en/notice/-/detail/651570-2023)
- **Saw** 2023-05-02: ОБЩИНА КОСТИНБРОД, Текущ ремонт, рехабилитация на пътища и улици и поддържане на четвъртокласна пътна мрежа на територията на община Костинброд | Estimated timing for further notices: април 2024 г. | parsed window 2024-04-01..2024-04-30 (month) (261957-2023). [source](https://ted.europa.eu/en/notice/-/detail/261957-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-07-14.  
  **Happened** 2024-03-29, 332 days later: ОБЩИНА КОСТИНБРОД, Текущ ремонт, рехабилитация на пътища и улици и поддържане на четвъртокласна пътна мрежа на територията на община Костинброд. [ted:188911-2024](https://ted.europa.eu/en/notice/-/detail/188911-2024)

Signals with no tender (false alarms): 2023-01-30 Zespół Opieki Zdrowotnej w Dębicy (59898-2023); 2021-04-28 Poleski Park Narodowy (211601-2021); 2022-02-16 Szpital Uniwersytecki im. K.Marcinkowskiego w Zielonej Górze sp. z o.o. (83997-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
