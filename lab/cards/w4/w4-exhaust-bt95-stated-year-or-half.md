# PARTIAL: TED next-notice field: the buyer names only a year, half-year or season

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice names the year or half-year of the next call, expect a new competition notice from the same buyer with the same 4-digit CPV within 180 days either side of the middle of that period.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.20 (95% interval 1.16 to 1.24) over a baseline of 40%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 20430 in the file, 9146 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 4405 of 9146 (95% interval 47% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 48%; n=8855) |
| Baseline 2: matched organisations without the signal | 17% (6654 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.20 (95% interval 1.16 to 1.24) |
| Lift over matched organisations | 2.87 (95% interval 2.73 to 3.01) |
| Lead time (signal to tender) | median 805.0 days; middle half 376.0 to 1346.0; 100% at least 30 days ahead (n=4405) |
| Real tenders in scope | 378313; caught 12919 (3.4%); missed 365394 |
| Of those in Viran's dataset | 1955 in scope, 89 caught |

## What to tune: how far from the middle of the stated period we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 13037 | 37% (4818) | 2.6% (9965 of 378313) | 1.18 |
| balanced | 180 | 9146 | 48% (4405) | 3.4% (12919 of 378313) | 1.20 |
| wide | 365 | 8656 | 55% (4745) | 4.2% (16031 of 378313) | 1.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9146 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 47% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 1.16 to 1.24) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.87 (95% interval 2.73 to 3.01) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 805.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-08: before 44% (2812 of 6405), after 58% (1593 of 2741)

## Leakage
- Signals with any linked tender: 6735. Tender on or before the signal (and none after): 3. Same procedure as the signal: 2. Share not ahead: 0%.
- Hits inside 7 days: 2 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 20430.

## Out of time
- cut 2022-06-08: before 44% (2812 of 6405), after 58% (1593 of 2741). Holds.

## Organisations
- 6053 organisations in the signals, 6053 found as buyers in the corpus (3911 exact name, 10 by name inside name, 0 by key words, 2132 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-19: SBH | Schulbau Hamburg, Probenentnahme und Untersuchung gem. Trinkwasserverordnung an den von SBH | Schulbau Hamburg, GMH | Gebäudemanagement Hamburg GmbH und dem Landesbetri | Estimated timing for further notices: 2025 | parsed window 2025-01-01..2025-12-31 (year) (86586-2021). [source](https://ted.europa.eu/en/notice/-/detail/86586-2021)  
  **Predicted** If a buyer's notice names the year or half-year of the next call, expect a new competition notice from the same buyer with the same 4-digit CPV within 180 days either side of the middle of that period. Window closes 2025-12-29.  
  **Happened** 2025-03-10, 1480 days later: SBH | Schulbau Hamburg, Sieldichtigkeitsprüfungen nach DIN 1986-30 mit Zusatzleistungen - Rahmenvereinbarung in 3 Losen. [ted:153873-2025](https://ted.europa.eu/en/notice/-/detail/153873-2025)
- **Saw** 2021-05-12: Ville de Drancy, Prestations de services en assurances | Estimated timing for further notices: Dans le cas où le pouvoir adjudicateur souhaiterait renouveler le marché, la publication de l'avis interviendrait dans le 1 er semestre 2025. | parsed window 2025-01-01..2025-06-30 (half) (238631-2021). [source](https://ted.europa.eu/en/notice/-/detail/238631-2021)  
  **Predicted** If a buyer's notice names the year or half-year of the next call, expect a new competition notice from the same buyer with the same 4-digit CPV within 180 days either side of the middle of that period. Window closes 2025-09-28.  
  **Happened** 2025-01-17, 1346 days later: Ville de Drancy, Assurances construction (accord cadre) pour les besoins de la ville de Drancy. [ted:35692-2025](https://ted.europa.eu/en/notice/-/detail/35692-2025)
- **Saw** 2022-01-14: Wirtschaftsbetriebe Duisburg - AöR, 2022-4 Übernahme, Transport, Sortierung und Verwertung von Alttextilien und Altschuhen (AVV 200110 und 200111) | Estimated timing for further notices: Dez. 2022 / Jan. 2023 | parsed window 2022-01-01..2022-12-31 (year) (19747-2022). [source](https://ted.europa.eu/en/notice/-/detail/19747-2022)  
  **Predicted** If a buyer's notice names the year or half-year of the next call, expect a new competition notice from the same buyer with the same 4-digit CPV within 180 days either side of the middle of that period. Window closes 2022-12-29.  
  **Happened** 2022-09-23, 252 days later: Wirtschaftsbetriebe Duisburg - AöR, 2022-0479 Verwertung von Altholz der Kategorie AIII (AVV 170201 und 200138). [ted:520359-2022](https://ted.europa.eu/en/notice/-/detail/520359-2022)
- **Saw** 2023-01-27: Gmina Oława, Odbieranie i transport odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Gminy Oława do Instalacji Przetwarzania Odpadów Komunal | Estimated timing for further notices: Rok 2024 | parsed window 2024-01-01..2024-12-31 (year) (57209-2023). [source](https://ted.europa.eu/en/notice/-/detail/57209-2023)  
  **Predicted** If a buyer's notice names the year or half-year of the next call, expect a new competition notice from the same buyer with the same 4-digit CPV within 180 days either side of the middle of that period. Window closes 2024-12-28.  
  **Happened** 2024-02-07, 376 days later: Gmina Oława, Odbieranie i transport odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Gminy Oława do Instalacji Przetwarzania Odpadów Komunalnych w Gać. [ted:79293-2024](https://ted.europa.eu/en/notice/-/detail/79293-2024)
- **Saw** 2023-09-18: commune de Vaucresson, entretien des terrains de sports - terrain synthétiques (relance du lot 3) | Estimated timing for further notices: fin 2025 | parsed window 2025-09-01..2025-12-31 (part) (561561-2023). [source](https://ted.europa.eu/en/notice/-/detail/561561-2023)  
  **Predicted** If a buyer's notice names the year or half-year of the next call, expect a new competition notice from the same buyer with the same 4-digit CPV within 180 days either side of the middle of that period. Window closes 2026-04-29.  
  **Happened** 2025-12-01, 805 days later: Mairie de Vaucresson, Entretien des espaces verts, des terrains de sports et des arbres du groupement de commandes constitué entre la Ville de Vaucresson et le SIVU du Haras Lupin. [ted:794176-2025](https://ted.europa.eu/en/notice/-/detail/794176-2025)

Signals with no tender (false alarms): 2023-01-30 Miasto Radomsko (60311-2023); 2021-04-23 Haute Autorité de santé (202144-2021); 2021-10-29 ghu ap-hp.centre - universite de paris (554026-2021).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
