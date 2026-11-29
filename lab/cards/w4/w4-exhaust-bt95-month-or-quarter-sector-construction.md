# PARTIAL: TED next-notice field (day, month or quarter stated), sector construction

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 1.01 to 1.32) over a baseline of 37%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1147 in the file, 669 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 284 of 669 (95% interval 39% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 42%; n=669) |
| Baseline 2: matched organisations without the signal | 20% (1573 control organisations) |
| Same organisations, same length of time just before the signal | 44% |
| Lift over random days | 1.15 (95% interval 1.01 to 1.32) |
| Lift over matched organisations | 2.10 (95% interval 1.76 to 2.50) |
| Lead time (signal to tender) | median 1232.5 days; middle half 636.0 to 1428.0; 100% at least 30 days ahead (n=284) |
| Real tenders in scope | 91494; caught 865 (0.9%); missed 90629 |
| Of those in Viran's dataset | 312 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 714 | 33% (233) | 0.7% (592 of 91494) | 1.12 |
| balanced | 90 | 669 | 42% (284) | 0.9% (865 of 91494) | 1.15 |
| wide | 270 | 537 | 53% (286) | 1.6% (1477 of 91494) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 669 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 39% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 1.01 to 1.32) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.10 (95% interval 1.76 to 2.50) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1232.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-28: before 43% (200 of 468), after 42% (84 of 201)

## Leakage
- Signals with any linked tender: 396. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1147.

## Out of time
- cut 2022-06-28: before 43% (200 of 468), after 42% (84 of 201). Holds.

## Organisations
- 659 organisations in the signals, 659 found as buyers in the corpus (451 exact name, 0 by name inside name, 0 by key words, 208 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-06: ACM HABITAT - OPH Montpellier Méditerranée Métropole, Realisation De Diagnostics Immobiliers Sur Le Patrimoine D'Acm Habitat | Estimated timing for further notices: 30.10.2025 | parsed window 2025-10-30..2025-10-30 (date) (401335-2021). [source](https://ted.europa.eu/en/notice/-/detail/401335-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-28.  
  **Happened** 2025-09-19, 1505 days later: ACM HABITAT - OPH Montpellier Méditerranée Métropole, REALISATION DE TESTS ETANCHEITE A L'AIR. [ted:615905-2025](https://ted.europa.eu/en/notice/-/detail/615905-2025)
- **Saw** 2021-11-12: Landeshauptstadt München, Baureferat, Stadtgebiet München Süd, Unterhalt, Markierungsarbeiten, Weißmarkierung, Teil A; Vergabe-Nr.: T29c272821 | Estimated timing for further notices: 4. Quartal 2022 | parsed window 2022-10-01..2022-12-31 (quarter) (575869-2021). [source](https://ted.europa.eu/en/notice/-/detail/575869-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-08-19, 280 days later: Landeshauptstadt München, Baureferat, Elektroinstallationsarbeiten, Außenbereich. [ted:451764-2022](https://ted.europa.eu/en/notice/-/detail/451764-2022)
- **Saw** 2021-12-17: metropole europeenne de lille, travaux de maintenance des ouvrages d'art et parcs de stationnement en ouvrage de la Métropole Européenne de Lille - 3 lots | Estimated timing for further notices: second trimestre 2025 | parsed window 2025-04-01..2025-06-30 (quarter) (642570-2021). [source](https://ted.europa.eu/en/notice/-/detail/642570-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-05-02, 1232 days later: Métropole Européenne de Lille, Travaux d'étanchéité des caniveaux du viaduc métro Oscar LAMBRET. [ted:282815-2025](https://ted.europa.eu/en/notice/-/detail/282815-2025)
- **Saw** 2022-04-12: département de Mayotte, mission d'amo pour le suivi de l'exécution des marchés de transports scolaires du Département de Mayotte et la mise en place des marchés de transports | Estimated timing for further notices: mai 2026 | parsed window 2026-05-01..2026-05-31 (month) (192472-2022). [source](https://ted.europa.eu/en/notice/-/detail/192472-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-08-14.  
  **Happened** 2026-03-10, 1428 days later: Département-Région de Mayotte, Concours restreint de maîtrise d’œuvre sur Esquisse+ pour la requalification du complexe sportif de Chiconi. [ted:163940-2026](https://ted.europa.eu/en/notice/-/detail/163940-2026)
- **Saw** 2023-12-01: ОБЩИНА ВЕЛИКО ТЪРНОВО, Разширение на подземна телекомуникационна мрежа на територията на община Велико Търново | Estimated timing for further notices: Община Велико Търново предвижда да обяви нова поръчка с идентичен предмет след изтичане на договора по настоящата. Индикативен график на обявяване - ноември 2025 г. | parse (730221-2023). [source](https://ted.europa.eu/en/notice/-/detail/730221-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-08-22, 630 days later: ОБЩИНА ВЕЛИКО ТЪРНОВО, „Изграждане на многофункционална спортна площадка и зона за отдих, игри и колективни мероприятия в парк „Отец Паисий Хилендарски”, с. Самоводене, община Велико Търново”. [ted:549129-2025](https://ted.europa.eu/en/notice/-/detail/549129-2025)

Signals with no tender (false alarms): 2023-01-20 communauté de Communes flandre lys (40538-2023); 2021-04-02 Iarnród Eireann-Irish Rail (168836-2021); 2022-02-25 synd mixte traitement dechets menagers (102733-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824710-2026](https://ted.europa.eu/en/notice/-/detail/824710-2026) 2026-11-27; [ted:824803-2026](https://ted.europa.eu/en/notice/-/detail/824803-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
