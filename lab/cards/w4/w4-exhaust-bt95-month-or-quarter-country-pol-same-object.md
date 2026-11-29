# PROVEN: TED next-notice field (day, month or quarter stated), buyers in POL (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 9164 in the file, 8651 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 4940 of 8651 (95% interval 56% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 57%; n=8651) |
| Baseline 2: matched organisations without the signal | 2.0% (1083 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 2.24 (95% interval 2.16 to 2.34) |
| Lift over matched organisations | 28.67 (95% interval 24.71 to 33.28) |
| Lead time (signal to tender) | median 366.0 days; middle half 325.0 to 427.0; 99% at least 30 days ahead (n=4940) |
| Real tenders in scope | 119476; caught 6064 (5.1%); missed 113412 |
| Of those in Viran's dataset | 308 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 8723 | 46% (3999) | 3.7% (4426 of 119476) | 2.49 |
| balanced | 90 | 8651 | 57% (4940) | 5.1% (6064 of 119476) | 2.24 |
| wide | 270 | 8431 | 63% (5302) | 6.3% (7479 of 119476) | 1.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8651 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 56% to 58% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.24 (95% interval 2.16 to 2.34) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 28.67 (95% interval 24.71 to 33.28) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 366.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-31: before 57% (3474 of 6073), after 57% (1466 of 2578)

## Leakage
- Signals with any linked tender: 5826. Tender on or before the signal (and none after): 4. Same procedure as the signal: 12. Share not ahead: 0.1%.
- Hits inside 7 days: 9 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 9164.

## Out of time
- cut 2023-03-31: before 57% (3474 of 6073), after 57% (1466 of 2578). Holds.

## Organisations
- 3027 organisations in the signals, 3027 found as buyers in the corpus (1260 exact name, 4 by name inside name, 1 by key words, 1762 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-04: Urząd Miasta Mszana Dolna, Zagospodarowanie odpadów komunalnych z terenu miasta Mszana Dolna | Estimated timing for further notices: LIPIEC 2022 | parsed window 2022-07-01..2022-07-31 (month) (397031-2021). [source](https://ted.europa.eu/en/notice/-/detail/397031-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2022-10-14.  
  **Happened** 2022-08-05, 366 days later: Urząd Miasta Mszana Dolna, Zagospodarowanie odpadów komunalnych z terenu miasta Mszana Dolna. [ted:428571-2022](https://ted.europa.eu/en/notice/-/detail/428571-2022)
- **Saw** 2022-04-08: Enea Elektrownia Połaniec Spółka Akcyjna, Dostawa i rozładunek wody amoniakalnej o stężeniu 24% ±0,9 % na potrzeby Enea Elektrownia Połaniec S.A. | Estimated timing for further notices: III-IV kwartał 2022r. | parsed window 2022-10-01..2022-12-31 (quarter) (187366-2022). [source](https://ted.europa.eu/en/notice/-/detail/187366-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-11-18, 224 days later: Enea Elektrownia Połaniec Spółka Akcyjna, „Dostawa i rozładunek wody amoniakalnej o stężeniu 24% ± 0,9% na potrzeby Enea Elektrownia Połaniec S.A. na okres 12 miesięcy”. [ted:637948-2022](https://ted.europa.eu/en/notice/-/detail/637948-2022)
- **Saw** 2022-09-14: Ośrodek Sportu i Rekreacji w Olsztynie, ŚWIADCZENIE KOMPLEKSOWEJ USŁUGI RATOWNIKÓW WODNYCH w obiektach Ośrodka Sportu i Rekreacji w Olsztynie: WCRS Aquasfera przy al. Piłsudskiego 69b i ZKOS | Estimated timing for further notices: listopad 2023 r. | parsed window 2023-11-01..2023-11-30 (month) (501313-2022). [source](https://ted.europa.eu/en/notice/-/detail/501313-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-11-15, 427 days later: Ośrodek Sportu i Rekreacji w Olsztynie, Świadczenie kompleksowej usługi ratowników wodnych w obiektach OSiR w Olsztynie w roku 2024. [ted:694858-2023](https://ted.europa.eu/en/notice/-/detail/694858-2023)
- **Saw** 2023-07-07: UNIWERSYTET WARSZAWSKI, SUKCESYWNA DOSTAWA SYSTEMU BEZPRZEWODOWEGO DOSTĘPU DO SIECI WIFI DO BUDYNKÓW UW | Estimated timing for further notices: II kwartał 2024 r. | parsed window 2024-04-01..2024-06-30 (quarter) (408403-2023). [source](https://ted.europa.eu/en/notice/-/detail/408403-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-05-27, 325 days later: Uniwersytet Warszawski, Sukcesywna dostawa systemu bezprzewodowego dostępu do sieci WIFI do budynków UW. [ted:309223-2024](https://ted.europa.eu/en/notice/-/detail/309223-2024)
- **Saw** 2024-03-21: Szpitale Pomorskie Sp. z o.o., SUKCESYWNE DOSTAWY SPRZĘTU EKSPLOATACYJNEGO DO BIOPSJI MAMMOTOMICZNEJ DLA SZPITALI POMORSKICH SP. Z O.O. | BT-95: Termin ogłoszenia kolejnego postępowania - marzec 2026 | parsed window 2026-03-01..2026-03-31 (month) (172018-2024). [source](https://ted.europa.eu/en/notice/-/detail/172018-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-04-02, 742 days later: Szpitale Pomorskie Sp. z o.o., SUKCESYWNE DOSTAWY SPRZĘTU EKSPLOATACYJNEGO DO BIOPSJI MAMMOTOMICZNEJ DLA SZPITALI POMORSKICH SP. Z O.O.. [ted:229971-2026](https://ted.europa.eu/en/notice/-/detail/229971-2026)

Signals with no tender (false alarms): 2023-01-30 Zespół Opieki Zdrowotnej w Dębicy (59898-2023); 2023-11-17 Zakład Utylizacji Odpadów sp. z o. o. (698322-2023); 2022-02-15 AMW Towarzystwo Budownicwa Społecznego "KWATERA" Sp. z o.o. (82348-2022).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
