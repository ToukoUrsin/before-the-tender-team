# PROVEN: Czechia: the competition office (UOHS) cancels a tender procedure

**Idea.** When the Czech review body cancels the whole tender procedure, the purchase is still needed, so the same buyer publishes a new call for the same object.
**Rule.** If UOHS cancels a tender procedure (operative part "rusi zadavaci rizeni"; decision final and not quashed on appeal), expect a new call from the same buyer for the same object (a different procedure, on TED or in the national bulletin) within 240 days of the decision becoming final and public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** UOHS decision collection, public procurement (uohs.gov.cz, Sbirky rozhodnuti)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 75 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 36 of 67 (95% interval 42% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 54%; n=67) |
| Baseline 2: matched organisations without the signal | 0.3% (179 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 3.72 (95% interval 2.00 to 6.91) |
| Lift over matched organisations | 52.14 (95% interval 5.02 to 541.85) |
| Lead time (signal to tender) | median 70.0 days; middle half 25.5 to 134.5; 69% at least 30 days ahead (n=36) |
| Real tenders in scope | 21694; caught 70 (0.3%); missed 21624 |
| Of those in Viran's dataset | 67 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 69 | 38% (26) | 0.2% (44 of 21694) | 4.00 |
| balanced | 240 | 67 | 54% (36) | 0.3% (70 of 21694) | 3.72 |
| wide | 365 | 62 | 58% (36) | 0.4% (77 of 21694) | 3.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 42% to 65% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.72 (95% interval 2.00 to 6.91) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 52.14 (95% interval 5.02 to 541.85) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 75 of 75 dates are estimates; scored 5 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-01: before 57% (27 of 47), after 45% (9 of 20)

## Leakage
- Signals with any linked tender: 43. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (5.6%). Signals dated by an archive copy or an estimate: 75. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-01: before 57% (27 of 47), after 45% (9 of 20). Holds.

## Organisations
- 66 organisations in the signals, 66 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 46 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-05: Ministerstvo práce a sociálních věcí, UOHS cancels the tender procedure | challenged notice F2020-032736: Podpora, nutný rozvoj a ukončení OKaplikací rezortu MPSV (S0040/2021). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-17750.html)  
  **Predicted** If UOHS cancels a tender procedure (operative part "rusi zadavaci rizeni"; decision final and not quashed on appeal), expect a new call from the same buyer for the same object (a different procedure, on TED or in the national bulletin) within 240 days of the decision becoming final and public. Window closes 2022-08-02.  
  **Happened** 2022-04-13, 129 days later: Česká republika - Ministerstvo práce a sociálních věcí, Podpora, nutný rozvoj a ukončení OKaplikací rezortu MPSV. [ted:195731-2022](https://ted.europa.eu/en/notice/-/detail/195731-2022)
- **Saw** 2022-09-15: Oblastní nemocnice Příbram, a.s., UOHS cancels the tender procedure | challenged notice 132132-2022: Datová úložiště (S0196/2022). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-18346.html)  
  **Predicted** If UOHS cancels a tender procedure (operative part "rusi zadavaci rizeni"; decision final and not quashed on appeal), expect a new call from the same buyer for the same object (a different procedure, on TED or in the national bulletin) within 240 days of the decision becoming final and public. Window closes 2023-05-13.  
  **Happened** 2023-03-10, 176 days later: Oblastní nemocnice Příbram, a.s., Datová úložiště II. [ted:146040-2023](https://ted.europa.eu/en/notice/-/detail/146040-2023)
- **Saw** 2022-11-08: Ministerstvo práce a sociálních věcí, UOHS cancels the tender procedure | challenged notice 255629-2022: Strategické poradenství v ICT (S0302/2022/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-18459.html)  
  **Predicted** If UOHS cancels a tender procedure (operative part "rusi zadavaci rizeni"; decision final and not quashed on appeal), expect a new call from the same buyer for the same object (a different procedure, on TED or in the national bulletin) within 240 days of the decision becoming final and public. Window closes 2023-07-06.  
  **Happened** 2022-12-02, 24 days later: Česká republika - Ministerstvo práce a sociálních věcí, Strategické poradenství v ICT II. [ted:672810-2022](https://ted.europa.eu/en/notice/-/detail/672810-2022)
- **Saw** 2023-09-11: Statutární město Most, UOHS cancels the tender procedure | challenged notice 699410-2022: Rekonstrukce kulturně vzdělávacího centra REPRE v Mostě II. (S0322/2023/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-19200.html)  
  **Predicted** If UOHS cancels a tender procedure (operative part "rusi zadavaci rizeni"; decision final and not quashed on appeal), expect a new call from the same buyer for the same object (a different procedure, on TED or in the national bulletin) within 240 days of the decision becoming final and public. Window closes 2024-05-08.  
  **Happened** 2023-09-19, 8 days later: Statutární město Most, Rekonstrukce kulturně vzdělávacího centra REPRE v Mostě III.. [ted:563062-2023](https://ted.europa.eu/en/notice/-/detail/563062-2023)
- **Saw** 2024-12-09: Fakultní nemocnice Hradec Králové, UOHS cancels the tender procedure | challenged notice 254284-2024: Výpůjčka biochemické linky, včetně dodávky spotřebního materiálu a servisního zabezpečení (S0644/2024/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-22398.html)  
  **Predicted** If UOHS cancels a tender procedure (operative part "rusi zadavaci rizeni"; decision final and not quashed on appeal), expect a new call from the same buyer for the same object (a different procedure, on TED or in the national bulletin) within 240 days of the decision becoming final and public. Window closes 2025-08-06.  
  **Happened** 2025-02-12, 65 days later: Fakultní nemocnice Hradec Králové, Výpůjčka biochemické linky, včetně dodávky spotřebního materiálu a servisního zabezpečení. [ted:96296-2025](https://ted.europa.eu/en/notice/-/detail/96296-2025)

Signals with no tender (false alarms): 2021-04-03 Národní muzeum (S0366/2020/VZ); 2022-08-13 Obec Řitka (S0492/2021/VZ); 2024-12-09 Ředitelství silnic a dálnic s. p. (S0665/2024/VZ).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:824889-2026](https://ted.europa.eu/en/notice/-/detail/824889-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4frt-cz-vvz-2021.jsonl (6166 tenders). Thresholds: lab/bench.py, top of file.
