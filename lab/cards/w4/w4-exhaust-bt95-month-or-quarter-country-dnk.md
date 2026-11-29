# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in DNK

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.29 (95% interval 0.73 to 2.26) over a baseline of 23%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-06-03: before 34% (16 of 47), after 20% (4 of 20))

| | |
|---|---|
| Signals | 128 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 20 of 67 (95% interval 20% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 30%; n=67) |
| Baseline 2: matched organisations without the signal | 2.4% (110 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.29 (95% interval 0.73 to 2.26) |
| Lift over matched organisations | 9.76 (95% interval 2.46 to 38.79) |
| Lead time (signal to tender) | median 1439.0 days; middle half 1252.5 to 1486.5; 100% at least 30 days ahead (n=20) |
| Real tenders in scope | 5379; caught 63 (1.2%); missed 5316 |
| Of those in Viran's dataset | 158 in scope, 3 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 71 | 20% (14) | 0.7% (39 of 5379) | 0.97 |
| balanced | 90 | 67 | 30% (20) | 1.2% (63 of 5379) | 1.29 |
| wide | 270 | 54 | 44% (24) | 2.0% (110 of 5379) | 1.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 20% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.29 (95% interval 0.73 to 2.26) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.76 (95% interval 2.46 to 38.79) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1439.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-06-03: before 34% (16 of 47), after 20% (4 of 20)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 128.

## Out of time
- cut 2022-06-03: before 34% (16 of 47), after 20% (4 of 20). Does not hold.

## Organisations
- 49 organisations in the signals, 49 found as buyers in the corpus (41 exact name, 0 by name inside name, 0 by key words, 8 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-10: Region Sjælland, Telefoniydelser og -løsninger | Estimated timing for further notices: Januar 2025. | parsed window 2025-01-01..2025-01-31 (month) (120836-2021). [source](https://ted.europa.eu/en/notice/-/detail/120836-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-04-16.  
  **Happened** 2025-02-07, 1430 days later: Region Hovedstaden, Offentligt EU udbud vedr. Telefoniydelser og Løsninger. [ted:86317-2025](https://ted.europa.eu/en/notice/-/detail/86317-2025)
- **Saw** 2021-08-27: Region Syddanmark, Udbud af infusions- og transfusionssæt samt slanger | Estimated timing for further notices: September 2024 | parsed window 2024-09-01..2024-09-30 (month) (433027-2021). [source](https://ted.europa.eu/en/notice/-/detail/433027-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-08-20, 1089 days later: Region Midtjylland, OP-Sug. [ted:497761-2024](https://ted.europa.eu/en/notice/-/detail/497761-2024)
- **Saw** 2021-09-01: Fødevarestyrelsen, Udbud af Eksportcertifikater | Estimated timing for further notices: Oktober 2025 | parsed window 2025-10-01..2025-10-31 (month) (441555-2021). [source](https://ted.europa.eu/en/notice/-/detail/441555-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-09-26, 1486 days later: Fødevarestyrelsen, Eksportcertifikatpapir til Fødevarestyrelsen. [ted:631103-2025](https://ted.europa.eu/en/notice/-/detail/631103-2025)
- **Saw** 2022-03-09: Fællesindkøb Midt, Udbud af tandplejeydelser til Hedensted Kommune | Estimated timing for further notices: August 2023 | parsed window 2023-08-01..2023-08-31 (month) (124727-2022). [source](https://ted.europa.eu/en/notice/-/detail/124727-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-10-06, 576 days later: Fællesindkøb Midt, Tandplejeydelser til Hedensted Kommune. [ted:602311-2023](https://ted.europa.eu/en/notice/-/detail/602311-2023)
- **Saw** 2022-08-19: Danmarks Nationalbank, Tender for a Framework Agreement on the delivery of calypso BA and TA consultants | Estimated timing for further notices: Q3 2026 | parsed window 2026-07-01..2026-09-30 (quarter) (453892-2022). [source](https://ted.europa.eu/en/notice/-/detail/453892-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-11-13.  
  **Happened** 2026-09-18, 1491 days later: Danmarks Nationalbank, Udbud af kontrakt om it-arbejdspladser, enhedsadministration og servicedesk. [ted:644608-2026](https://ted.europa.eu/en/notice/-/detail/644608-2026)

Signals with no tender (false alarms): 2023-02-03 Skatteforvaltningen v/Administrations- og Servicestyrelsen (73945-2023); 2021-06-16 Skatteforvaltningen (302423-2021); 2022-01-31 Danish Defence Acquisition and Logistics Organisation (51434-2022).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825077-2026](https://ted.europa.eu/en/notice/-/detail/825077-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
