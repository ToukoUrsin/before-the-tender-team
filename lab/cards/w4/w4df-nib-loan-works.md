# PARTIAL: NIB: loan agreed with a public-sector or utility borrower -> works tender from that borrower on TED

**Idea.** When the Nordic Investment Bank agrees a loan for an investment programme, the borrower tenders the building works.
**Rule.** If the NIB agrees a loan with a public-sector or utility borrower in a Nordic or Baltic country, expect a works tender (CPV 45) from that borrower on TED within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** NIB agreed loans (one page per loan, listed in the site map)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.30 (95% interval 0.90 to 1.88) over a baseline of 40%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.29 (95% interval 0.89 to 1.86) over a baseline of 40%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 100 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 35 of 67 (95% interval 40% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 52%; n=67) |
| Baseline 2: matched organisations without the signal | 40% (193 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 1.30 (95% interval 0.90 to 1.88) |
| Lift over matched organisations | 1.29 (95% interval 0.89 to 1.86) |
| Lead time (signal to tender) | median 125.0 days; middle half 34.0 to 237.5; 77% at least 30 days ahead (n=35) |
| Real tenders in scope | 1746; caught 396 (23%); missed 1350 |
| Of those in Viran's dataset | 30 in scope, 12 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 74 | 38% (28) | 13% (226 of 1746) | 1.10 |
| balanced | 365 | 67 | 52% (35) | 23% (396 of 1746) | 1.30 |
| wide | 730 | 53 | 70% (37) | 36% (628 of 1746) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 40% to 64% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.30 (95% interval 0.90 to 1.88) over a baseline of 40%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.29 (95% interval 0.89 to 1.86) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 125.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-15: before 54% (26 of 48), after 47% (9 of 19)

## Leakage
- Signals with any linked tender: 60. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (5.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-15: before 54% (26 of 48), after 47% (9 of 19). Holds.

## Organisations
- 76 organisations in the signals, 63 found as buyers in the corpus (57 exact name, 1 by name inside name, 5 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-02: Arva AS, The loan has been provided for the improvement of the regional grid network in Northern Norway during 2020–2022. The investment will enhance the distribution network and efficiency, and resiliency of the grid in the Arctic region. This entails new power lines, cables, and sub-stations, but also the  (NIB-ARVA-AS-22752). [source](https://www.nib.int/loan/arva-as-22752)  
  **Predicted** If the NIB agrees a loan with a public-sector or utility borrower in a Nordic or Baltic country, expect a works tender (CPV 45) from that borrower on TED within 365 days. Window closes 2022-07-02.  
  **Happened** 2022-05-10, 312 days later: TENSIO TS AS, Qualification phase: Management of smart grids. [ted:249161-2022](https://ted.europa.eu/en/notice/-/detail/249161-2022)
- **Saw** 2021-11-12: Ørsted A/S, NIB provides the loan to co-finance Ørsted’s investment in the 752 MW Borssele 1 & 2 offshore wind farm in the Netherlands. The Borssele 1 & 2 wind farms consists of 94 Siemens Gamesa 8MW turbines installed about 22 kilometres off the coast of the Dutch province of Zeeland. This is a significant pro (NIB-ORSTED-AS-36147). [source](https://www.nib.int/loan/orsted-as-36147)  
  **Predicted** If the NIB agrees a loan with a public-sector or utility borrower in a Nordic or Baltic country, expect a works tender (CPV 45) from that borrower on TED within 365 days. Window closes 2022-11-12.  
  **Happened** 2021-12-15, 33 days later: Ørsted Services A/S, Supplementary information regarding use of Achilles Utilities Nordics & Central Europe qualification system by Ørsted and Ørsted Group including the entities mentioned in section I and in section VI. [ted:641982-2021](https://ted.europa.eu/en/notice/-/detail/641982-2021)
- **Saw** 2024-02-29: Arva AS, The loan has been provided for the company to improve the efficiency and resilience of the electricity distribution network during 2023-2024. The objective is to enable the further electrification of Northern Norway. The projects consist of new power lines, cables and sub-stations, and the refurbish (NIB-ARVA-AS-55919). [source](https://www.nib.int/loan/arva-as-55919)  
  **Predicted** If the NIB agrees a loan with a public-sector or utility borrower in a Nordic or Baltic country, expect a works tender (CPV 45) from that borrower on TED within 365 days. Window closes 2025-02-28.  
  **Happened** 2024-10-10, 224 days later: Achilles Information AS, Achilles Utilities NCE qualification - notification of qualification system - Works. [ted:611949-2024](https://ted.europa.eu/en/notice/-/detail/611949-2024)
- **Saw** 2024-05-15: Landsnet hf., The investment loan with Iceland’s transmission system operator Landsnet hf. finances the construction of new and upgrades of existing substations, investments in underground cabling and new overhead lines during 2023-2026. The upgrades will particularly enhance the transmission system from North-Ea (NIB-LANDSNET-HF-57886). [source](https://www.nib.int/loan/landsnet-hf-57886)  
  **Predicted** If the NIB agrees a loan with a public-sector or utility borrower in a Nordic or Baltic country, expect a works tender (CPV 45) from that borrower on TED within 365 days. Window closes 2025-05-15.  
  **Happened** 2024-09-17, 125 days later: Landsnet hf., SN2-02: Earthwork and concrete foundations. [ted:556440-2024](https://ted.europa.eu/en/notice/-/detail/556440-2024)
- **Saw** 2024-10-15: AS "Rīgas siltums", The loan has been provided to finance Rigas Siltums’ investment programme related to the expansion and renovation of heat distribution systems. The financed investment programme amounts to approximately EUR 24 million. Previously, NIB also financed the company’s biomass energy generation capacity ex (NIB-RIGAS-SILTUMS-AS-60874). [source](https://www.nib.int/loan/rigas-siltums-as-60874)  
  **Predicted** If the NIB agrees a loan with a public-sector or utility borrower in a Nordic or Baltic country, expect a works tender (CPV 45) from that borrower on TED within 365 days. Window closes 2025-10-15.  
  **Happened** 2024-10-28, 13 days later: Rīgas siltums, AS, Siltumtīklu pārbūves būvdarbi 7 objektos. [ted:654160-2024](https://ted.europa.eu/en/notice/-/detail/654160-2024)

Signals with no tender (false alarms): 2022-06-20 Porvoon Sähköverkko Oy (NIB-PORVOON-SAHKOVERKKO-OY-40535); 2025-09-30 AB Transitio (NIB-AB-TRANSITIO-77726); 2024-12-12 Sunnhordland Kraftlag AS (NIB-SUNNHORDLAND-KRAFTLAG-AS-61740).
Tenders with no signal (misses): [ted:820860-2026](https://ted.europa.eu/en/notice/-/detail/820860-2026) 2026-11-26; [ted:819364-2026](https://ted.europa.eu/en/notice/-/detail/819364-2026) 2026-11-25; [ted:815287-2026](https://ted.europa.eu/en/notice/-/detail/815287-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
