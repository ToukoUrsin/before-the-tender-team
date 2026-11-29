# PARTIAL: TED next-notice field, all sectors and countries, 2021 to 2026

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.47 (95% interval 1.44 to 1.50) over a baseline of 30%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 50160 in the file, 34942 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 15350 of 34942 (95% interval 43% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 44%; n=34639) |
| Baseline 2: matched organisations without the signal | 12% (8979 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.47 (95% interval 1.44 to 1.50) |
| Lift over matched organisations | 3.77 (95% interval 3.65 to 3.89) |
| Lead time (signal to tender) | median 524.0 days; middle half 339.0 to 1097.0; 99% at least 30 days ahead (n=15350) |
| Real tenders in scope | 604502; caught 27856 (4.6%); missed 576646 |
| Of those in Viran's dataset | 3127 in scope, 116 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 36125 | 35% (12585) | 3.4% (20451 of 604502) | 1.49 |
| balanced | 90 | 34942 | 44% (15350) | 4.6% (27856 of 604502) | 1.47 |
| wide | 270 | 28357 | 57% (16274) | 6.6% (40047 of 604502) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34942 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 43% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.47 (95% interval 1.44 to 1.50) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.77 (95% interval 3.65 to 3.89) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 524.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-24: before 40% (9893 of 24495), after 52% (5457 of 10447)

## Leakage
- Signals with any linked tender: 20144. Tender on or before the signal (and none after): 15. Same procedure as the signal: 16. Share not ahead: 0.1%.
- Hits inside 7 days: 37 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 50160.

## Out of time
- cut 2022-10-24: before 40% (9893 of 24495), after 52% (5457 of 10447). Holds.

## Organisations
- 14005 organisations in the signals, 14005 found as buyers in the corpus (8121 exact name, 16 by name inside name, 2 by key words, 5866 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-08: ville de lingolsheim, entretien des extérieurs de la Ville de Lingolsheim | Estimated timing for further notices: afin de reconduire les prestations, une nouvelle consultation sera mise en oeuvre dans un délai prévisionnel de 48 mois | parsed window 2026-01-08..2026-07-08 (relative) (185301-2022). [source](https://ted.europa.eu/en/notice/-/detail/185301-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-07-07.  
  **Happened** 2026-04-03, 1456 days later: Ville de Lingolsheim, Entretien des espaces publics de la Ville de Lingolsheim. [ted:233255-2026](https://ted.europa.eu/en/notice/-/detail/233255-2026)
- **Saw** 2022-05-20: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. Ks. B. Markiewicza, Dostawa produktów leczniczych(30) | Estimated timing for further notices: maj 2023r. | parsed window 2023-05-01..2023-05-31 (month) (268402-2022). [source](https://ted.europa.eu/en/notice/-/detail/268402-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-04-24, 339 days later: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. Ks. B. Markiewicza, Dostawy produktów leczniczych, pieluchomajtek oraz środków spożywczych specjalnego przeznaczenia żywieniowego. [ted:243175-2023](https://ted.europa.eu/en/notice/-/detail/243175-2023)
- **Saw** 2023-04-26: Centrum Zaawansowanych Materiałów i Technologii CEZAMAT, Politechnika Warszawska, Świadczenie usług serwisu i konserwacji szaf klimatyzacji precyzyjnej oraz agregatów skraplających wraz ze zdalnymi skraplaczami w Centrum Zaawansowan | Estimated timing for further notices: Marzec 2026 r. | parsed window 2026-03-01..2026-03-31 (month) (249194-2023). [source](https://ted.europa.eu/en/notice/-/detail/249194-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-04-27, 1097 days later: POLITECHNIKA WARSZAWSKA, WE.ZP.261.2.2026 Wykonywanie usług konserwacji i serwisowania urządzeń klimatyzacyjnych i wentylacyjnych w budynkach Wydziału Elektrycznego Politechniki Warszawskiej.. [ted:284180-2026](https://ted.europa.eu/en/notice/-/detail/284180-2026)
- **Saw** 2023-09-27: Zespół Zakładów Opieki Zdrowotnej w Wadowicach, Dostawa sprzętu medycznego jednorazowego użytku dla ZZOZ w Wadowicach | Estimated timing for further notices: I / II kwartał 2025r | parsed window 2025-04-01..2025-06-30 (quarter) (580595-2023). [source](https://ted.europa.eu/en/notice/-/detail/580595-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-03-04, 524 days later: Zespół Zakładów Opieki Zdrowotnej, Dostawa sprzętu medycznego jednorazowego użytku dla ZZOZ w Wadowicach. [ted:141359-2025](https://ted.europa.eu/en/notice/-/detail/141359-2025)
- **Saw** 2025-09-18: Miejskie Przedsiębiorstwo Wodociągów i Kanalizacji w m. st. Warszawie S.A., Gospodarowanie odpadami o kodach 19 08 01 (skratki) i 19 08 02 (zawartość piaskowników) z podziałem na zadania | BT-95: Przewidywany termin publikacji kolejnych ogłoszeń: III kwartał 2026 r. | parsed window 2026-07-01..2026-09-30 (quarter) (610507-2025). [source](https://ted.europa.eu/en/notice/-/detail/610507-2025)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-11-13.  
  **Happened** 2026-06-01, 256 days later: Miejskie Przedsiębiorstwo Wodociągów i Kanalizacji w m. st. Warszawie S.A., Gospodarowanie odpadami o kodzie 19 08 05 pochodzącymi z Zakładu ,,Pruszków’’ z podziałem na zadania. [ted:372519-2026](https://ted.europa.eu/en/notice/-/detail/372519-2026)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-04-02 Commune de Mantes-la-Jolie (167002-2021); 2022-02-18 cas-vp (89665-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
