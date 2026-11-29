# PROVEN: TED next-notice field, all sectors and countries, 2021 to 2026 (same 5-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 50160 in the file, 34942 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 14297 of 34942 (95% interval 40% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 41%; n=34662) |
| Baseline 2: matched organisations without the signal | 8.8% (8979 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.55 (95% interval 1.52 to 1.58) |
| Lift over matched organisations | 4.66 (95% interval 4.50 to 4.83) |
| Lead time (signal to tender) | median 448.0 days; middle half 339.0 to 1075.0; 99% at least 30 days ahead (n=14297) |
| Real tenders in scope | 604502; caught 24199 (4.0%); missed 580303 |
| Of those in Viran's dataset | 3127 in scope, 81 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 36125 | 32% (11578) | 2.9% (17656 of 604502) | 1.58 |
| balanced | 90 | 34942 | 41% (14297) | 4.0% (24199 of 604502) | 1.55 |
| wide | 270 | 28357 | 54% (15362) | 5.7% (34550 of 604502) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34942 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 40% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.55 (95% interval 1.52 to 1.58) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.66 (95% interval 4.50 to 4.83) over a baseline of 8.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 448.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-24: before 37% (9139 of 24495), after 49% (5158 of 10447)

## Leakage
- Signals with any linked tender: 18874. Tender on or before the signal (and none after): 12. Same procedure as the signal: 16. Share not ahead: 0.1%.
- Hits inside 7 days: 35 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 50160.

## Out of time
- cut 2022-10-24: before 37% (9139 of 24495), after 49% (5158 of 10447). Holds.

## Organisations
- 14005 organisations in the signals, 14005 found as buyers in the corpus (8121 exact name, 16 by name inside name, 2 by key words, 5866 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-17: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. ks. B. Markiewicza, Dostawy produktów leczniczych | Estimated timing for further notices: wrzesień 2022 r. | parsed window 2022-09-01..2022-09-30 (month) (468521-2021). [source](https://ted.europa.eu/en/notice/-/detail/468521-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2022-12-14.  
  **Happened** 2022-08-22, 339 days later: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. Ks. B. Markiewicza, Dostawa produktów leczniczych 44.2022. [ted:455835-2022](https://ted.europa.eu/en/notice/-/detail/455835-2022)
- **Saw** 2021-11-30: Wielospecjalistyczny Szpital - Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, sukcesywne dostawy artykułów jednorazowego użytku (medycznych i niemedycznych) oraz drobnego sprzętu medycznego. | Estimated timing for further notices: kwiecień 2023 | parsed window 2023-04-01..2023-04-30 (month) (610576-2021). [source](https://ted.europa.eu/en/notice/-/detail/610576-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2023-07-14.  
  **Happened** 2023-02-21, 448 days later: WIELOSPECJALISTYCZNY SZPITAL - SAMODZIELNY PUBLICZNY ZESPÓŁ OPIEKI ZDROWOTNEJ W ZGORZELCU, Zakup odczynników do badań biochemicznych, immunochemicznych wraz z dzierżawą modułów biochemiczno-immunochemicznych, UPS-ów, stacji uzdatniania wody, systemu informatycznego wraz z komputerami oraz innym sprzętem technicznym pomocniczym. [ted:108546-2023](https://ted.europa.eu/en/notice/-/detail/108546-2023)
- **Saw** 2022-09-21: Presidencia de la Diputación Provincial de Pontevedra, Suministro de material de oficina para la Diputación de Pontevedra | Estimated timing for further notices: 2026 | parsed window 2026-01-01..2026-12-31 (year) (514323-2022). [source](https://ted.europa.eu/en/notice/-/detail/514323-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-09-14, 1454 days later: Presidencia de la Diputación Provincial de Pontevedra, Suministro de material de oficina para los centros gestores y sedes de la Diputación de Pontevedra. [ted:630622-2026](https://ted.europa.eu/en/notice/-/detail/630622-2026)
- **Saw** 2022-10-21: commune de toulon, appel d'offres en vue de l'accord-cadre à commandes de fourniture de boissons, épicerie sèche et confiserie pour la Ville de Toulon, en six lots | Estimated timing for further notices: 2ème semestre 2025 | parsed window 2025-01-01..2025-12-31 (year) (578137-2022). [source](https://ted.europa.eu/en/notice/-/detail/578137-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-09-30, 1075 days later: Ville de Toulon, Accords-cadres à commandes de fournitures de boissons, épicerie sèche et confiserie. [ted:637940-2025](https://ted.europa.eu/en/notice/-/detail/637940-2025)
- **Saw** 2023-10-03: ORGANISMO AUTÓNOMO MADRID SALUD, Contrato de seguro por riesgos de responsabilidad civil/patrimonial del Organismo Autónomo Madrid Salud, del Ayuntamiento de Madrid. | Estimated timing for further notices: Agosto de 2024 | parsed window 2024-08-01..2024-08-31 (month) (595564-2023). [source](https://ted.europa.eu/en/notice/-/detail/595564-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2024-11-14.  
  **Happened** 2024-06-13, 254 days later: ORGANISMO AUTÓNOMO MADRID SALUD, Suscripción, por parte del Organismo Autónomo “Madrid Salud”, del Ayuntamiento de Madrid, de un seguro de Responsabilidad Civil/Patrimonial. [ted:348913-2024](https://ted.europa.eu/en/notice/-/detail/348913-2024)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-04-02 Métropole d'Aix-Marseille-Provence (166669-2021); 2022-02-18 centre hospitalier de Perpignan (89443-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
