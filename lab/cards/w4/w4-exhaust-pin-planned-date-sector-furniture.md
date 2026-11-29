# PROVEN: TED prior notices with a planned date: furniture

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 714 in the file, 647 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 462 of 647 (95% interval 68% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 71%; n=647) |
| Baseline 2: matched organisations without the signal | 4.5% (973 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 4.10 (95% interval 3.44 to 4.88) |
| Lift over matched organisations | 15.68 (95% interval 10.98 to 22.38) |
| Lead time (signal to tender) | median 39.0 days; middle half 15.0 to 75.0; 58% at least 30 days ahead (n=462) |
| Real tenders in scope | 53435; caught 768 (1.4%); missed 52667 |
| Of those in Viran's dataset | 1132 in scope, 18 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 678 | 54% (366) | 0.9% (487 of 53435) | 4.60 |
| balanced | 90 | 647 | 71% (462) | 1.4% (768 of 53435) | 4.10 |
| wide | 270 | 525 | 82% (428) | 1.9% (1014 of 53435) | 2.69 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 647 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 68% to 75% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.10 (95% interval 3.44 to 4.88) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.68 (95% interval 10.98 to 22.38) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-24: before 71% (322 of 453), after 72% (140 of 194)

## Leakage
- Signals with any linked tender: 553. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 58 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 714.

## Out of time
- cut 2025-10-24: before 71% (322 of 453), after 72% (140 of 194). Holds.

## Organisations
- 323 organisations in the signals, 323 found as buyers in the corpus (121 exact name, 0 by name inside name, 0 by key words, 202 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-20: Latvijas Biozinātņu un tehnoloģiju universitāte, Latvia – Racking – Augu audzēšanas vajadzībām aprīkotas plauktu sistēmas piegāde | planned date of the contract notice (BT-127): 2023-12-04 | notice type pin-only (703179-2023). [source](https://ted.europa.eu/en/notice/-/detail/703179-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-03-03.  
  **Happened** 2023-12-05, 15 days later: Latvijas Biozinātņu un tehnoloģiju universitāte, Augu audzēšanas vajadzībām aprīkotas plauktu sistēmas piegāde LBTU vajadzībām. [ted:738097-2023](https://ted.europa.eu/en/notice/-/detail/738097-2023)
- **Saw** 2024-11-15: Politie, Netherlands – Domestic appliances – Witgoed apparatuur | planned date of the contract notice (BT-127): 2024-11-26 | notice type pin-only (696603-2024). [source](https://ted.europa.eu/en/notice/-/detail/696603-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-02-24.  
  **Happened** 2025-01-29, 75 days later: Politie, EA Witgoed Apparatuur. [ted:60221-2025](https://ted.europa.eu/en/notice/-/detail/60221-2025)
- **Saw** 2025-06-05: Jelgavas valstspilsētas pašvaldība, Latvia – Cleaning and polishing products – Saimniecības preču piegāde Jelgavas izglītības pārvaldes un izglītības iestāžu vajadzībām | planned date of the contract notice (BT-127): 2025-07-01 | notice type pin-only (363568-2025). [source](https://ted.europa.eu/en/notice/-/detail/363568-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-29.  
  **Happened** 2025-07-14, 39 days later: Jelgavas valstspilsētas pašvaldība, Saimniecības preču piegāde Jelgavas izglītības pārvaldes un izglītības iestāžu vajadzībām. [ted:457651-2025](https://ted.europa.eu/en/notice/-/detail/457651-2025)
- **Saw** 2025-08-14: Valsts SIA Nacionālais rehabilitācijas centrs Vaivari, Latvia – Furniture (incl. office furniture), furnishings, domestic appliances (excl. lighting) and cleaning products – Mēbeļu un aprīkojuma iegāde rehabilitācijas centra aprīkošanai (izgatavošana un/vai piegāde, uzstādīšana) | planned date of the contract notice (BT-127): 2025-08-15 | notice type pi (533198-2025). [source](https://ted.europa.eu/en/notice/-/detail/533198-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-11-13.  
  **Happened** 2025-08-19, 5 days later: Valsts SIA Nacionālais rehabilitācijas centrs Vaivari, Mēbeļu un aprīkojuma iegāde rehabilitācijas centra aprīkošanai (izgatavošana un/vai piegāde, uzstādīšana). [ted:539560-2025](https://ted.europa.eu/en/notice/-/detail/539560-2025)
- **Saw** 2026-06-11: Ādažu novada pašvaldība, Latvia – Furniture (incl. office furniture), furnishings, domestic appliances (excl. lighting) and cleaning products – Mēbeļu piegāde un uzstādīšana PII Podniekos | planned date of the contract notice (BT-127): 2026-07-14 | notice type pin-rtl (402476-2026). [source](https://ted.europa.eu/en/notice/-/detail/402476-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-10-12.  
  **Happened** 2026-10-02, 113 days later: Ādažu novada pašvaldība, Medmāsas kabineta, noliktavu un publisko telpu aprīkojuma piegāde Ādažu novada jaunajai pirmsskolas izglītības iestādei. [ted:681127-2026](https://ted.europa.eu/en/notice/-/detail/681127-2026)

Signals with no tender (false alarms): 2023-10-31 Smiltenes novada pašvaldība (665705-2023); 2024-09-24 Inkoop Uitvoeringscentrum Dienst Justitiële Inrichtingen (IUC DJI) (572086-2024); 2025-08-29 Universitätsklinikum Münster (565449-2025).
Tenders with no signal (misses): [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27; [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
