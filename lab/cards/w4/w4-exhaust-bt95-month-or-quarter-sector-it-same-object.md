# PARTIAL: TED next-notice field (day, month or quarter stated), sector it (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 8.6% to 15% (lower end must reach 10%))

| | |
|---|---|
| Signals | 639 in the file, 375 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 43 of 375 (95% interval 8.6% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.2% (organisation level; after the signal: 11%; n=375) |
| Baseline 2: matched organisations without the signal | 0.1% (1251 control organisations) |
| Same organisations, same length of time just before the signal | 5.6% |
| Lift over random days | 3.48 (95% interval 1.89 to 6.42) |
| Lift over matched organisations | 48.33 (95% interval 6.02 to 387.81) |
| Lead time (signal to tender) | median 1028.0 days; middle half 727.5 to 1421.0; 100% at least 30 days ahead (n=43) |
| Real tenders in scope | 63905; caught 49 (0.1%); missed 63856 |
| Of those in Viran's dataset | 209 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 400 | 7.2% (29) | 0.1% (31 of 63905) | 3.41 |
| balanced | 90 | 375 | 11% (43) | 0.1% (49 of 63905) | 3.48 |
| wide | 270 | 281 | 16% (45) | 0.1% (62 of 63905) | 2.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 375 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.6% to 15% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.48 (95% interval 1.89 to 6.42) over a baseline of 3.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 48.33 (95% interval 6.02 to 387.81) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1028.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-15: before 7.6% (20 of 262), after 20% (23 of 113)

## Leakage
- Signals with any linked tender: 63. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 639.

## Out of time
- cut 2022-07-15: before 7.6% (20 of 262), after 20% (23 of 113). Holds.

## Organisations
- 407 organisations in the signals, 407 found as buyers in the corpus (289 exact name, 0 by name inside name, 0 by key words, 118 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-01: Dataport AöR, Puppet-Handelspartner | Estimated timing for further notices: Januar 2026 | parsed window 2026-01-01..2026-01-31 (month) (54122-2022). [source](https://ted.europa.eu/en/notice/-/detail/54122-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2026-02-25, 1485 days later: Dataport AöR, Puppet-Handelspartner. [ted:131313-2026](https://ted.europa.eu/en/notice/-/detail/131313-2026)
- **Saw** 2022-02-18: syage, maintien en Condition Opérationnelle(Mco)Et Infogérance totale(hors hébergement)du Système Informatique du Syage | Estimated timing for further notices: sauf en cas de non reconduction, le marché sera relancé en janvier 2026 | parsed window 2026-01-01..2026-01-31 (month) (89646-2022). [source](https://ted.europa.eu/en/notice/-/detail/89646-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2026-01-08, 1420 days later: SYAGE, Maintien en Condition Opérationnelle(MCO)et Infogérance totale(hors hébergement)du Système Informatique du SyAGE. [ted:9948-2026](https://ted.europa.eu/en/notice/-/detail/9948-2026)
- **Saw** 2022-08-05: Miasto Łódź - Urząd Miasta Łodzi, Utrzymanie infrastruktury IT Obszarowego Systemu Sterowania Ruchem | Estimated timing for further notices: III kwartał 2024 | parsed window 2024-07-01..2024-09-30 (quarter) (428624-2022). [source](https://ted.europa.eu/en/notice/-/detail/428624-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-11-13.  
  **Happened** 2024-08-01, 727 days later: Miasto Łódź - Urząd Miasta Łodzi, Utrzymanie infrastruktury IT Obszarowego Systemu Sterowania Ruchem w Łodzi. [ted:463957-2024](https://ted.europa.eu/en/notice/-/detail/463957-2024)
- **Saw** 2023-10-17: Miasto Łódź - Urząd Miasta Łodzi, Świadczenie usługi wsparcia technicznego dla urządzeń sieciowych Palo Alto Networks | Estimated timing for further notices: III kwartał 2026 | parsed window 2026-07-01..2026-09-30 (quarter) (628547-2023). [source](https://ted.europa.eu/en/notice/-/detail/628547-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-11-13.  
  **Happened** 2026-08-10, 1028 days later: Miasto Łódź - Urząd Miasta Łodzi, Świadczenie usługi wsparcia technicznego dla urządzeń sieciowych Palo Alto Networks. [ted:552934-2026](https://ted.europa.eu/en/notice/-/detail/552934-2026)
- **Saw** 2023-10-27: Sąd Apelacyjny w Warszawie, Zakup usługi wsparcia technicznego wraz z licencją oprogramowania dla urządzeń zabezpieczenia brzegu sieci na potrzeby sądów apelacji warszawskiej | Estimated timing for further notices: IV kwartał 2024 r. | parsed window 2024-10-01..2024-12-31 (quarter) (652194-2023). [source](https://ted.europa.eu/en/notice/-/detail/652194-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-11-19, 389 days later: Sąd Apelacyjny w Warszawie, Zakup usługi wsparcia technicznego wraz z licencją oprogramowania dla urządzeń zabezpieczenia brzegu sieci na potrzeby sądów apelacji warszawskiej. [ted:706042-2024](https://ted.europa.eu/en/notice/-/detail/706042-2024)

Signals with no tender (false alarms): 2023-01-09 crpnpac (13010-2023); 2021-06-25 Rijksuniversiteit Groningen (318482-2021); 2022-02-28 afld (106728-2022).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
