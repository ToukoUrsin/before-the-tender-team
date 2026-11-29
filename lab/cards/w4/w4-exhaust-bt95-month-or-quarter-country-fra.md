# PROVEN: TED next-notice field (day, month or quarter stated), buyers in FRA

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8848 in the file, 4801 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 1342 of 4801 (95% interval 27% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 28%; n=4801) |
| Baseline 2: matched organisations without the signal | 8.0% (1275 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.58 (95% interval 1.46 to 1.71) |
| Lift over matched organisations | 3.51 (95% interval 3.15 to 3.90) |
| Lead time (signal to tender) | median 1376.0 days; middle half 1029.2 to 1461.8; 98% at least 30 days ahead (n=1342) |
| Real tenders in scope | 133988; caught 2327 (1.7%); missed 131661 |
| Of those in Viran's dataset | 335 in scope, 3 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 5272 | 21% (1099) | 1.2% (1643 of 133988) | 1.57 |
| balanced | 90 | 4801 | 28% (1342) | 1.7% (2327 of 133988) | 1.58 |
| wide | 270 | 3781 | 37% (1393) | 2.6% (3480 of 133988) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4801 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 27% to 29% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.58 (95% interval 1.46 to 1.71) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.51 (95% interval 3.15 to 3.90) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1376.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-13: before 29% (959 of 3361), after 27% (383 of 1440)

## Leakage
- Signals with any linked tender: 2020. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 8848.

## Out of time
- cut 2022-05-13: before 29% (959 of 3361), after 27% (383 of 1440). Holds.

## Organisations
- 3015 organisations in the signals, 3015 found as buyers in the corpus (2015 exact name, 0 by name inside name, 0 by key words, 1000 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-13: CY Cergy Paris Université, Fourniture d'articles de quincaillerie et d'outillage | Estimated timing for further notices: Mai 2025. | parsed window 2025-05-01..2025-05-31 (month) (180477-2021). [source](https://ted.europa.eu/en/notice/-/detail/180477-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-06-03, 1512 days later: CY Cergy Paris Université, OURNITURE D’OUTILLAGE ET DE QUINCAILLERIE. [ted:356772-2025](https://ted.europa.eu/en/notice/-/detail/356772-2025)
- **Saw** 2021-08-06: bordeaux Métropole, acquisition de matériaux, de matériels et de fournitures pour la réalisation de travaux d'entretien destinés aux adhérents de la centrale d'achats Mét | Estimated timing for further notices: juillet 2025 | parsed window 2025-07-01..2025-07-31 (month) (399824-2021). [source](https://ted.europa.eu/en/notice/-/detail/399824-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-05-13, 1376 days later: Bordeaux Métropole, Accord-cadre à Bons de commande 2026-2030 - Travaux de voirie, d'entretien et d'aménagement des espaces publics - Bordeaux Métropole (16 lots). [ted:304203-2025](https://ted.europa.eu/en/notice/-/detail/304203-2025)
- **Saw** 2021-09-07: mairie de Talence, missions d'études géotechniques - années 2022 à 2024 | Estimated timing for further notices: août 2024 | parsed window 2024-08-01..2024-08-31 (month) (451703-2021). [source](https://ted.europa.eu/en/notice/-/detail/451703-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-11-14.  
  **Happened** 2024-07-02, 1029 days later: Ville de Talence, MISSIONS D'ETUDES GEOTECHNIQUES - ANNEES 2025 - 2028. [ted:390891-2024](https://ted.europa.eu/en/notice/-/detail/390891-2024)
- **Saw** 2022-04-27: etablissement Français du Sang, prestations de transport routier en urgence de produits sanguins labiles (Psl), réactifs de laboratoire et autres produits associés, échantillons biol | Estimated timing for further notices: avril 2026 | parsed window 2026-04-01..2026-04-30 (month) (221284-2022). [source](https://ted.europa.eu/en/notice/-/detail/221284-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-07-14.  
  **Happened** 2026-04-27, 1461 days later: Etablissement Français du Sang Auvergne-Rhône-Alpes, Transport routier de palettes (matériels, consommables et autres) à température ambiante. [ted:287866-2026](https://ted.europa.eu/en/notice/-/detail/287866-2026)
- **Saw** 2022-11-21: commune de Saint-Joseph, achat de denrees alimentaires pour la commune de saint-joseph - aNNEE 2022-2023 | Estimated timing for further notices: soit août/septembre 2023, soit août/septembre 2024, soit août/septembre 2025, soit août/septembre 2026, en fonction de la reconduction ou non du marché | parsed window 2023-09-01.. (644984-2022). [source](https://ted.europa.eu/en/notice/-/detail/644984-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-12-14.  
  **Happened** 2023-12-11, 385 days later: commune de Saint-Joseph, achat de denrées alimentaires et de boissons pour la commune de saint-joseph - aNNÉE 2024. [ted:747993-2023](https://ted.europa.eu/en/notice/-/detail/747993-2023)

Signals with no tender (false alarms): 2023-01-09 ctre hospitalier univers pontchaillou (13561-2023); 2021-06-09 Commune de Lunel (288504-2021); 2022-02-15 est ensemble (82275-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824757-2026](https://ted.europa.eu/en/notice/-/detail/824757-2026) 2026-11-27; [ted:824803-2026](https://ted.europa.eu/en/notice/-/detail/824803-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
