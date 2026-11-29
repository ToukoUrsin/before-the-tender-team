# PROVEN: TED next-notice field (day, month or quarter stated), sector furniture

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 409 in the file, 257 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 71 of 257 (95% interval 23% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 28%; n=257) |
| Baseline 2: matched organisations without the signal | 5.5% (969 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 2.07 (95% interval 1.43 to 2.99) |
| Lift over matched organisations | 4.86 (95% interval 2.85 to 8.30) |
| Lead time (signal to tender) | median 1328.0 days; middle half 654.5 to 1458.0; 97% at least 30 days ahead (n=71) |
| Real tenders in scope | 38992; caught 98 (0.2%); missed 38894 |
| Of those in Viran's dataset | 74 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 277 | 18% (49) | 0.2% (64 of 38992) | 1.90 |
| balanced | 90 | 257 | 28% (71) | 0.2% (98 of 38992) | 2.07 |
| wide | 270 | 211 | 42% (88) | 0.4% (153 of 38992) | 1.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 257 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 23% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.07 (95% interval 1.43 to 2.99) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.86 (95% interval 2.85 to 8.30) over a baseline of 5.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1328.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-22: before 29% (53 of 181), after 24% (18 of 76)

## Leakage
- Signals with any linked tender: 112. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 409.

## Out of time
- cut 2022-07-22: before 29% (53 of 181), after 24% (18 of 76). Holds.

## Organisations
- 313 organisations in the signals, 313 found as buyers in the corpus (217 exact name, 0 by name inside name, 0 by key words, 96 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-26: Mairie de Saint-Cyr-l'École, Fourniture de produits d'entretien, de produits et dispositifs contre la Covid-19, et de fourniture de petit matériel d'entretien destinés à la commun | Estimated timing for further notices: Mars 2025. | parsed window 2025-03-01..2025-03-31 (month) (97430-2021). [source](https://ted.europa.eu/en/notice/-/detail/97430-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-06-14.  
  **Happened** 2025-04-08, 1502 days later: MAIRIE DE SAINT CYR L'ECOLE, MARCHE FOURNITURES DE PRODUITS D'ENTRETIEN ET DE PETIT MATÉRIEL D'ENTRETIEN. [ted:224713-2025](https://ted.europa.eu/en/notice/-/detail/224713-2025)
- **Saw** 2021-03-05: Assistance publique Hôpitaux de Paris, Fourniture d'emballages isothermes à usage unique pour le transport de produits de santé thermosensibles, nécessaire aux besoins de l'Ageps | Estimated timing for further notices: Septembre 2024 | parsed window 2024-09-01..2024-09-30 (month) (110436-2021). [source](https://ted.europa.eu/en/notice/-/detail/110436-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-10-23, 1328 days later: Assistance Publique Hôpitaux de Paris Achats Centraux Hôteliers, Alimentaires 
et Technologiques (ACHAT), Fourniture de vaisselle à usage unique, de films d'operculage, de vaisselle de table, de petit matériel hôtelier et de batterie et ustensiles de cuisine en inox.. [ted:641599-2024](https://ted.europa.eu/en/notice/-/detail/641599-2024)
- **Saw** 2022-03-01: AOK Rheinland/Hamburg - Die Gesundheitskasse, Hygiene- und Reinigungsartikel, Hygienepapiere | Estimated timing for further notices: Dezember 2025 | parsed window 2025-12-01..2025-12-31 (month) (108535-2022). [source](https://ted.europa.eu/en/notice/-/detail/108535-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-03-16.  
  **Happened** 2026-02-25, 1457 days later: AOK Rheinland/Hamburg - Die Gesundheitskasse, Kauf und Lieferung  von Hygiene- und Reinigungsprodukten" für die AOK Rheinland/Hamburg - Die Gesundheitskasse. [ted:133916-2026](https://ted.europa.eu/en/notice/-/detail/133916-2026)
- **Saw** 2022-08-29: lycée Henri POINCARE, marché de Produits d'entretien 2023-07 | Estimated timing for further notices: août 2024 | parsed window 2024-08-01..2024-08-31 (month) (468256-2022). [source](https://ted.europa.eu/en/notice/-/detail/468256-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-11-14.  
  **Happened** 2024-05-30, 640 days later: GROUPEMENT DE COMMANDES LYCEE HENRI POINCARE, Marché de Produits d'entretien 2025-07.. [ted:321064-2024](https://ted.europa.eu/en/notice/-/detail/321064-2024)
- **Saw** 2023-04-04: Dzielnicowe Biuro Finansów Oświaty - Bielany m.st. Warszawy, Sukcesywne dostawy środków czystości na potrzeby szkół i placówek oświatowych Dzielnicy Bielany m.st. Warszawy oraz Dzielnicowego Biura Finansów Oświa | Estimated timing for further notices: I kwartał 2024 r. | parsed window 2024-01-01..2024-03-31 (quarter) (200503-2023). [source](https://ted.europa.eu/en/notice/-/detail/200503-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-05-15.  
  **Happened** 2024-02-22, 324 days later: Dzielnicowe Biuro Finansów Oświaty - Bielany m.st. Warszawy, Sukcesywne dostawy środków czystości na potrzeby szkół i placówek oświatowych Dzielnicy Bielany m.st. Warszawy w roku 2024. [ted:111611-2024](https://ted.europa.eu/en/notice/-/detail/111611-2024)

Signals with no tender (false alarms): 2023-01-11 université de Lorraine (17690-2023); 2021-04-02 Charité CFM Facility Management GmbH (163640-2021); 2022-02-16 haute autorite de sante (84084-2022).
Tenders with no signal (misses): [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27; [ted:824903-2026](https://ted.europa.eu/en/notice/-/detail/824903-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
