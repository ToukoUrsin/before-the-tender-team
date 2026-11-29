# PROVEN: TED next-notice field, all sectors and countries, 2021 to 2026: how precisely the buyer states the date

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 50160 in the file, 17162 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 9720 of 17162 (95% interval 56% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 57%; n=17062) |
| Baseline 2: matched organisations without the signal | 13% (8979 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.62 (95% interval 1.58 to 1.66) |
| Lift over matched organisations | 4.27 (95% interval 4.10 to 4.44) |
| Lead time (signal to tender) | median 378.0 days; middle half 321.0 to 733.0; 99% at least 30 days ahead (n=9720) |
| Real tenders in scope | 604502; caught 17605 (2.9%); missed 586897 |
| Of those in Viran's dataset | 3127 in scope, 27 caught |

## What to tune: how precisely the buyer must state the date
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["date", "month"] | 12294 | 52% (6431) | 2.0% (12055 of 604502) | 1.60 |
| balanced | ["date", "month", "quarter"] | 17162 | 57% (9720) | 2.9% (17605 of 604502) | 1.62 |
| wide | ["date", "month", "quarter", "half", "season", "part", "year", "relative"] | 34942 | 44% (15350) | 4.6% (27856 of 604502) | 1.48 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17162 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 56% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.62 (95% interval 1.58 to 1.66) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.27 (95% interval 4.10 to 4.44) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 378.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-09: before 53% (6437 of 12034), after 64% (3283 of 5128)

## Leakage
- Signals with any linked tender: 15969. Tender on or before the signal (and none after): 25. Same procedure as the signal: 16. Share not ahead: 0.1%.
- Hits inside 7 days: 36 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 50160.

## Out of time
- cut 2022-12-09: before 53% (6437 of 12034), after 64% (3283 of 5128). Holds.

## Organisations
- 14005 organisations in the signals, 14005 found as buyers in the corpus (8121 exact name, 16 by name inside name, 2 by key words, 5866 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-04: Miasto Stołeczne Warszawa, Zakup usług wsparcia technicznego Microsoft | Estimated timing for further notices: II kwartał 2023 r. | parsed window 2023-04-01..2023-06-30 (quarter) (281244-2021). [source](https://ted.europa.eu/en/notice/-/detail/281244-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-06-07, 733 days later: Miasto Stołeczne Warszawa, Zakup usług wsparcia licencji systemów SMAX i Asset manager firmy Micro Focus. [ted:338594-2023](https://ted.europa.eu/en/notice/-/detail/338594-2023)
- **Saw** 2021-12-07: BYDGOSKIE OBIEKTY SPORTOWE SP. Z O.O., Dostawa artykułów spożywczych w 2022 r. | Estimated timing for further notices: III/IV kwartał 2022 | parsed window 2022-10-01..2022-12-31 (quarter) (623677-2021). [source](https://ted.europa.eu/en/notice/-/detail/623677-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-10-24, 321 days later: Bydgoskie Obiekty Sportowe Spółka z ograniczoną odpowiedzialnością, Dostawa artykułów spożywczych. [ted:583997-2022](https://ted.europa.eu/en/notice/-/detail/583997-2022)
- **Saw** 2022-04-08: departement des pyrenees-orientales, accord Cadre Pour L'Abonnement, L'Acces En Ligne, La Fourniture Et La Gestion D'Une Offre De Ressources Documentaires Numeriques Agregees Pour La Medi | Estimated timing for further notices: avant Octobre 2025 | parsed window 2025-10-01..2025-10-31 (month) (185454-2022). [source](https://ted.europa.eu/en/notice/-/detail/185454-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-12-09, 1341 days later: CONSEIL DEPARTEMENTAL DES PYRENEES-ORIENTALES, ACCORD CADRE POUR L'ABONNEMENT, L'ACCES EN LIGNE, LA FOURNITURE D'UNE OFFRE DE RESSOURCES DOCUMENTAIRES NUMERIQUES AINSI QUE LA GESTION POUR LES USAGERS DES MEDIATHEQUES DU RESEAU DEPARTEMENTAL. [ted:816626-2025](https://ted.europa.eu/en/notice/-/detail/816626-2025)
- **Saw** 2022-11-02: Związek Międzygminny "Czysty Region", ODBIÓR ODPADÓW KOMUNALNYCH POCHODZĄCYCH OD WŁAŚCICIELI NIERUCHOMOŚCI Z TERENU ZWIĄZKU MIĘDZYGMINNEGO „CZYSTY REGION” w obrębie Sektora nr 11 – Walce–  | Estimated timing for further notices: III kwartał 2023 r. | parsed window 2023-07-01..2023-09-30 (quarter) (607706-2022). [source](https://ted.europa.eu/en/notice/-/detail/607706-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-13.  
  **Happened** 2023-06-20, 230 days later: Związek Międzygminny "Czysty Region", ODBIÓR ODPADÓW KOMUNALNYCH POCHODZĄCYCH OD WŁAŚCICIELI  NIERUCHOMOŚCI Z TERENU ZWIĄZKU MIĘDZYGMINNEGO „CZYSTY REGION” w obrębie Sektora NR  2 –  IZBICKO. [ted:368242-2023](https://ted.europa.eu/en/notice/-/detail/368242-2023)
- **Saw** 2023-10-27: Miasto Zduńska Wola, Utrzymanie i zapewnienie opieki weterynaryjnej bezdomnym zwierzętom odłowionym z terenu miasta Zduńska Wola w 2024 r. | Estimated timing for further notices: IV Kwartał 2024 | parsed window 2024-10-01..2024-12-31 (quarter) (656319-2023). [source](https://ted.europa.eu/en/notice/-/detail/656319-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-11-08, 378 days later: Miasto Zduńska Wola, Utrzymanie i zapewnienie opieki weterynaryjnej bezdomnym zwierzętom odłowionym z terenu Miasta Zduńska Wola w latach 2025 – 2026. [ted:681736-2024](https://ted.europa.eu/en/notice/-/detail/681736-2024)

Signals with no tender (false alarms): 2023-01-30 Zakład Karny w Wołowie (60624-2023); 2021-04-21 CA du Pays de Meaux (196526-2021); 2022-02-04 ch gpe hosp de la rochelle re aunis (62514-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
