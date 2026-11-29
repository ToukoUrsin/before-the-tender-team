# PROVEN: TED prior notices: planned date at least 60 days ahead

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 12203 in the file, 9752 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 6109 of 9752 (95% interval 62% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 63%; n=9752) |
| Baseline 2: matched organisations without the signal | 15% (5741 control organisations) |
| Same organisations, same length of time just before the signal | 46% |
| Lift over random days | 1.53 (95% interval 1.49 to 1.57) |
| Lift over matched organisations | 4.29 (95% interval 4.08 to 4.51) |
| Lead time (signal to tender) | median 94.0 days; middle half 46.0 to 155.0; 82% at least 30 days ahead (n=6109) |
| Real tenders in scope | 243003; caught 19069 (7.8%); missed 223934 |
| Of those in Viran's dataset | 3569 in scope, 518 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 10599 | 52% (5532) | 5.9% (14316 of 243003) | 1.48 |
| balanced | 90 | 9752 | 63% (6109) | 7.8% (19069 of 243003) | 1.53 |
| wide | 270 | 8192 | 74% (6075) | 11% (26468 of 243003) | 1.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9752 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 62% to 64% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.53 (95% interval 1.49 to 1.57) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.29 (95% interval 4.08 to 4.51) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 94.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-21: before 62% (4252 of 6840), after 64% (1857 of 2912)

## Leakage
- Signals with any linked tender: 8155. Tender on or before the signal (and none after): 29. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 317 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 12203.

## Out of time
- cut 2025-05-21: before 62% (4252 of 6840), after 64% (1857 of 2912). Holds.

## Organisations
- 2870 organisations in the signals, 2870 found as buyers in the corpus (1070 exact name, 0 by name inside name, 0 by key words, 1800 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-18: DIPUTACIÓN DE BARCELONA, Spain – Life insurance services – CCCB: Póliza de seguros | planned date of the contract notice (BT-127): 2024-04-01 | notice type pin-rtl (34699-2024). [source](https://ted.europa.eu/en/notice/-/detail/34699-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-06-30.  
  **Happened** 2024-06-21, 155 days later: DIPUTACIÓN DE BARCELONA, Póliza de seguro de responsabilidad patrimonial de la Diputación de Barcelona, de sus organismos públicos dependientes y de determinados entes instrumentales participados por la Diputación de Barcelona. [ted:369518-2024](https://ted.europa.eu/en/notice/-/detail/369518-2024)
- **Saw** 2024-11-05: HUS-yhtymä, Finland – Real estate services – Markkinakartoitus ja tietopyyntö koskien eräiden HUS:in kiinteistöpalvelujen mahdollisesta järjestämisestä ulkoistetun sopimuskumppanin toimesta | planned date of the contract notice (BT-127): 2025-06-01 | notice type pin-only (673121-2024). [source](https://ted.europa.eu/en/notice/-/detail/673121-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-08-30.  
  **Happened** 2025-06-30, 237 days later: HUS-yhtymä, HUS Kiinteistöpalvelut. [ted:419292-2025](https://ted.europa.eu/en/notice/-/detail/419292-2025)
- **Saw** 2025-04-04: AUTOROUTES DU SUD DE LA FRANCE (ASF), France – Construction, foundation and surface works for highways, roads – A8/A51 - Création de la liaison Lyon/Gap phase 2 – Marché TOACER | planned date of the contract notice (BT-127): 2025-10-01 | notice type pin-only (218630-2025). [source](https://ted.europa.eu/en/notice/-/detail/218630-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-30.  
  **Happened** 2025-07-07, 94 days later: AUTOROUTES DU SUD DE LA FRANCE (ASF), A10 – Section Saint Aubin/Virsac – Entretien des chaussées. [ted:438678-2025](https://ted.europa.eu/en/notice/-/detail/438678-2025)
- **Saw** 2025-05-19: HUS-yhtymä, Finland – Biopsy needles – HUS 394-2024 Biopsiatarvikkeet / TIETOPYYNTÖ | planned date of the contract notice (BT-127): 2025-10-01 | notice type pin-only (319786-2025). [source](https://ted.europa.eu/en/notice/-/detail/319786-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-30.  
  **Happened** 2025-07-04, 46 days later: HUS-yhtymä, Terveydenhuollon näytteenottotarvikkeet DPS. [ted:435071-2025](https://ted.europa.eu/en/notice/-/detail/435071-2025)
- **Saw** 2026-02-10: Stadt Gunzenhausen, Germany – Construction work – Schlammentwässerung | planned date of the contract notice (BT-127): 2026-04-29 | notice type pin-only (95105-2026). [source](https://ted.europa.eu/en/notice/-/detail/95105-2026)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-07-28.  
  **Happened** 2026-02-24, 14 days later: Stadt Gunzenhausen, Ertüchtigung der Kläranlage 2026 - Schlammentwässerung. [ted:129225-2026](https://ted.europa.eu/en/notice/-/detail/129225-2026)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-07-18 Ziekenhuisnetwerk Antwerpen vzw (432243-2024); 2025-04-07 Landskrona kommun (221262-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
