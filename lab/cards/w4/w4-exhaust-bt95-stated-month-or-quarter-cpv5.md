# PROVEN: TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 22990 in the file, 17162 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 9282 of 17162 (95% interval 53% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 54%; n=17127) |
| Baseline 2: matched organisations without the signal | 11% (6602 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.70 (95% interval 1.66 to 1.74) |
| Lift over matched organisations | 4.86 (95% interval 4.65 to 5.08) |
| Lead time (signal to tender) | median 377.0 days; middle half 322.2 to 727.0; 99% at least 30 days ahead (n=9282) |
| Real tenders in scope | 405359; caught 15720 (3.9%); missed 389639 |
| Of those in Viran's dataset | 1870 in scope, 27 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 17844 | 43% (7594) | 2.9% (11643 of 405359) | 1.74 |
| balanced | 90 | 17162 | 54% (9282) | 3.9% (15720 of 405359) | 1.70 |
| wide | 270 | 15512 | 64% (9938) | 5.2% (21218 of 405359) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17162 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 53% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.70 (95% interval 1.66 to 1.74) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.86 (95% interval 4.65 to 5.08) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 377.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-09: before 51% (6124 of 12034), after 62% (3158 of 5128)

## Leakage
- Signals with any linked tender: 11462. Tender on or before the signal (and none after): 11. Same procedure as the signal: 14. Share not ahead: 0.1%.
- Hits inside 7 days: 34 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 22990.

## Out of time
- cut 2022-12-09: before 51% (6124 of 12034), after 62% (3158 of 5128). Holds.

## Organisations
- 7804 organisations in the signals, 7804 found as buyers in the corpus (4176 exact name, 4 by name inside name, 1 by key words, 3623 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-16: Instituto Catalán de Oncología, Suministro de conectores para la administración de citostáticos para el Institut Català d’Oncologia | Estimated timing for further notices: 1.1.2025. | parsed window 2025-01-01..2025-01-01 (date) (186329-2021). [source](https://ted.europa.eu/en/notice/-/detail/186329-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2025-04-01.  
  **Happened** 2024-10-14, 1277 days later: Institut Català d'Oncologia, Suministro de conectores simples, conectores dobles con alargadora y tapones de desinfección pasiva para los conectores por acceso intravenoso para el Institut Català d'Oncologia. [ted:617678-2024](https://ted.europa.eu/en/notice/-/detail/617678-2024)
- **Saw** 2022-12-09: Lasy Państwowe Nadleśnictwo Płock, „Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Płock w roku 2023_II.” | Estimated timing for further notices: Październik 2023 | parsed window 2023-10-01..2023-10-31 (month) (687108-2022). [source](https://ted.europa.eu/en/notice/-/detail/687108-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-10-27, 322 days later: Lasy Państwowe Nadleśnictwo Płock, „Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Płock w roku 2024.”. [ted:655944-2023](https://ted.europa.eu/en/notice/-/detail/655944-2023)
- **Saw** 2023-03-10: Nadleśnictwo "Śnieżka", Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa "Śnieżka" w 2023 roku - IV postępowanie | Estimated timing for further notices: październik 2023 rok | parsed window 2023-10-01..2023-10-31 (month) (145804-2023). [source](https://ted.europa.eu/en/notice/-/detail/145804-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-10-27, 231 days later: Nadleśnictwo "Śnieżka", Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa "Śnieżka" w 2024 roku. [ted:657417-2023](https://ted.europa.eu/en/notice/-/detail/657417-2023)
- **Saw** 2023-05-17: Landeswohlfahrtsverband Hessen - Zentrale Vergabestelle, Gebäude- und Glasreinigung in der Johann-Peter-Schäfer-Schule in Friedberg | Estimated timing for further notices: 2. Quartal 2025 | parsed window 2025-04-01..2025-06-30 (quarter) (292535-2023). [source](https://ted.europa.eu/en/notice/-/detail/292535-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-05-13, 727 days later: Landeswohlfahrtsverband Hessen - Zentrale Vergabestelle, Unterhalts-, Grund- und Glasreinigung für JPS-Schule in Friedberg. [ted:304629-2025](https://ted.europa.eu/en/notice/-/detail/304629-2025)
- **Saw** 2024-12-04: Gmina Radków, Odbiór i zagospodarowanie odpadów z terenu Gminy Radków. Część 1. Przyjęcie i zagospodarowanie odpadów odebranych z terenu Gminy Radków | BT-95: Przewidywany termin kolejnych ogłoszeń: IV kwartał 2025 r. | parsed window 2025-10-01..2025-12-31 (quarter) (741833-2024). [source](https://ted.europa.eu/en/notice/-/detail/741833-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-12-16, 377 days later: GMINA RADKÓW, Odbiór i zagospodarowanie odpadów  z terenu Gminy Radków. Część 1. Przyjęcie i zagospodarowanie odpadów  odebranych z terenu Gminy Radków.. [ted:835160-2025](https://ted.europa.eu/en/notice/-/detail/835160-2025)

Signals with no tender (false alarms): 2023-01-30 Zespół Opieki Zdrowotnej w Dębicy (59898-2023); 2021-04-16 Commune de Jouy-en-Josas (187788-2021); 2022-02-04 Lesy hl. m. Prahy (60319-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
