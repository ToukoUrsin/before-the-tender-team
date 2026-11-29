# DEAD: A medical or laboratory supply contract is bridged until the new tender

**Idea.** The bridge signals restricted to medical and laboratory purchases (CPV 33, 38, 85), where a running supply cannot stop.
**Rule.** If a modification or direct-award notice for a medical or laboratory contract bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.06, interval 0.86 to 1.32, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 780 in the file, 240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 101 of 240 (95% interval 36% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 42%; n=240) |
| Baseline 2: matched organisations without the signal | 14% (960 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.06 (95% interval 0.86 to 1.32) |
| Lift over matched organisations | 3.01 (95% interval 2.13 to 4.26) |
| Lead time (signal to tender) | median 57.0 days; middle half 17.0 to 150.0; 68% at least 30 days ahead (n=101) |
| Real tenders in scope | 59001; caught 709 (1.2%); missed 58292 |
| Of those in Viran's dataset | 848 in scope, 7 caught |

## What to tune: how explicit the notice is about the new tender
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["until-wording, call already out"] | 114 | 65% (74) | 1.1% (638 of 59001) | 0.97 |
| balanced | ["until-wording, call already out", "until-wording, no call yet"] | 240 | 42% (101) | 1.2% (709 of 59001) | 1.06 |
| wide | ["until-wording, call already out", "until-wording, no call yet", "new tender only mentioned"] | 480 | 34% (162) | 2.0% (1190 of 59001) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 240 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 36% to 48% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.86 to 1.32) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.01 (95% interval 2.13 to 4.26) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 57.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-10: before 40% (67 of 168), after 47% (34 of 72)

## Leakage
- Signals with any linked tender: 241. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (5.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 780.

## Out of time
- cut 2025-02-10: before 40% (67 of 168), after 47% (34 of 72). Holds.

## Organisations
- 298 organisations in the signals, 298 found as buyers in the corpus (91 exact name, 0 by name inside name, 0 by key words, 207 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-07: UNIWERSYTECKI SZPITAL KLINICZNY IM JANA MIKULICZA - RADECKIEGO WE WROCŁAWIU, Direct award to bridge until the new tender ("do momentu rozstrzygnięcia nowej procedury przetargowej"): Dostawa sprzętu specjalistycznego dla Kliniki Chirurgii Urazowej  i Chirurgii Ręki oraz dla Kliniki Ortopedii i Traumatologii Ruchu (Endoprotezy) (339126-2023). [source](https://ted.europa.eu/en/notice/-/detail/339126-2023)  
  **Predicted** If a modification or direct-award notice for a medical or laboratory contract bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-06-06.  
  **Happened** 2024-03-28, 295 days later: UNIWERSYTECKI SZPITAL KLINICZNY IM JANA MIKULICZA - RADECKIEGO WE WROCŁAWIU, Dostawa specjalistycznego sprzętu medycznego dla Kliniki Ortopedii, Traumatologii Narządu Ruchu i Chirurgii Ręki. [ted:186444-2024](https://ted.europa.eu/en/notice/-/detail/186444-2024)
- **Saw** 2023-09-29: KLINIČKI BOLNIČKI CENTAR ZAGREB, Contract extended until the new tender ("do sklapanja novog ugovora putem zajedničke javne nabave 7"): JEDNOGODIŠNJA NABAVA LIJEKOVA - 7 (588313-2023). [source](https://ted.europa.eu/en/notice/-/detail/588313-2023)  
  **Predicted** If a modification or direct-award notice for a medical or laboratory contract bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-09-28.  
  **Happened** 2024-02-26, 150 days later: Klinički bolnički centar Zagreb, Jednogodišnja nabava lijekova - dijetetski pripravci. [ted:118082-2024](https://ted.europa.eu/en/notice/-/detail/118082-2024)
- **Saw** 2024-06-26: SYKEHUSINNKJØP HF, Direct award to bridge until the new tender ("re-procure"): Intention notice: Instrument for allergy and auto-antibodies analyses for the University Hospital of North Norway. (378982-2024). [source](https://ted.europa.eu/en/notice/-/detail/378982-2024)  
  **Predicted** If a modification or direct-award notice for a medical or laboratory contract bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-06-26.  
  **Happened** 2024-07-05, 9 days later: SYKEHUSINNKJØP HF, Instrument for automated titration of blood type antibodies against A/B, with associated instrument dependent consumables.. [ted:401818-2024](https://ted.europa.eu/en/notice/-/detail/401818-2024)
- **Saw** 2024-07-22: Uniwersyteckie Centrum Kliniczne, Contract extended until the new tender ("do czasu rozstrzygnięcia nowego postępowania przetargowego"): Pakiet 38- Dostawa wyrobów jednorazowego użytku dla UCK. (439267-2024). [source](https://ted.europa.eu/en/notice/-/detail/439267-2024)  
  **Predicted** If a modification or direct-award notice for a medical or laboratory contract bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-07-22.  
  **Happened** 2024-08-08, 17 days later: Uniwersyteckie Centrum Kliniczne, 216/PN/2024 - Dostawa wyrobów medycznych jednorazowego użytku na potrzeby całego szpitala dla UCK. [ted:478911-2024](https://ted.europa.eu/en/notice/-/detail/478911-2024)
- **Saw** 2025-04-29: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ДОБРИЧ АД, Contract extended until the new tender ("до сключване на нов договор"): Доставка на лекарствени продукти по обособени позиции, чрез периодични доставки по заявка за нуждите на "МБАЛ - Добрич АД (274781-2025). [source](https://ted.europa.eu/en/notice/-/detail/274781-2025)  
  **Predicted** If a modification or direct-award notice for a medical or laboratory contract bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-04-29.  
  **Happened** 2025-06-25, 57 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ДОБРИЧ АД, Доставка на лекарствени продукти по обособени позиции, чрез периодични доставки по заявка за нуждите на "МБАЛ - Добрич АД. [ted:408172-2025](https://ted.europa.eu/en/notice/-/detail/408172-2025)

Signals with no tender (false alarms): 2023-01-03 IRCCS - Istituto Romagnolo per lo Studio dei Tumori "Dino Amadori", IRST s.r.l. (2478-2023); 2023-11-21 Uniwersytecki Szpital Kliniczny w Poznaniu (705475-2023); 2025-01-30 Kujawsko – Pomorskie Centrum Pulmonologii w Bydgoszczy (63933-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
