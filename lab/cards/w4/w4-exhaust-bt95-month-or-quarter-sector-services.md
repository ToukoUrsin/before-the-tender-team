# PROVEN: TED next-notice field (day, month or quarter stated), sector services

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 11873 in the file, 8664 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 5040 of 8664 (95% interval 57% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 58%; n=8664) |
| Baseline 2: matched organisations without the signal | 10% (5392 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.83 (95% interval 1.76 to 1.89) |
| Lift over matched organisations | 5.76 (95% interval 5.40 to 6.15) |
| Lead time (signal to tender) | median 376.0 days; middle half 333.0 to 736.0; 99% at least 30 days ahead (n=5040) |
| Real tenders in scope | 299157; caught 7900 (2.6%); missed 291257 |
| Of those in Viran's dataset | 1157 in scope, 13 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 9031 | 46% (4132) | 1.9% (5814 of 299157) | 1.92 |
| balanced | 90 | 8664 | 58% (5040) | 2.6% (7900 of 299157) | 1.83 |
| wide | 270 | 7820 | 68% (5302) | 3.4% (10264 of 299157) | 1.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8664 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 57% to 59% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.83 (95% interval 1.76 to 1.89) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.76 (95% interval 5.40 to 6.15) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 376.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-21: before 55% (3311 of 6068), after 67% (1729 of 2596)

## Leakage
- Signals with any linked tender: 6131. Tender on or before the signal (and none after): 6. Same procedure as the signal: 6. Share not ahead: 0.1%.
- Hits inside 7 days: 26 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 11873.

## Out of time
- cut 2022-11-21: before 55% (3311 of 6068), after 67% (1729 of 2596). Holds.

## Organisations
- 5278 organisations in the signals, 5278 found as buyers in the corpus (2846 exact name, 3 by name inside name, 0 by key words, 2429 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-29: Gmina Celestynów, Odbiór, transport i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości z terenu gminy Celestynów | Estimated timing for further notices: I kwartał 2022 r. | parsed window 2022-01-01..2022-03-31 (quarter) (154787-2021). [source](https://ted.europa.eu/en/notice/-/detail/154787-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-05-15.  
  **Happened** 2022-02-25, 333 days later: Gmina Celestynów, Odbiór, transport i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości z terenu Gminy Celestynów. [ted:102770-2022](https://ted.europa.eu/en/notice/-/detail/102770-2022)
- **Saw** 2021-04-28: Gmina Miasto Kołobrzeg – Urząd Miasta Kołobrzeg, Likwidacja dzikich wysypisk i odpadów na terenie gminy miasta Kołobrzeg w 2021 r. | Estimated timing for further notices: I kwartał 2022 rok | parsed window 2022-01-01..2022-03-31 (quarter) (211534-2021). [source](https://ted.europa.eu/en/notice/-/detail/211534-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-05-15.  
  **Happened** 2021-12-28, 244 days later: Gmina Miasto Kołobrzeg - Urząd Miasta Kołobrzeg, Utrzymanie czystości i porządku w pasach drogowych ulic gminnych i innych ciągach komunikacyjnych w granicach administracyjnych miasta Kołobrzeg. [ted:670508-2021](https://ted.europa.eu/en/notice/-/detail/670508-2021)
- **Saw** 2021-10-11: Gmina Łubnice, Odbiór i zagospodarowanie odpadów komunalnych pochodzących z nieruchomości zamieszkałych z terenu gminy Łubnice | Estimated timing for further notices: IV kwartał 2023r. | parsed window 2023-10-01..2023-12-31 (quarter) (514150-2021). [source](https://ted.europa.eu/en/notice/-/detail/514150-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-10-17, 736 days later: Gmina Łubnice, Odbiór i zagospodarowanie odpadów komunalnych pochodzących z nieruchomości zamieszkałych z terenu gminy Łubnice. [ted:627199-2023](https://ted.europa.eu/en/notice/-/detail/627199-2023)
- **Saw** 2022-06-10: МЕДИЦИНСКИ УНИВЕРСИТЕТ, Отпечатване на материали за нуждите на Ректората и звената на Медицински университет – София за 2022 г. по 3 обособени позиции | Estimated timing for further notices: май 2023г. | parsed window 2023-05-01..2023-05-31 (month) (312413-2022). [source](https://ted.europa.eu/en/notice/-/detail/312413-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-06-21, 376 days later: МЕДИЦИНСКИ УНИВЕРСИТЕТ, Отпечатване на материали за нуждите на Ректората и звената на Медицински университет-София по 2 обособени позиции. [ted:369801-2023](https://ted.europa.eu/en/notice/-/detail/369801-2023)
- **Saw** 2022-11-18: Comune di Piacenza, SERVIZIO DI CONTROLLO QUALITA' REFEZIONE SCOLASTICA PRESSO I NIDI D'INFANZIA, SCUOLE STATALI D'INFANZIA PRIMARIE E SECONDARIE DI PRIMO GRADO DAL 1 GEN | Estimated timing for further notices: E' PREVISTA L'OPZIONE DI RINNOVO PER ULTERIORI 12 MESI OVVERO FINO AL 31/07/2026 | parsed window 2026-07-31.. (642941-2022). [source](https://ted.europa.eu/en/notice/-/detail/642941-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-10-29.  
  **Happened** 2026-06-19, 1309 days later: Comune di Piacenza, PROCEDURA APERTA PER L'AFFIDAMENTO DEL SERVIZIO DI CONTROLLO QUALIT DELLA RISTORAZIONE SCOLASTICA PRESSO I NIDI DINFANZIA COMUNALI E LE SCUOLE STATALI DINFANZIA, PRIMARIE E SECONDARIE DI PRIMO GRADO DEL COMUNE DI PIACENZA, PER IL PERIODO DAL 01/09/2026 AL 31/07/2029.. [ted:421685-2026](https://ted.europa.eu/en/notice/-/detail/421685-2026)

Signals with no tender (false alarms): 2023-01-30 Polskie Koleje Państwowe S.A. (59450-2023); 2021-04-30 Communauté communes Pays de Redon (216304-2021); 2022-01-28 commune de Mantes la Jolie (48305-2022).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
