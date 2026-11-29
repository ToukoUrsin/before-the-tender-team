# PARTIAL: TED tender with some lots left without a winner, then a call under the same buyer reference number

**Idea.** A buyer publishes a tender with some lots left without a winner on TED; the call that follows from the same buyer carries the same buyer reference number (TED field BT-22) as that notice.
**Rule.** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PARTIAL.** fails: hit rate (1.2%, 95% interval 1.1% to 1.4% (lower end must reach 10%))

| | |
|---|---|
| Signals | 41855 in the file, 24059 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.2%: 289 of 24059 (95% interval 1.1% to 1.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 96%; n=21998) |
| Baseline 2: matched organisations without the signal | 74% (9662 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.05 (95% interval 1.05 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.30 (95% interval 1.29 to 1.31) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 405 codes ever seen in a notice |
| Lead time (signal to tender) | median 35.0 days; middle half 14.0 to 98.0; 56% at least 30 days ahead (n=289) |
| Real tenders in scope | 579040; caught 558 (0.1%); missed 578482 |
| Of those in Viran's dataset | 6656 in scope, 8 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 37618 | 0.8% (287) | 0.1% (401 of 579040) | 1.08 |
| balanced | 365 | 24059 | 1.2% (289) | 0.1% (558 of 579040) | 1.05 |
| wide | 540 | 15965 | 1.2% (194) | 0.1% (568 of 579040) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 24059 scoreable signals (need 30)
- FAIL **hit rate**: 1.2%, 95% interval 1.1% to 1.4% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 405 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.05 to 1.06) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-26: before 1.2% (200 of 16867), after 1.2% (89 of 7192)

## Leakage
- Signals with any linked tender: 405. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 33 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 41855.
- Codes seen in any notice: 405; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-26: before 1.2% (200 of 16867), after 1.2% (89 of 7192). Holds.

## Organisations
- 13592 organisations in the signals, 13592 found as buyers in the corpus (3525 exact name, 0 by name inside name, 0 by key words, 10067 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-02: Spitalul Clinic Municipal de Urgenta Timisoara, MEDICAMENTE DIVERSE SI PNS 2024 (467714-2024). [source](https://ted.europa.eu/en/notice/-/detail/467714-2024)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2025-08-02.  
  **Happened** 2024-08-16, 14 days later: Spitalul Clinic Municipal de Urgenta Timisoara, MEDICAMENTE DIVERSE SI PNS -AC CADRU 48 LUNI. [ted:493536-2024](https://ted.europa.eu/en/notice/-/detail/493536-2024)
- **Saw** 2024-10-04: KRAPINSKO-ZAGORSKA ŽUPANIJA, Radovi na rekonstrukciji dvorca Stubički Golubovec-"ZEZ centar Zagorje" (598646-2024). [source](https://ted.europa.eu/en/notice/-/detail/598646-2024)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2025-10-04.  
  **Happened** 2024-10-10, 6 days later: KRAPINSKO-ZAGORSKA ŽUPANIJA, Radovi na rekonstrukciji dvorca Stubički Golubovec - "ZEZ centar Zagorje", ponovljeni postupak GRUPA 2. Radovi na dogradnji dvorca Stubički Golubovec i pristupnog prostora. [ted:612734-2024](https://ted.europa.eu/en/notice/-/detail/612734-2024)
- **Saw** 2025-07-04: Serviciul de Ambulanta Judetean Maramures, SERVICII DE REPARARE ŞI DE ÎNTREŢINERE A AUTOVEHICULELOR ŞI A ECHIPAMENTELOR CONEXE PENTRU MĂRCILE: VOLKSWAGEN, RENAULT, CITROëN și MERCEDES (436954-2025). [source](https://ted.europa.eu/en/notice/-/detail/436954-2025)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-07-04.  
  **Happened** 2025-12-12, 161 days later: Serviciul de Ambulanta Judetean Maramures, SERVICII DE REPARARE ȘI DE ÎNTREȚINERE A AUTOVEHICULELOR ȘI A ECHIPAMENTELOR CONEXE PENTRU AMBULANȚE 2026 - 2027. [ted:826658-2025](https://ted.europa.eu/en/notice/-/detail/826658-2025)
- **Saw** 2025-07-15: Klinički bolnički centar Zagreb, Nabava medicinskog potrošnog materijala i hemokultura za potrebe mikrobiologije (462427-2025). [source](https://ted.europa.eu/en/notice/-/detail/462427-2025)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-07-15.  
  **Happened** 2025-10-21, 98 days later: Klinički bolnički centar Zagreb, Nabava medicinskog potrošnog materijala i hemokultura za potrebe mikrobiologije. [ted:692064-2025](https://ted.europa.eu/en/notice/-/detail/692064-2025)
- **Saw** 2025-10-21: Spitalul Clinic Judetean de Urgenta Craiova, Acord cadru "Reactivi uzuali, medii de cultura si consumabile de laborator" (692419-2025). [source](https://ted.europa.eu/en/notice/-/detail/692419-2025)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-10-21.  
  **Happened** 2025-11-25, 35 days later: Spitalul Clinic Judetean de Urgenta Craiova, Reactivi și consumabile de laborator. [ted:780922-2025](https://ted.europa.eu/en/notice/-/detail/780922-2025)

Signals with no tender (false alarms): 2024-09-17 Spitalul de Boli Infectioase si Tropicale "Dr. Victor Babes" (557582-2024); 2024-07-22 Szpital Specjalistyczny im. Ludwika Rydygiera w Krakowie Sp. z o.o. (438442-2024); 2025-10-07 Uniwersytecki Szpital Kliniczny Nr 1 w Lublinie (656326-2025).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-same-reference.jsonl (12535 tenders). Thresholds: lab/bench.py, top of file.
