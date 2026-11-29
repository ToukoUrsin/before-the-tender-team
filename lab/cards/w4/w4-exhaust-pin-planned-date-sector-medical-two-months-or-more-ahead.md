# DEAD: TED prior notices with a planned date 60 days or more ahead: medical

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: DEAD.** these organisations publish such a tender anyway: 69% of random days are followed by one inside the window, so the best possible lift is 1.46 and the measured one is 1.20

| | |
|---|---|
| Signals | 1246 in the file, 963 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 82%: 792 of 963 (95% interval 80% to 85%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 82%; n=963) |
| Baseline 2: matched organisations without the signal | 27% (612 control organisations) |
| Same organisations, same length of time just before the signal | 75% |
| Lift over random days | 1.20 (95% interval 1.14 to 1.26) |
| Lift over matched organisations | 3.09 (95% interval 2.77 to 3.45) |
| Lead time (signal to tender) | median 57.5 days; middle half 20.0 to 115.0; 68% at least 30 days ahead (n=792) |
| Real tenders in scope | 39115; caught 3468 (8.9%); missed 35647 |
| Of those in Viran's dataset | 1166 in scope, 162 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1049 | 76% (793) | 7.2% (2810 of 39115) | 1.18 |
| balanced | 90 | 963 | 82% (792) | 8.9% (3468 of 39115) | 1.20 |
| wide | 270 | 803 | 89% (713) | 11% (4364 of 39115) | 1.20 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 963 scoreable signals (need 30)
- PASS **hit rate**: 82%, 95% interval 80% to 85% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 1.14 to 1.26) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.09 (95% interval 2.77 to 3.45) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 57.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-12: before 82% (550 of 674), after 84% (242 of 289)

## Leakage
- Signals with any linked tender: 1008. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 78 (9.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1246.

## Out of time
- cut 2025-06-12: before 82% (550 of 674), after 84% (242 of 289). Holds.

## Organisations
- 216 organisations in the signals, 216 found as buyers in the corpus (109 exact name, 0 by name inside name, 0 by key words, 107 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-02: SYKEHUSINNKJØP HF, Norway – Medical equipments, pharmaceuticals and personal care products – Prior information notice: Fitness equipment for physio and ergotherapy Mid-Norway Regional Health Authority. | planned date of the contract notice (BT-127): 2024-04-08 | notice type pin-only (70791-2024). [source](https://ted.europa.eu/en/notice/-/detail/70791-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-07-07.  
  **Happened** 2024-02-09, 7 days later: SYKEHUSINNKJØP HF, Hemostasis agents for the companies in Helse Vest. [ted:86254-2024](https://ted.europa.eu/en/notice/-/detail/86254-2024)
- **Saw** 2024-04-12: HUS Group, the joint authority for Helsinki and Uusimaa, Finland – Pharmaceutical products – Tietopyyntö biologisista lääkkeistä | planned date of the contract notice (BT-127): 2024-09-16 | notice type pin-only (218265-2024). [source](https://ted.europa.eu/en/notice/-/detail/218265-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-15.  
  **Happened** 2024-10-09, 180 days later: HUS Group, the joint authority for Helsinki and Uusimaa, Tenofoviiridisoproksiili - emtrisitabiinivalmisteet (ATC-ryhmä J05AR03) hankintakaudelle 1.1.2025 – 31.12.2025. [ted:609916-2024](https://ted.europa.eu/en/notice/-/detail/609916-2024)
- **Saw** 2024-07-01: Västra Götalandsregionen, Sweden – Medical consumables – RFI: Laboratorieartiklar | planned date of the contract notice (BT-127): 2024-08-30 | notice type pin-only (387688-2024). [source](https://ted.europa.eu/en/notice/-/detail/387688-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-11-28.  
  **Happened** 2024-08-27, 57 days later: Västra Götalandsregionen, Upphandling av stomiprodukter med tillbehör. [ted:513915-2024](https://ted.europa.eu/en/notice/-/detail/513915-2024)
- **Saw** 2025-01-14: Institut Català de la Salut (ICS), Spain – Various medicinal products – Medicamentos exclusivos | planned date of the contract notice (BT-127): 2025-05-01 | notice type pin-rtl (23454-2025). [source](https://ted.europa.eu/en/notice/-/detail/23454-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-07-30.  
  **Happened** 2025-02-03, 20 days later: Institut Català de la Salut (ICS), Suministro agregado de equipamientos, reactivos, controles, calibradores y material fungible para las analíticas de los centros de urgencias de atención primaria y otros centros (complentario) del Institut Català de la Salut (ICS).. [ted:73572-2025](https://ted.europa.eu/en/notice/-/detail/73572-2025)
- **Saw** 2025-03-17: HUS-yhtymä, Finland – Laboratory reagents – Tietopyyntö – Sinkkitransportteri 8 -autoimmuunivasta-aineiden osoittaminen seerumista | planned date of the contract notice (BT-127): 2025-10-01 | notice type pin-only (171683-2025). [source](https://ted.europa.eu/en/notice/-/detail/171683-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-30.  
  **Happened** 2025-07-10, 115 days later: HUS-yhtymä, Reagents for analysis of genetic markers in human DNA. [ted:448414-2025](https://ted.europa.eu/en/notice/-/detail/448414-2025)

Signals with no tender (false alarms): 2023-11-07 AskÃ¸y kommune (675848-2023); 2024-08-26 ARBEIDS- OG VELFERDSETATEN (508716-2024); 2025-04-30 Wiener Gesundheitsverbund – Vorstandsressort Einkauf (GED EKF) (280330-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824776-2026](https://ted.europa.eu/en/notice/-/detail/824776-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
