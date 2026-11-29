# PARTIAL: TED next-notice field, old forms only (2021 to early 2024)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.47 (95% interval 1.44 to 1.50) over a baseline of 30%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 46442 in the file, 34128 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 14815 of 34128 (95% interval 43% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 43%; n=33870) |
| Baseline 2: matched organisations without the signal | 12% (8866 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.47 (95% interval 1.44 to 1.50) |
| Lift over matched organisations | 3.75 (95% interval 3.64 to 3.88) |
| Lead time (signal to tender) | median 563.0 days; middle half 341.0 to 1113.0; 99% at least 30 days ahead (n=14815) |
| Real tenders in scope | 589926; caught 27124 (4.6%); missed 562802 |
| Of those in Viran's dataset | 2988 in scope, 107 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 35231 | 34% (12115) | 3.4% (19881 of 589926) | 1.47 |
| balanced | 90 | 34128 | 43% (14815) | 4.6% (27124 of 589926) | 1.47 |
| wide | 270 | 27817 | 57% (15852) | 6.6% (39191 of 589926) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34128 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 43% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.47 (95% interval 1.44 to 1.50) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.75 (95% interval 3.64 to 3.88) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 563.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-12: before 40% (9592 of 23938), after 51% (5223 of 10190)

## Leakage
- Signals with any linked tender: 19388. Tender on or before the signal (and none after): 11. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 35 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 46442.

## Out of time
- cut 2022-10-12: before 40% (9592 of 23938), after 51% (5223 of 10190). Holds.

## Organisations
- 13112 organisations in the signals, 13112 found as buyers in the corpus (7738 exact name, 14 by name inside name, 2 by key words, 5358 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-16: Gmina Osieczna, Odbiór, transport i zagospodarowanie odpadów komunalnych z nieruchomości położonych na obszarze gminy Osieczna | Estimated timing for further notices: Rok 2024. | parsed window 2024-01-01..2024-12-31 (year) (302409-2021). [source](https://ted.europa.eu/en/notice/-/detail/302409-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-07-03, 1113 days later: Gmina Osieczna, Odbiór i transport odpadów komunalnych z nieruchomości położonych na obszarze Gminy Osieczna. [ted:394797-2024](https://ted.europa.eu/en/notice/-/detail/394797-2024)
- **Saw** 2021-12-03: France Télévisions, Accompagnement pour les prestations du service photo | Estimated timing for further notices: 30/11/2025 | parsed window 2025-11-30..2025-11-30 (date) (618416-2021). [source](https://ted.europa.eu/en/notice/-/detail/618416-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-28.  
  **Happened** 2025-12-01, 1459 days later: France Télévisions, Agence de marque. [ted:795826-2025](https://ted.europa.eu/en/notice/-/detail/795826-2025)
- **Saw** 2022-04-12: Gmina Dobromierz, Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych na terenie gminy Dobromierz w okresie od 1 lipca 2022 r. do 3 | Estimated timing for further notices: wrzesień 2023 r. | parsed window 2023-09-01..2023-09-30 (month) (192437-2022). [source](https://ted.europa.eu/en/notice/-/detail/192437-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-12-14.  
  **Happened** 2023-10-27, 563 days later: Gmina Dobromierz, Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych na terenie gminy Dobromierz  w okresie od 1 stycznia 2024 r. do 30 czerwca 2025 r.. [ted:657398-2023](https://ted.europa.eu/en/notice/-/detail/657398-2023)
- **Saw** 2022-09-02: Gmina Kościelisko, Zimowe utrzymanie dróg na terenie sołectw Gminy Kościelisko w sezonie 2022/2023 | Estimated timing for further notices: sierpień 2023 | parsed window 2023-08-01..2023-08-31 (month) (477947-2022). [source](https://ted.europa.eu/en/notice/-/detail/477947-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-08-09, 341 days later: Gmina Kościelisko, Zimowe utrzymanie dróg na terenie sołectw Gminy Kościelisko w sezonie 2023/2024. [ted:484766-2023](https://ted.europa.eu/en/notice/-/detail/484766-2023)
- **Saw** 2023-11-17: Przedsiębiorstwo Usług Komunalnych Sp. z o. o. w Ciechanowie, Odbiór i dalsze zagospodarowanie odpadów, folii mix o kodzie 15 01 02 z Instalacji Komunalnej w Woli Pawłowskiej | Estimated timing for further notices: II kwartał 2024 | parsed window 2024-04-01..2024-06-30 (quarter) (697915-2023). [source](https://ted.europa.eu/en/notice/-/detail/697915-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-08-01, 258 days later: Przedsiębiorstwo Usług Komunalnych Sp.  z o. o. w Ciechanowie, Odbiór i dalsze zagospodarowanie odpadów, folii mix o kodzie 15 01 02  z Instalacji Komunalnej w Woli Pawłowskiej. [ted:464154-2024](https://ted.europa.eu/en/notice/-/detail/464154-2024)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-05-31 Stadt Gengenbach (270381-2021); 2022-02-11 commune de maisons laffitte (74398-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
