# PROVEN: TED next-notice field (day, month or quarter stated), buyers in FIN

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 175 in the file, 82 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 41 of 82 (95% interval 39% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 50%; n=82) |
| Baseline 2: matched organisations without the signal | 11% (186 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.95 (95% interval 1.27 to 2.98) |
| Lift over matched organisations | 4.46 (95% interval 2.35 to 8.49) |
| Lead time (signal to tender) | median 842.0 days; middle half 597.0 to 1053.0; 93% at least 30 days ahead (n=41) |
| Real tenders in scope | 9951; caught 112 (1.1%); missed 9839 |
| Of those in Viran's dataset | 341 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 108 | 38% (41) | 0.9% (87 of 9951) | 1.92 |
| balanced | 90 | 82 | 50% (41) | 1.1% (112 of 9951) | 1.95 |
| wide | 270 | 70 | 60% (42) | 1.6% (155 of 9951) | 1.48 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 82 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 39% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.95 (95% interval 1.27 to 2.98) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.46 (95% interval 2.35 to 8.49) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 842.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-04: before 49% (28 of 57), after 52% (13 of 25)

## Leakage
- Signals with any linked tender: 51. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 175.

## Out of time
- cut 2023-01-04: before 49% (28 of 57), after 52% (13 of 25). Holds.

## Organisations
- 61 organisations in the signals, 61 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 30 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-24: Keravan kaupunki, Maarakennuksen / Kunnossapidon kiviainekset 2021 | Estimated timing for further notices: 2/2022. | parsed window 2022-02-01..2022-02-28 (month) (94298-2021). [source](https://ted.europa.eu/en/notice/-/detail/94298-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-05-15.  
  **Happened** 2022-02-09, 350 days later: Keravan kaupunki, Maarakennuksen ja kunnossapidon kiviainekset 2022 + 1. [ted:70814-2022](https://ted.europa.eu/en/notice/-/detail/70814-2022)
- **Saw** 2021-03-31: Puolustuskiinteistöt, Maa-ainekset Puolustuskiinteistöt Rovaniemi ja Sodankylä | Estimated timing for further notices: 5/2024 | parsed window 2024-05-01..2024-05-31 (month) (159189-2021). [source](https://ted.europa.eu/en/notice/-/detail/159189-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-04-23, 1119 days later: Puolustuskiinteistöt, Maa-ainekset Puolustuskiinteistöt Etelä-Suomen palvelualue Raasepori, Kirkkonummi, Helsinki, Kanta-Häme ja Päijät-Häme. [ted:241054-2024](https://ted.europa.eu/en/notice/-/detail/241054-2024)
- **Saw** 2021-04-12: Järvenpään kaupunki, Oppilaskuljetukset 2021—2023 (2023—2024) | Estimated timing for further notices: v. 2024 | parsed window 2024-05-01..2024-05-31 (month) (178475-2021). [source](https://ted.europa.eu/en/notice/-/detail/178475-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-02-29, 1053 days later: Järvenpään kaupunki, Oppilaskuljetukset ja muut tilausajot. [ted:125559-2024](https://ted.europa.eu/en/notice/-/detail/125559-2024)
- **Saw** 2023-02-20: Varsinais-Suomen hyvinvointialue, Lääkevalmisteiden ja niihin rinnastettavien tuotteiden yhteishankinta hankintakaudeksi 1.1.2024-31.12.2025 | Estimated timing for further notices: Kevätkaudella v. 2025. | parsed window 2025-05-01..2025-05-31 (month) (106191-2023). [source](https://ted.europa.eu/en/notice/-/detail/106191-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-06-11, 842 days later: HUS Group, the joint authority for Helsinki and Uusimaa, HIV-infektion ehkäisyyn ja hoitoon tarkoitetut lääkevalmisteet sekä HBV- ja HDV-infektion hoitoon tarkoitetut lääkevalmisteet hankintakaudelle 1.1.2026 - 31.12.2027. [ted:372903-2025](https://ted.europa.eu/en/notice/-/detail/372903-2025)
- **Saw** 2023-02-22: Toholammin kunta, Maatalousyrittäjien lomituspalveluiden hankinta Toholammin paikallisyksikölle | Estimated timing for further notices: Seuraavan vastaavan hankinnan ajankohta on 1.11.2024 tai jos optio käytetään 1.11.2025. Uusi sopimuskausi voimaan 1.3.2025 tai 1.3.2026. | parsed window 2024-11-01..2024-11-01 (date) (113230-2023). [source](https://ted.europa.eu/en/notice/-/detail/113230-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-01-30.  
  **Happened** 2024-10-11, 597 days later: Toholammin kunta, Maatalousyrittäjien lomituspalveluiden hankinta Toholammin paikallisyksikölle. [ted:614982-2024](https://ted.europa.eu/en/notice/-/detail/614982-2024)

Signals with no tender (false alarms): 2023-03-08 Oy Helsingin Yhteiskoulu ja Reaalilukio (142913-2023); 2021-02-10 Rovaniemen kaupunki (69206-2021); 2021-07-05 Kaarinan kaupunki (336010-2021).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27; [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
