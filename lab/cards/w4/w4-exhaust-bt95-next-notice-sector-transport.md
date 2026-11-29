# PROVEN: TED next-notice field, sector transport

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2877 in the file, 1818 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 659 of 1818 (95% interval 34% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 36%; n=1818) |
| Baseline 2: matched organisations without the signal | 5.6% (3603 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.53 (95% interval 1.38 to 1.70) |
| Lift over matched organisations | 6.48 (95% interval 5.32 to 7.91) |
| Lead time (signal to tender) | median 714.0 days; middle half 352.5 to 1373.0; 100% at least 30 days ahead (n=659) |
| Real tenders in scope | 176855; caught 1052 (0.6%); missed 175803 |
| Of those in Viran's dataset | 767 in scope, 5 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1902 | 29% (557) | 0.4% (745 of 176855) | 1.67 |
| balanced | 90 | 1818 | 36% (659) | 0.6% (1052 of 176855) | 1.53 |
| wide | 270 | 1433 | 50% (714) | 0.9% (1590 of 176855) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1818 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 38% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.53 (95% interval 1.38 to 1.70) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.48 (95% interval 5.32 to 7.91) over a baseline of 5.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 714.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-20: before 33% (417 of 1272), after 44% (242 of 546)

## Leakage
- Signals with any linked tender: 940. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2877.

## Out of time
- cut 2022-09-20: before 33% (417 of 1272), after 44% (242 of 546). Holds.

## Organisations
- 1729 organisations in the signals, 1729 found as buyers in the corpus (1145 exact name, 2 by name inside name, 0 by key words, 582 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-31: ville de reims, fourniture de pièces détachées pour le parc d'engins de nettoiement | Estimated timing for further notices: le cas échéant, son renouvellement pourrait intervenir durant le 2ème semestre 2025 | parsed window 2025-01-01..2025-12-31 (year) (439238-2021). [source](https://ted.europa.eu/en/notice/-/detail/439238-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-09-18, 1479 days later: Ville de Reims, Fourniture de pièces détachées pour le parc d'engins de nettoiement. [ted:609047-2025](https://ted.europa.eu/en/notice/-/detail/609047-2025)
- **Saw** 2022-02-25: sigidurs, acquisition de contenants de pré-collecte et de pièces détachées | Estimated timing for further notices: janvier 2026 | parsed window 2026-01-01..2026-01-31 (month) (101063-2022). [source](https://ted.europa.eu/en/notice/-/detail/101063-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2025-11-28, 1372 days later: SIGIDURS, Acquisition de contenants de pré-collecte et de pièces détachées. [ted:792579-2025](https://ted.europa.eu/en/notice/-/detail/792579-2025)
- **Saw** 2022-07-05: Centrum Usług Wspólnych w Szamotułach, dowożenie dzieci do szkół w latach 2022-2023 | Estimated timing for further notices: Czerwiec 2023 roku. | parsed window 2023-06-01..2023-06-30 (month) (362059-2022). [source](https://ted.europa.eu/en/notice/-/detail/362059-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-09-13.  
  **Happened** 2023-06-22, 352 days later: Centrum Usług Wspólnych w Szamotułach, dowożenie dzieci do szkół w latach 2023-2024. [ted:377758-2023](https://ted.europa.eu/en/notice/-/detail/377758-2023)
- **Saw** 2022-12-23: Szpitale Pomorskie Sp. z o. o., Usługa transportu sanitarnego pacjentów Szpitali Pomorskich Sp. z o. o. dla lokalizacji w Gdyni przy ul. Powstania Styczniowego 1 i Wójta Radtkego 1 | Estimated timing for further notices: Październik 2024 | parsed window 2024-10-01..2024-10-31 (month) (720688-2022). [source](https://ted.europa.eu/en/notice/-/detail/720688-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-01-14.  
  **Happened** 2024-12-06, 714 days later: Szpitale Pomorskie Sp. z o.o., ŚWIADCZENIE USŁUG TRANSPORTU SANITARNEGO PACJENTÓW SZPITALI POMORSKICH SP. Z O.O.. [ted:746725-2024](https://ted.europa.eu/en/notice/-/detail/746725-2024)
- **Saw** 2023-07-14: Správa silnic Olomouckého kraje, příspěvková organizace, Dodávka průmyslové kamenné soli na zimní posyp vozovek 2023 - 2024 | Estimated timing for further notices: 01.06.2024 | parsed window 2024-06-01..2024-06-01 (date) (428697-2023). [source](https://ted.europa.eu/en/notice/-/detail/428697-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-30.  
  **Happened** 2024-04-16, 277 days later: Správa silnic Olomouckého kraje, příspěvková organizace, Dodávka samojízdného značkovacího stroje. [ted:222304-2024](https://ted.europa.eu/en/notice/-/detail/222304-2024)

Signals with no tender (false alarms): 2023-01-09 "Łódzka Kolej Aglomeracyjna" sp. z o.o. (14628-2023); 2021-04-30 Provincie Vlaams-Brabant (214515-2021); 2022-02-14 boucle nord de seine (78948-2022).
Tenders with no signal (misses): [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27; [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
