# PARTIAL: TED next-notice field, buyers in DNK

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.33 (95% interval 1.07 to 1.67) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 704 in the file, 335 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 122 of 335 (95% interval 31% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 36%; n=335) |
| Baseline 2: matched organisations without the signal | 7.0% (202 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.33 (95% interval 1.07 to 1.67) |
| Lift over matched organisations | 5.08 (95% interval 3.37 to 7.66) |
| Lead time (signal to tender) | median 1395.5 days; middle half 1154.2 to 1485.2; 100% at least 30 days ahead (n=122) |
| Real tenders in scope | 11465; caught 248 (2.2%); missed 11217 |
| Of those in Viran's dataset | 252 in scope, 23 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 357 | 26% (94) | 1.5% (175 of 11465) | 1.17 |
| balanced | 90 | 335 | 36% (122) | 2.2% (248 of 11465) | 1.33 |
| wide | 270 | 218 | 44% (96) | 3.1% (357 of 11465) | 1.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 335 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 31% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.33 (95% interval 1.07 to 1.67) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.08 (95% interval 3.37 to 7.66) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1395.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-15: before 37% (87 of 234), after 35% (35 of 101)

## Leakage
- Signals with any linked tender: 175. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 704.

## Out of time
- cut 2022-06-15: before 37% (87 of 234), after 35% (35 of 101). Holds.

## Organisations
- 198 organisations in the signals, 198 found as buyers in the corpus (128 exact name, 0 by name inside name, 0 by key words, 70 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-24: HOFOR A/S, Teknisk rådgivning 2021+ spildevand | Estimated timing for further notices: 2025 | parsed window 2025-01-01..2025-12-31 (year) (95331-2021). [source](https://ted.europa.eu/en/notice/-/detail/95331-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-05-16, 1542 days later: HOFOR A/S, Teknisk rådgivning TR2025+ for Spildevand. [ted:318379-2025](https://ted.europa.eu/en/notice/-/detail/318379-2025)
- **Saw** 2022-03-16: Odense Kommune, Vikarydelser vedrørende rengørings- og køkkenpersonale | Estimated timing for further notices: medio 2025 eller medio 2026, såfremt forlængelsesmuligheden udnyttes | parsed window 2025-05-01..2025-08-31 (part) (138280-2022). [source](https://ted.europa.eu/en/notice/-/detail/138280-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-29.  
  **Happened** 2025-05-13, 1154 days later: Odense Kommune, Revisionsydelser. [ted:302134-2025](https://ted.europa.eu/en/notice/-/detail/302134-2025)
- **Saw** 2022-07-08: Finansiel Stabilitet, Directors and Officers Liability Insurance — Primary Layer | Estimated timing for further notices: Summer 2023 or 2024 | parsed window 2023-06-01..2023-08-31 (season) (370040-2022). [source](https://ted.europa.eu/en/notice/-/detail/370040-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-10-14.  
  **Happened** 2023-09-15, 434 days later: Finansiel Stabilitet, Directors and Officers Liability Insurance — Primary Layer. [ted:555474-2023](https://ted.europa.eu/en/notice/-/detail/555474-2023)
- **Saw** 2022-08-17: Aalborg Kommune, Udbud af rammeaftale vedr. levering og montering af gardiner og indvendig solafskærmning til Aalborg Kommune (genudbud) | Estimated timing for further notices: 2026 | parsed window 2026-01-01..2026-12-31 (year) (449492-2022). [source](https://ted.europa.eu/en/notice/-/detail/449492-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-09-08, 1483 days later: Aalborg kommune, EU-udbud vedrørende levering og montering af gardiner og indvendig solafskærmning. [ted:617178-2026](https://ted.europa.eu/en/notice/-/detail/617178-2026)
- **Saw** 2022-11-16: Region Hovedstaden, Udbud (genudbud) af Cochlear og Benforankrede BAHS implantater samt tilbehør | Estimated timing for further notices: 2026 | parsed window 2026-01-01..2026-12-31 (year) (635437-2022). [source](https://ted.europa.eu/en/notice/-/detail/635437-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-09-10, 1394 days later: Region Hovedstaden, Produkter til thoraxkirurgi og perfusion. [ted:622836-2026](https://ted.europa.eu/en/notice/-/detail/622836-2026)

Signals with no tender (false alarms): 2023-01-10 Danmarks Nationalbank (16033-2023); 2021-07-21 Fredericia Kommune (369979-2021); 2022-03-08 Indkøbsfællesskabet Nordsjælland v/Hillerød Kommune (121679-2022).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
