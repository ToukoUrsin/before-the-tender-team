# PARTIAL: Slovakia: the buyer itself stops a tender (needs changed or no money) and the same object comes back as a new call

**Idea.** When a Slovak buyer closes a tender without a winner by its own decision (changed needs or lack of funds), the need is reworked, and the new call comes later than after a failed tender, so there is more time to prepare.
**Rule.** If a Slovak buyer publishes a result notice saying no winner was chosen because its needs changed or money is lacking, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Vestník verejného obstarávania (ÚVO bulletin), result notices above and below the EU threshold; field 'Informácia, či bol vybratý víťaz: Nebol vybratý žiadny víťaz a súťaž je ukončená'

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.62 (95% interval 1.19 to 2.20) over a baseline of 23%; need 1.5 with the lower end above 1.2); fails: lead time (median 29.0 days (need 30))

| | |
|---|---|
| Signals | 202 in the file, 202 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 75 of 202 (95% interval 31% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 37%; n=202) |
| Baseline 2: matched organisations without the signal | 1.5% (277 control organisations) |
| Same organisations, same length of time just before the signal | 76% |
| Lift over random days | 1.62 (95% interval 1.19 to 2.20) |
| Lift over matched organisations | 21.57 (95% interval 7.52 to 61.88) |
| Lead time (signal to tender) | median 29.0 days; middle half 6.5 to 58.5; 49% at least 30 days ahead (n=75) |
| Real tenders in scope | 6268; caught 167 (2.7%); missed 6101 |
| Of those in Viran's dataset | 83 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 202 | 32% (65) | 1.8% (115 of 6268) | 2.47 |
| balanced | 180 | 202 | 37% (75) | 2.7% (167 of 6268) | 1.62 |
| wide | 365 | 202 | 45% (91) | 3.7% (231 of 6268) | 0.92 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 202 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 31% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.62 (95% interval 1.19 to 2.20) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 21.57 (95% interval 7.52 to 61.88) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 29.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-31: before 32% (46 of 142), after 48% (29 of 60)

## Leakage
- Signals with any linked tender: 93. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 19 (25%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-31: before 32% (46 of 142), after 48% (29 of 60). Holds.

## Organisations
- 146 organisations in the signals, 146 found as buyers in the corpus (56 exact name, 0 by name inside name, 0 by key words, 90 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-11: Obec Lipovec, Result notice 4844 - IPP: no winner chosen, procedure closed (whole notice). Zníženie energetickej náročnosti polyfunkčnej budovy II. (1342571). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1342571)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen because its needs changed or money is lacking, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2025-09-07.  
  **Happened** 2025-03-12, 1 days later: Obec Lipovec, Zníženie energetickej náročnosti polyfunkčnej budovy II.. [uvo:1342725](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1342725)
- **Saw** 2025-03-21: Ministerstvo spravodlivosti Slovenskej republiky, Result notice 5406 - VSS: no winner chosen, procedure closed (whole notice). Systémová a aplikačná podpora Informačného systému Rozvoj elektronických služieb súdnictva (IS RESS) (1342831). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1342831)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen because its needs changed or money is lacking, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2025-09-17.  
  **Happened** 2025-03-27, 6 days later: Ministerstvo spravodlivosti Slovenskej republiky, Systémová a aplikačná podpora informačného systému Elektronický súdny spis (IS ESS). [ted:198060-2025](https://ted.europa.eu/en/notice/-/detail/198060-2025)
- **Saw** 2025-07-16: Národná transfúzna služba SR, Result notice 11581 - VST: no winner chosen, procedure closed (whole notice). Rozšírenie hyperkonvergovaných nodov Simplivity a operačných systémov pre potreby rozšírenia existujúcej infraštruktúry vrátane obnovy regionálnych pobočiek (1359600). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1359600)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen because its needs changed or money is lacking, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2026-01-12.  
  **Happened** 2025-10-22, 98 days later: Národná transfúzna služba SR, Rozšírenie hyperkonvergovaných nodov Simplivity a operačných systémov pre potreby rozšírenia existujúcej infraštruktúry vrátane obnovy regionálnych pobočiek. [ted:695909-2025](https://ted.europa.eu/en/notice/-/detail/695909-2025)
- **Saw** 2025-08-06: Centrum vedecko-technických informácií SR, Result notice 12830 - VSS: no winner chosen, procedure closed (whole notice). Zabezpečenie prístupu k údajom v globálnej bibliometrickej citačnej databáze na roky 2026-2028 (1362448). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1362448)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen because its needs changed or money is lacking, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2026-02-02.  
  **Happened** 2025-10-02, 57 days later: Centrum vedecko-technických informácií Slovenskej republiky, Zabezpečenie prístupu k údajom v globálnej bibliometrickej citačnej databáze na roky 2026-2028. [ted:644672-2025](https://ted.europa.eu/en/notice/-/detail/644672-2025)
- **Saw** 2025-10-22: Mesto Prievidza, Result notice 16745 - IPP: no winner chosen, procedure closed (whole notice). Revitalizácia vnútrobloku na Baníckej ulici v Prievidzi. (1372475). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1372475)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen because its needs changed or money is lacking, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2026-04-20.  
  **Happened** 2025-11-20, 29 days later: Mesto Prievidza, Revitalizácia vnútrobloku na Baníckej ulici v Prievidzi. [uvo:1376444](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1376444)

Signals with no tender (false alarms): 2025-06-30 Obec Veľká Ida (1357196); 2025-03-25 Prešovská univerzita v Prešove - Rektorát (1344227); 2025-04-17 Banskobystrický samosprávny kraj (1345164).
Tenders with no signal (misses): [ted:824625-2026](https://ted.europa.eu/en/notice/-/detail/824625-2026) 2026-11-27; [ted:824679-2026](https://ted.europa.eu/en/notice/-/detail/824679-2026) 2026-11-27; [ted:825282-2026](https://ted.europa.eu/en/notice/-/detail/825282-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-24 to 2026-11-27; plus lab/corpus_extra/w4cd-czsk-sk-calls.jsonl (17468 tenders). Thresholds: lab/bench.py, top of file.
