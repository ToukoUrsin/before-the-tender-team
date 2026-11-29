# PARTIAL: TED next-notice field: the buyer states an interval (in 12 months, every 4 years)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.26 (95% interval 1.19 to 1.35) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 6740 in the file, 4743 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 1596 of 4743 (95% interval 32% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 34%; n=4743) |
| Baseline 2: matched organisations without the signal | 11% (4935 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.26 (95% interval 1.19 to 1.35) |
| Lift over matched organisations | 3.06 (95% interval 2.80 to 3.35) |
| Lead time (signal to tender) | median 681.5 days; middle half 357.0 to 1153.0; 100% at least 30 days ahead (n=1596) |
| Real tenders in scope | 228438; caught 4599 (2.0%); missed 223839 |
| Of those in Viran's dataset | 1185 in scope, 30 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 4953 | 28% (1389) | 1.5% (3410 of 228438) | 1.31 |
| balanced | 90 | 4743 | 34% (1596) | 2.0% (4599 of 228438) | 1.26 |
| wide | 270 | 4135 | 41% (1712) | 3.1% (7045 of 228438) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4743 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 32% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.26 (95% interval 1.19 to 1.35) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.06 (95% interval 2.80 to 3.35) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 681.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-19: before 33% (1085 of 3322), after 36% (511 of 1421)

## Leakage
- Signals with any linked tender: 2177. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6740.

## Out of time
- cut 2022-10-19: before 33% (1085 of 3322), after 36% (511 of 1421). Holds.

## Organisations
- 2735 organisations in the signals, 2735 found as buyers in the corpus (1866 exact name, 4 by name inside name, 1 by key words, 864 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-07: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Dostawa leków | Estimated timing for further notices: Termin obowiązywania umowy - 24 miesiące | parsed window 2023-04-07..2023-10-07 (relative) (341752-2021). [source](https://ted.europa.eu/en/notice/-/detail/341752-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-10-05.  
  **Happened** 2023-05-19, 681 days later: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Dostawa leków. [ted:296626-2023](https://ted.europa.eu/en/notice/-/detail/296626-2023)
- **Saw** 2021-10-19: ville de Saint-Germain-Lès-Corbeil, prestation D'Émission et de livraison de titres restaurant | Estimated timing for further notices: le marché est conclu pour 4 ans maximum | parsed window 2025-07-19..2026-01-19 (relative) (530426-2021). [source](https://ted.europa.eu/en/notice/-/detail/530426-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-17.  
  **Happened** 2025-10-22, 1464 days later: Commune de Saint Germain Lès Corbeil, PRESTATION D'ÉMISSION ET DE LIVRAISONS DE TITRES RESTAURANT. [ted:694828-2025](https://ted.europa.eu/en/notice/-/detail/694828-2025)
- **Saw** 2022-03-25: Warmińsko-Mazurskie Centrum Chorób Płuc w Olsztynie, DOSTAWY SPRZĘTU MEDYCZNEGO JEDNORAZOWEGO UŻYTKU ORAZ ODZIEŻY OCHRONNEJ | Estimated timing for further notices: Po 12 miesiącach | parsed window 2022-12-25..2023-06-25 (relative) (154704-2022). [source](https://ted.europa.eu/en/notice/-/detail/154704-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-06-24.  
  **Happened** 2023-03-17, 357 days later: Warmińsko-Mazurskie Centrum Chorób Płuc w Olsztynie, DOSTAWY SPRZĘTU MEDYCZNEGO JEDNORAZOWEGO I WIELORAZOWEGO UŻYTKU, ODZIEŻY OCHRONNEJ ORAZ  DOSTAWY IMPLANTÓW CHIRURGICZNYCH -ŁAT. [ted:161390-2023](https://ted.europa.eu/en/notice/-/detail/161390-2023)
- **Saw** 2023-06-22: Department of Agriculture Food and the Marine, Occupational Health Services | Estimated timing for further notices: In approximately 3 - 4 years. | parsed window 2026-03-22..2026-09-22 (relative) (373395-2023). [source](https://ted.europa.eu/en/notice/-/detail/373395-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-20.  
  **Happened** 2026-08-18, 1153 days later: Department of Agriculture Food and the Marine, Occupational Health Services for Temporary Veterinary Inspectors (TVIs) in Meat Plants. [ted:571393-2026](https://ted.europa.eu/en/notice/-/detail/571393-2026)
- **Saw** 2023-11-08: Śląskie Centrum Reumatologii, Ortopedii i Rehabilitacji w Ustroniu Sp. z o.o., Dostawy leków dla Centrum Reumatologii Sp. z o.o. postępowanie dwunaste. | Estimated timing for further notices: 12 miesięcy | parsed window 2024-08-08..2025-02-08 (relative) (677991-2023). [source](https://ted.europa.eu/en/notice/-/detail/677991-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-06.  
  **Happened** 2024-08-21, 287 days later: Śląskie Centrum reumatologii, Ortopedii i Rehabilitacji w Ustroniu Sp. z o.o., Dostawa leków dla Centrum Reumatologii Sp. z o.o. 
postępowanie dwunaste.. [ted:501628-2024](https://ted.europa.eu/en/notice/-/detail/501628-2024)

Signals with no tender (false alarms): 2023-01-30 syndicat mixte Val d'oise Numérique (60617-2023); 2021-04-07 European External Action Service, BA.SI.1.SEC2 — Resources and Logistics for Security in Delegations (172693-2021); 2022-02-04 préfet de la région Centre (59441-2022).
Tenders with no signal (misses): [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
