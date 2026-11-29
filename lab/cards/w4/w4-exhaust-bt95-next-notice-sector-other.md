# PROVEN: TED next-notice field, sector other

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 7302 in the file, 5060 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 1730 of 5060 (95% interval 33% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 34%; n=5060) |
| Baseline 2: matched organisations without the signal | 4.6% (4992 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.66 (95% interval 1.55 to 1.77) |
| Lift over matched organisations | 7.40 (95% interval 6.50 to 8.44) |
| Lead time (signal to tender) | median 420.0 days; middle half 319.0 to 1307.5; 99% at least 30 days ahead (n=1730) |
| Real tenders in scope | 269535; caught 2314 (0.9%); missed 267221 |
| Of those in Viran's dataset | 1335 in scope, 12 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 5244 | 26% (1343) | 0.6% (1637 of 269535) | 1.68 |
| balanced | 90 | 5060 | 34% (1730) | 0.9% (2314 of 269535) | 1.66 |
| wide | 270 | 3986 | 49% (1958) | 1.3% (3508 of 269535) | 1.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5060 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 33% to 36% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.66 (95% interval 1.55 to 1.77) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.40 (95% interval 6.50 to 8.44) over a baseline of 4.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 420.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-07: before 30% (1079 of 3551), after 43% (651 of 1509)

## Leakage
- Signals with any linked tender: 2481. Tender on or before the signal (and none after): 3. Same procedure as the signal: 7. Share not ahead: 0.2%.
- Hits inside 7 days: 2 (0.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 7302.

## Out of time
- cut 2022-10-07: before 30% (1079 of 3551), after 43% (651 of 1509). Holds.

## Organisations
- 3281 organisations in the signals, 3281 found as buyers in the corpus (2090 exact name, 1 by name inside name, 0 by key words, 1190 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-03: Kreis Steinfurt, Multifunktionssysteme einschl. Service/Wartung und Verbrauchsmaterial | Estimated timing for further notices: Anfang 2025 bzw. 2026 (je nach Verlängerungsoption) | parsed window 2025-01-01..2025-04-30 (part) (54709-2021). [source](https://ted.europa.eu/en/notice/-/detail/54709-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-05-30.  
  **Happened** 2025-02-19, 1477 days later: Kreis Steinfurt, EDV-Ausschreibung für die Förderschulen des Kreises Steinfurt. [ted:110758-2025](https://ted.europa.eu/en/notice/-/detail/110758-2025)
- **Saw** 2021-03-22: Instytut Rybactwa Śródlądowego im. Stanisława Sakowicza, Zawarcie umowy ramowej na zarybienie polskich obszarów morskich zgodnie z ustalonym przez Ministra Gospodarki Morskiej i Żeglugi Śródlądowej Planem za | Estimated timing for further notices: Luty 2022 | parsed window 2022-02-01..2022-02-28 (month) (140857-2021). [source](https://ted.europa.eu/en/notice/-/detail/140857-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-05-15.  
  **Happened** 2022-02-04, 319 days later: Instytut Rybactwa Śródlądowego im. Stanisława Sakowicza w Olsztynie, Dostawa żywego materiału zarybieniowego - narybku letniego sandacza, smolty troci wędrownej oraz smolty łososia do miejsc zarybienia wskazanych przez Zamawiającego.. [ted:60591-2022](https://ted.europa.eu/en/notice/-/detail/60591-2022)
- **Saw** 2021-12-10: brest métropole, fourniture et pose de mobiliers de stationnement securise et autres equipements pour les velos | Estimated timing for further notices: second semestre 2025 | parsed window 2025-07-01..2025-12-31 (half) (630281-2021). [source](https://ted.europa.eu/en/notice/-/detail/630281-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-29.  
  **Happened** 2025-07-08, 1306 days later: Brest métropole, Fourniture d?articles destinés à l?entretien du patrimoine communal et communautaire. [ted:443500-2025](https://ted.europa.eu/en/notice/-/detail/443500-2025)
- **Saw** 2022-11-02: Areszt Śledczy w Warszawie - Białołęce, Dostawy mięsa i wędlin do jednostek organizacyjnych Okręgowego Inspektoratu Służby Więziennej w Warszawie | Estimated timing for further notices: Przewidywany termin publikacji kolejnych ogłoszeń: II kwartał 2023 r. | parsed window 2023-04-01..2023-06-30 (quarter) (606379-2022). [source](https://ted.europa.eu/en/notice/-/detail/606379-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-04-26, 175 days later: Areszt Śledczy w Warszawie - Białołęce, Dostawy mięsa i wędlin do jednostek organizacyjnych Okręgowego Inspektoratu Służby Więziennej w Warszawie. [ted:247126-2023](https://ted.europa.eu/en/notice/-/detail/247126-2023)
- **Saw** 2023-03-17: Amt für schulische Bildung, Lieferung und Montage von Tafeln für 14 Schulen der Stadt Hamm | Estimated timing for further notices: März 2024 | parsed window 2024-03-01..2024-03-31 (month) (163701-2023). [source](https://ted.europa.eu/en/notice/-/detail/163701-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-06-14.  
  **Happened** 2024-05-10, 420 days later: Stadt Hamm, Amt für schulische Bildung, Lieferung und Montage von Mobiliar für das Selbstlernzentrum in der Arnold-Freymuth-Gesamtschule der Stadt Hamm. [ted:274583-2024](https://ted.europa.eu/en/notice/-/detail/274583-2024)

Signals with no tender (false alarms): 2023-01-30 syndicat mixte Val d'oise Numérique (60617-2023); 2021-05-04 Vichy Communauté (221682-2021); 2022-02-09 agospap (70967-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
