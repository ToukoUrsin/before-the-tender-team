# PROVEN: TED prior notices with a planned date: other

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4079 in the file, 3582 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 2298 of 3582 (95% interval 63% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 64%; n=3582) |
| Baseline 2: matched organisations without the signal | 4.6% (2883 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 3.59 (95% interval 3.33 to 3.86) |
| Lift over matched organisations | 13.94 (95% interval 11.98 to 16.21) |
| Lead time (signal to tender) | median 41.0 days; middle half 19.0 to 79.0; 61% at least 30 days ahead (n=2298) |
| Real tenders in scope | 130744; caught 3787 (2.9%); missed 126957 |
| Of those in Viran's dataset | 2385 in scope, 117 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3789 | 49% (1871) | 1.9% (2490 of 130744) | 4.09 |
| balanced | 90 | 3582 | 64% (2298) | 2.9% (3787 of 130744) | 3.59 |
| wide | 270 | 2961 | 76% (2238) | 3.9% (5106 of 130744) | 2.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3582 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 63% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.59 (95% interval 3.33 to 3.86) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.94 (95% interval 11.98 to 16.21) over a baseline of 4.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-12: before 64% (1609 of 2517), after 65% (689 of 1065)

## Leakage
- Signals with any linked tender: 2944. Tender on or before the signal (and none after): 43. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 239 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4079.

## Out of time
- cut 2025-09-12: before 64% (1609 of 2517), after 65% (689 of 1065). Holds.

## Organisations
- 1198 organisations in the signals, 1197 found as buyers in the corpus (388 exact name, 1 by name inside name, 0 by key words, 808 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-28: Rīgas Tehniskā universitāte, Latvia – Lighting equipment and electric lamps – LED gaismekļu iegāde Rīgas Tehniskās universitātes vajadzībām | planned date of the contract notice (BT-127): 2024-07-17 | notice type pin-only (384255-2024). [source](https://ted.europa.eu/en/notice/-/detail/384255-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-10-15.  
  **Happened** 2024-07-17, 19 days later: Rīgas Tehniskā universitāte, LED gaismekļu iegāde Rīgas Tehniskās universitātes vajadzībām. [ted:427949-2024](https://ted.europa.eu/en/notice/-/detail/427949-2024)
- **Saw** 2024-07-19: Valsts akciju sabiedrība "Valsts nekustamie īpašumi", Latvia – Illuminated nameplates – Rakstniecības un mūzikas muzeja ekspozīcijas objektu mulāžu, etiķešu, navigācijas zīmju un izstādīšanas palīgrīku izgatavošana un uzstādīšana, informatīvās apskaņošanas sistēmas instalācija un papildus prožektoru iegāde | planned date of the contract notice (BT-127) (435548-2024). [source](https://ted.europa.eu/en/notice/-/detail/435548-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-10-30.  
  **Happened** 2024-08-29, 41 days later: Valsts akciju sabiedrība "Valsts nekustamie īpašumi", RMM ekspozīcijas objektu - mulāžu, etiķešu, navigācijas zīmju un izstādīšanas palīgrīku izgatavošana un uzstādīšana, informatīvās apskaņošanas sistēmas instalācija un prožektoru iegāde. [ted:519361-2024](https://ted.europa.eu/en/notice/-/detail/519361-2024)
- **Saw** 2026-01-30: Aizkraukles novada pašvaldība, Latvia – Food, beverages, tobacco and related products – Pārtikas produktu piegāde Aizkraukles pilsētas pirmsskolas izglītības iestādēm | planned date of the contract notice (BT-127): 2026-02-02 | notice type pin-only (68114-2026). [source](https://ted.europa.eu/en/notice/-/detail/68114-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-03.  
  **Happened** 2026-02-05, 6 days later: Aizkraukles novada pašvaldība, Pārtikas produktu piegāde Aizkraukles pilsētas pirmsskolas izglītības iestādēm.. [ted:82994-2026](https://ted.europa.eu/en/notice/-/detail/82994-2026)
- **Saw** 2026-03-16: DIPUTACIÓN DE BARCELONA, Spain – Storage media – Adquisición de equipamiento de red (CPD i WIFI) | planned date of the contract notice (BT-127): 2026-04-13 | notice type pin-rtl (178586-2026). [source](https://ted.europa.eu/en/notice/-/detail/178586-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-07-12.  
  **Happened** 2026-06-03, 79 days later: DIPUTACIÓN DE BARCELONA, Suministro de la solución integral (SaaS) de gestión de la copia de seguridad y restauración, en la nube, de la plataforma Microsoft 365 de la Diputación de Barcelona. [ted:379656-2026](https://ted.europa.eu/en/notice/-/detail/379656-2026)
- **Saw** 2026-04-27: Oslo Kommune v/ Økonomi- Og Forvaltningsetaten, Norway – Occupational clothing, special workwear and accessories – Framework agreement for work clothes, shoes and protective equipment. | planned date of the contract notice (BT-127): 2026-08-20 | notice type pin-only (284261-2026). [source](https://ted.europa.eu/en/notice/-/detail/284261-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-11-18.  
  **Happened** 2026-08-31, 126 days later: Oslo kommune v/ Økonomi- og forvaltningsetaten, Framework agreement for the purchase of work clothes, shoes and protective equipment.. [ted:598123-2026](https://ted.europa.eu/en/notice/-/detail/598123-2026)

Signals with no tender (false alarms): 2023-10-05 Ministry of Finance (599878-2023); 2024-08-12 KAMENOLOMY ČR s.r.o. (482697-2024); 2025-07-10 Centrum Informatyki Resortu Finansów (450959-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
