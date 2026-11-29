# PROVEN: TED prior notices: the buyer states the planned date of the contract notice

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 35048 in the file, 30786 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 21698 of 30786 (95% interval 70% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 70%; n=30520) |
| Baseline 2: matched organisations without the signal | 11% (8120 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 2.12 (95% interval 2.09 to 2.16) |
| Lift over matched organisations | 6.46 (95% interval 6.25 to 6.67) |
| Lead time (signal to tender) | median 36.0 days; middle half 13.0 to 74.0; 56% at least 30 days ahead (n=21698) |
| Real tenders in scope | 371904; caught 46815 (13%); missed 325089 |
| Of those in Viran's dataset | 4783 in scope, 892 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 32491 | 58% (18954) | 9.1% (33904 of 371904) | 2.26 |
| balanced | 90 | 30786 | 70% (21698) | 13% (46815 of 371904) | 2.12 |
| wide | 270 | 25575 | 80% (20502) | 17% (61485 of 371904) | 1.76 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30786 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 70% to 71% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.12 (95% interval 2.09 to 2.16) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.46 (95% interval 6.25 to 6.67) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-25: before 70% (15156 of 21554), after 71% (6542 of 9232)

## Leakage
- Signals with any linked tender: 26955. Tender on or before the signal (and none after): 345. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3355 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 35048.

## Out of time
- cut 2025-08-25: before 70% (15156 of 21554), after 71% (6542 of 9232). Holds.

## Organisations
- 6448 organisations in the signals, 6446 found as buyers in the corpus (1988 exact name, 2 by name inside name, 0 by key words, 4456 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-04: VAS “Ceļu satiksmes drošības direkcija”, Latvia – Business and management consultancy services – Konsultācijas ilgtspējas tiesību aktu prasību integrācijai VAS “Ceļu satiksmes drošības direkcija” plānošanas dokumentos un saimnieciskās darbības procesos | planned date of the contract notice (BT-127): 2024-06-14 | notice type pin-only (328126-2024). [source](https://ted.europa.eu/en/notice/-/detail/328126-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-09-12.  
  **Happened** 2024-07-10, 36 days later: VAS “Ceļu satiksmes drošības direkcija”, Konsultācijas ilgtspējas tiesību aktu prasību integrācijai VAS “Ceļu satiksmes drošības direkcija” plānošanas dokumentos un saimnieciskās darbības procesos. [ted:413075-2024](https://ted.europa.eu/en/notice/-/detail/413075-2024)
- **Saw** 2024-11-25: Rīgas Stradiņa universitāte, Latvia – Repair and maintenance services – Aukstuma kameru, saldētavu, ledusskapju un ledus mašīnas tehniskās apkopes, diagnostika, remonti to atrašanās vietā un lietotāju apmācība | planned date of the contract notice (BT-127): 2025-01-03 | notice type pin-rtl (716899-2024). [source](https://ted.europa.eu/en/notice/-/detail/716899-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-04-03.  
  **Happened** 2025-02-07, 74 days later: Rīgas Stradiņa universitāte, Dažādu laboratorijas iekārtu un ierīču kalibrēšana un verificēšana. [ted:86207-2025](https://ted.europa.eu/en/notice/-/detail/86207-2025)
- **Saw** 2025-07-01: Rīgas Tehniskā universitāte, Latvia – Software package and information systems – Studiju un darba procesu kvalitātes novērtēšanas sistēma un tās ieviešana | planned date of the contract notice (BT-127): 2025-07-02 | notice type pin-only (422967-2025). [source](https://ted.europa.eu/en/notice/-/detail/422967-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-30.  
  **Happened** 2025-07-14, 13 days later: Rīgas Tehniskā universitāte, Studiju un darba procesu kvalitātes novērtēšanas sistēma un tās ieviešana. [ted:457199-2025](https://ted.europa.eu/en/notice/-/detail/457199-2025)
- **Saw** 2025-10-16: Pašvaldības kapitālsabiedrība, Sabiedrība ar ierobežotu atbildību "Preiļu saimnieks", Latvia – Transport equipment and auxiliary products to transportation – Komunālo daudzfunkcionālo traktoru ar papildaprīkojumu iegāde | planned date of the contract notice (BT-127): 2025-11-19 | notice type pin-rtl (683361-2025). [source](https://ted.europa.eu/en/notice/-/detail/683361-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-02-17.  
  **Happened** 2025-10-20, 4 days later: Pašvaldības kapitālsabiedrība, Sabiedrība ar ierobežotu atbildību "Preiļu saimnieks", Komunālo daudzfunkcionālo traktoru ar papildaprīkojumu iegāde. [ted:687253-2025](https://ted.europa.eu/en/notice/-/detail/687253-2025)
- **Saw** 2026-04-23: Gobierno de Navarra - Servicio de Patrimonio, Spain – Water-tender vehicles – Adquisición de 2 autobombas forestales pesadas (BPF) para el Servicio de Bomberos de Navarra / Nafarroako Suhiltzaileak | planned date of the contract notice (BT-127): 2026-07-14 | notice type pin-rtl (278522-2026). [source](https://ted.europa.eu/en/notice/-/detail/278522-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-10-12.  
  **Happened** 2026-08-28, 127 days later: Gobierno de Navarra - Servicio de Patrimonio, Adquisición de 2 autobombas forestales pesadas (BPF) para el Servicio de Bomberos de Navarra / Nafarroako Suhiltzaileak. [ted:595470-2026](https://ted.europa.eu/en/notice/-/detail/595470-2026)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-08-28 Intergemeentelijke Sociale Dienst (ISD) Bollenstreek (515831-2024); 2025-07-02 Kommunalberatung Rheinland-Pfalz GmbH (426715-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
