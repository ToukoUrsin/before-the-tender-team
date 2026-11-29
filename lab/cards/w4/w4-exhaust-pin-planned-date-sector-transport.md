# PROVEN: TED prior notices with a planned date: transport

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2297 in the file, 1975 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 1247 of 1975 (95% interval 61% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 63%; n=1975) |
| Baseline 2: matched organisations without the signal | 3.9% (2873 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 2.74 (95% interval 2.51 to 2.99) |
| Lift over matched organisations | 16.26 (95% interval 13.03 to 20.31) |
| Lead time (signal to tender) | median 48.0 days; middle half 18.0 to 96.0; 63% at least 30 days ahead (n=1247) |
| Real tenders in scope | 105668; caught 2278 (2.2%); missed 103390 |
| Of those in Viran's dataset | 1797 in scope, 42 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2069 | 49% (1023) | 1.4% (1511 of 105668) | 2.95 |
| balanced | 90 | 1975 | 63% (1247) | 2.2% (2278 of 105668) | 2.74 |
| wide | 270 | 1678 | 74% (1235) | 2.9% (3116 of 105668) | 2.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1975 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 61% to 65% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.74 (95% interval 2.51 to 2.99) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.26 (95% interval 13.03 to 20.31) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-10: before 61% (851 of 1384), after 67% (396 of 591)

## Leakage
- Signals with any linked tender: 1591. Tender on or before the signal (and none after): 14. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 151 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2297.

## Out of time
- cut 2025-07-10: before 61% (851 of 1384), after 67% (396 of 591). Holds.

## Organisations
- 989 organisations in the signals, 989 found as buyers in the corpus (325 exact name, 0 by name inside name, 0 by key words, 664 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-06: Etelä-Karjalan hyvinvointialue, Finland – Transport services (excl. Waste transport) – Tietopyyntö/Markkinavuoropuhelu Vainajien siirtokuljetukset Etelä-Karjalan hyvinvointialueella | planned date of the contract notice (BT-127): 2024-09-18 | notice type pin-only (472619-2024). [source](https://ted.europa.eu/en/notice/-/detail/472619-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-17.  
  **Happened** 2024-09-23, 48 days later: Etelä-Karjalan hyvinvointialue, Vainajien siirtokuljetukset Etelä-Karjalan hyvinvointialueella. [ted:569569-2024](https://ted.europa.eu/en/notice/-/detail/569569-2024)
- **Saw** 2024-09-11: Valsts aizsardzības loģistikas un iepirkumu centrs, Latvia – Parts and accessories for vehicles and their engines – Kaujas grupas transportlīdzekļu rezerves daļu iegāde | planned date of the contract notice (BT-127): 2024-12-06 | notice type pin-only (544291-2024). [source](https://ted.europa.eu/en/notice/-/detail/544291-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-06.  
  **Happened** 2024-12-16, 96 days later: Valsts aizsardzības loģistikas un iepirkumu centrs, Kaujas grupas transportlīdzekļu rezerves daļu iegāde. [ted:768788-2024](https://ted.europa.eu/en/notice/-/detail/768788-2024)
- **Saw** 2025-06-27: Suomenlinnan hoitokunta, Finland – Water transport services – Tietopyyntö: Suomenlinnan vesibussiliikenteen kilpailutus 2026–2028 | planned date of the contract notice (BT-127): 2025-10-31 | notice type pin-only (414900-2025). [source](https://ted.europa.eu/en/notice/-/detail/414900-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-01-29.  
  **Happened** 2025-12-16, 172 days later: Suomenlinnan hoitokunta, KÄYTTÖOIKEUSSOPIMUS SUOMENLINNAN VESIREITTILIIKENTEEN LIIKENNÖINNISTÄ. [ted:836520-2025](https://ted.europa.eu/en/notice/-/detail/836520-2025)
- **Saw** 2025-07-11: Parque Científico y Tecnológico de Bizkaia, S.A. - Parque Científico y Tecnológico de Bizkaia, Spain – Passenger cars – Suministro en régimen de renting o arrendamiento, de vehículos para Parque Tecnológico de Euskadi. | planned date of the contract notice (BT-127): 2025-07-24 | notice type pin-only (453852-2025). [source](https://ted.europa.eu/en/notice/-/detail/453852-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-10-22.  
  **Happened** 2025-07-29, 18 days later: Parque Científico y Tecnológico de Bizkaia, S.A. - Parque Científico y Tecnológico de Bizkaia, Suministro en régimen de renting o arrendamiento de vehículos para Parque Tecnológico de Euskadi.. [ted:495864-2025](https://ted.europa.eu/en/notice/-/detail/495864-2025)
- **Saw** 2026-03-25: Aizkraukles novada pašvaldība, Latvia – Motor vehicles – Jaunu automašīnu piegāde Aizkraukles novada pašvaldībai | planned date of the contract notice (BT-127): 2026-03-26 | notice type pin-only (207026-2026). [source](https://ted.europa.eu/en/notice/-/detail/207026-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-06-24.  
  **Happened** 2026-03-30, 5 days later: Aizkraukles novada pašvaldība, Jaunu automašīnu piegāde Aizkraukles novada pašvaldībai. [ted:216195-2026](https://ted.europa.eu/en/notice/-/detail/216195-2026)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-08-14 Dienvidkurzemes novada pašvaldība (491311-2024); 2025-04-24 Keski-Uudenmaan hyvinvointialue (263573-2025).
Tenders with no signal (misses): [ted:824591-2026](https://ted.europa.eu/en/notice/-/detail/824591-2026) 2026-11-27; [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
