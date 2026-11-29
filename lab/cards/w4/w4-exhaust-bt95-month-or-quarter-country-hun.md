# PROVEN: TED next-notice field (day, month or quarter stated), buyers in HUN

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 394 in the file, 366 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 219 of 366 (95% interval 55% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 60%; n=366) |
| Baseline 2: matched organisations without the signal | 5.9% (224 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.85 (95% interval 1.56 to 2.19) |
| Lift over matched organisations | 9.93 (95% interval 6.57 to 15.01) |
| Lead time (signal to tender) | median 379.0 days; middle half 299.5 to 745.5; 100% at least 30 days ahead (n=219) |
| Real tenders in scope | 5249; caught 275 (5.2%); missed 4974 |
| Of those in Viran's dataset | 92 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 366 | 42% (153) | 3.7% (194 of 5249) | 1.67 |
| balanced | 90 | 366 | 60% (219) | 5.2% (275 of 5249) | 1.85 |
| wide | 270 | 345 | 71% (245) | 7.4% (391 of 5249) | 1.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 366 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 55% to 65% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.85 (95% interval 1.56 to 2.19) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.93 (95% interval 6.57 to 15.01) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 379.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-27: before 58% (148 of 256), after 65% (71 of 110)

## Leakage
- Signals with any linked tender: 275. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 394.

## Out of time
- cut 2023-03-27: before 58% (148 of 256), after 65% (71 of 110). Holds.

## Organisations
- 116 organisations in the signals, 116 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 103 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-08: MVM Paksi Atomerőmű Zártkörűen Működő Részvénytársaság, Nukleáris kárfelelősség biztosítás 2022. évre | Estimated timing for further notices: 2022. április | parsed window 2022-04-01..2022-04-30 (month) (287922-2021). [source](https://ted.europa.eu/en/notice/-/detail/287922-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-07-14.  
  **Happened** 2022-06-22, 379 days later: MVM Paksi Atomerőmű Zártkörűen Működő Részvénytársaság, Nukleáris kárfelelősség biztosítás 2023. évre. [ted:336629-2022](https://ted.europa.eu/en/notice/-/detail/336629-2022)
- **Saw** 2021-08-02: Innovációs és Technológiai Minisztérium, Lakossági üveg csom hull hasznosítása_MKB11/2021 | Estimated timing for further notices: 2022. II. negyedév | parsed window 2022-04-01..2022-06-30 (quarter) (391439-2021). [source](https://ted.europa.eu/en/notice/-/detail/391439-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-08-14.  
  **Happened** 2022-05-27, 298 days later: Innovációs és Technológiai Minisztérium, Lakossági üveg csom hull hasznosítása (MKB11/2022). [ted:285230-2022](https://ted.europa.eu/en/notice/-/detail/285230-2022)
- **Saw** 2022-04-06: Magyar Földgáztároló Zártkörűen Működő Részvénytársaság, Thomassen gázkompresszorokhoz alkatrészek-2022 | Estimated timing for further notices: 2025 I. negyedév | parsed window 2025-01-01..2025-03-31 (quarter) (181457-2022). [source](https://ted.europa.eu/en/notice/-/detail/181457-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-05-15.  
  **Happened** 2025-02-06, 1037 days later: Magyar Földgáztároló Zártkörűen Működő Részvénytársaság, Szivattyú és gyújtási rendszr alkatrészek DBR-2024. [ted:81233-2025](https://ted.europa.eu/en/notice/-/detail/81233-2025)
- **Saw** 2022-05-27: Innovációs és Technológiai Minisztérium, Ipari-ker. műanyag hull. gyűjt., haszn - MKB9/2022 | Estimated timing for further notices: 2022. IV. negyedév | parsed window 2022-10-01..2022-12-31 (quarter) (284955-2022). [source](https://ted.europa.eu/en/notice/-/detail/284955-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-12-21, 208 days later: Energiaügyi Minisztérium, Akku. gyűjtés, kezelés, haszn. átadás (MKB1/2023). [ted:712176-2022](https://ted.europa.eu/en/notice/-/detail/712176-2022)
- **Saw** 2024-09-25: Nemzeti Adó- és Vámhivatal, Zárjegy beszerzés 2025-26 évekre | BT-95: A további hirdetmények közzétételének tervezett ideje: 2026. augusztus-szeptember | parsed window 2026-08-01..2026-08-31 (month) (574696-2024). [source](https://ted.europa.eu/en/notice/-/detail/574696-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-11-14.  
  **Happened** 2026-10-05, 740 days later: Nemzeti Adó- és Vámhivatal, Zárjegy beszerzés 2027-2028 évekre. [ted:685119-2026](https://ted.europa.eu/en/notice/-/detail/685119-2026)

Signals with no tender (false alarms): 2023-01-04 Szegedi Tudományegyetem (6712-2023); 2021-02-19 Országgyűlés Hivatala (84990-2021); 2022-03-16 Óbudai Egyesített Bölcsődék (137329-2022).
Tenders with no signal (misses): [ted:824781-2026](https://ted.europa.eu/en/notice/-/detail/824781-2026) 2026-11-27; [ted:825276-2026](https://ted.europa.eu/en/notice/-/detail/825276-2026) 2026-11-27; [ted:825476-2026](https://ted.europa.eu/en/notice/-/detail/825476-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
