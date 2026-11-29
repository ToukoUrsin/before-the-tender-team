# PARTIAL: TED prior notices: planned date less than 60 days ahead

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice less than 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: lead time (median 25.0 days (need 30))

| | |
|---|---|
| Signals | 22845 in the file, 21034 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 15589 of 21034 (95% interval 74% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 74%; n=20991) |
| Baseline 2: matched organisations without the signal | 10% (7456 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 2.48 (95% interval 2.43 to 2.54) |
| Lift over matched organisations | 7.17 (95% interval 6.89 to 7.47) |
| Lead time (signal to tender) | median 25.0 days; middle half 9.0 to 48.0; 45% at least 30 days ahead (n=15589) |
| Real tenders in scope | 319007; caught 34910 (11%); missed 284097 |
| Of those in Viran's dataset | 4272 in scope, 536 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 21892 | 61% (13422) | 7.5% (23869 of 319007) | 2.91 |
| balanced | 90 | 21034 | 74% (15589) | 11% (34910 of 319007) | 2.48 |
| wide | 270 | 17383 | 83% (14427) | 15% (47426 of 319007) | 1.92 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21034 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 74% to 75% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.48 (95% interval 2.43 to 2.54) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.17 (95% interval 6.89 to 7.47) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-01: before 75% (11062 of 14728), after 72% (4527 of 6306)

## Leakage
- Signals with any linked tender: 18800. Tender on or before the signal (and none after): 316. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3038 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 22845.

## Out of time
- cut 2025-10-01: before 75% (11062 of 14728), after 72% (4527 of 6306). Holds.

## Organisations
- 4864 organisations in the signals, 4862 found as buyers in the corpus (1422 exact name, 2 by name inside name, 0 by key words, 3438 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-07: Region Nordjylland, Denmark – Window-cleaning services – Vinduespolering til Region Nordjyllylland - delaftale 3 - Aalborg Universitethospital, mv. | planned date of the contract notice (BT-127): 2023-11-10 | notice type pin-only (675670-2023). [source](https://ted.europa.eu/en/notice/-/detail/675670-2023)  
  **Predicted** If a prior information notice states a planned date of the contract notice less than 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-02-08.  
  **Happened** 2023-11-16, 9 days later: Region Nordjylland, Vinduespolering til Region Nordjyllylland - delaftale 3 - Aalborg Universitethospital, mv.. [ted:696247-2023](https://ted.europa.eu/en/notice/-/detail/696247-2023)
- **Saw** 2025-12-03: Madonas novada pašvaldība, Latvia – Design and execution of research and development – Dabas aizsardzības plāna izstrāde Aizsargājamam ainavu apvidum “Vestiena” | planned date of the contract notice (BT-127): 2026-01-05 | notice type pin-rtl (801524-2025). [source](https://ted.europa.eu/en/notice/-/detail/801524-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice less than 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-04-05.  
  **Happened** 2026-02-17, 76 days later: Madonas novada pašvaldība, Dabas aizsardzības plāna izstrāde aizsargājamo ainavu apvidum “Vestiena”. [ted:112527-2026](https://ted.europa.eu/en/notice/-/detail/112527-2026)
- **Saw** 2026-01-29: Rīgas valstspilsētas pašvaldības Centrālās administrācijas Iepirkumu pārvalde, Latvia – Cleaning and sanitation services – Konteinertipa sabiedrisko tualešu noma un apkalpošana Rīgas valstspilsētas pašvaldības teritorijā | planned date of the contract notice (BT-127): 2026-02-11 | notice type pin-only (66722-2026). [source](https://ted.europa.eu/en/notice/-/detail/66722-2026)  
  **Predicted** If a prior information notice states a planned date of the contract notice less than 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-12.  
  **Happened** 2026-03-18, 48 days later: Rīgas valstspilsētas pašvaldības Centrālās administrācijas Iepirkumu pārvalde, Konteinertipa sabiedrisko tualešu noma un apkalpošana Rīgas valstspilsētas pašvaldības teritorijā. [ted:187506-2026](https://ted.europa.eu/en/notice/-/detail/187506-2026)
- **Saw** 2026-04-03: Gulbenes novada pašvaldība, Latvia – Meat products – Gaļas un tās produktu piegāde Gulbenes novada izglītības iestāžu un sociālo aprūpes centru vajadzībām | planned date of the contract notice (BT-127): 2026-04-06 | notice type pin-only (231296-2026). [source](https://ted.europa.eu/en/notice/-/detail/231296-2026)  
  **Predicted** If a prior information notice states a planned date of the contract notice less than 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-07-05.  
  **Happened** 2026-04-28, 25 days later: Gulbenes novada pašvaldība, Gaļas un tās produktu piegāde Gulbenes novada izglītības iestāžu un sociālo aprūpes centru vajadzībām. [ted:290295-2026](https://ted.europa.eu/en/notice/-/detail/290295-2026)
- **Saw** 2026-04-24: SYKEHUSINNKJØP HF, Norway – Medical equipments, pharmaceuticals and personal care products – TMS machine for Ahus HF | planned date of the contract notice (BT-127): 2026-05-25 | notice type pin-only (281555-2026). [source](https://ted.europa.eu/en/notice/-/detail/281555-2026)  
  **Predicted** If a prior information notice states a planned date of the contract notice less than 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-08-23.  
  **Happened** 2026-04-27, 3 days later: SYKEHUSINNKJØP HF, Consumable equipment for MR for Helse Bergen.. [ted:285842-2026](https://ted.europa.eu/en/notice/-/detail/285842-2026)

Signals with no tender (false alarms): 2023-10-02 Ministerie van Infrastructuur en Waterstaat (593118-2023); 2024-09-27 Valsts policija (581780-2024); 2025-09-23 Rīgas Stradiņa universitāte (620407-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
