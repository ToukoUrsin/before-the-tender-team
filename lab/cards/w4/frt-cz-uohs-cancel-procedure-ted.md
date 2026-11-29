# PROVEN: Czechia: UOHS cancels a tender procedure (TED-numbered decisions only, TED corpus only)

**Idea.** Strict version of the Czech rule: only decisions that quote a TED notice number, scored on the TED corpus alone.
**Rule.** If UOHS cancels a tender procedure whose TED notice number is in the decision, expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** UOHS decision collection, public procurement (uohs.gov.cz, Sbirky rozhodnuti)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 56 in the file, 49 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 25 of 49 (95% interval 37% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 51%; n=49) |
| Baseline 2: matched organisations without the signal | 0.4% (162 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 2.72 (95% interval 1.44 to 5.14) |
| Lift over matched organisations | 36.43 (95% interval 3.50 to 378.93) |
| Lead time (signal to tender) | median 65.0 days; middle half 24.0 to 117.0; 68% at least 30 days ahead (n=25) |
| Real tenders in scope | 17288; caught 59 (0.3%); missed 17229 |
| Of those in Viran's dataset | 64 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 51 | 39% (20) | 0.2% (38 of 17288) | 3.88 |
| balanced | 240 | 49 | 51% (25) | 0.3% (59 of 17288) | 2.72 |
| wide | 365 | 45 | 58% (26) | 0.4% (66 of 17288) | 2.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 49 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 37% to 64% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.72 (95% interval 1.44 to 5.14) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 36.43 (95% interval 3.50 to 378.93) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 56 of 56 dates are estimates; scored 5 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 65.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-30: before 56% (19 of 34), after 40% (6 of 15)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (8.0%). Signals dated by an archive copy or an estimate: 56. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-30: before 56% (19 of 34), after 40% (6 of 15). Holds.

## Organisations
- 49 organisations in the signals, 49 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 32 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-15: Oblastní nemocnice Příbram, a.s., UOHS cancels the tender procedure | challenged notice 132132-2022: Datová úložiště (S0196/2022). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-18346.html)  
  **Predicted** If UOHS cancels a tender procedure whose TED notice number is in the decision, expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public. Window closes 2023-05-13.  
  **Happened** 2023-03-10, 176 days later: Oblastní nemocnice Příbram, a.s., Datová úložiště II. [ted:146040-2023](https://ted.europa.eu/en/notice/-/detail/146040-2023)
- **Saw** 2022-11-08: Ministerstvo práce a sociálních věcí, UOHS cancels the tender procedure | challenged notice 255629-2022: Strategické poradenství v ICT (S0302/2022/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-18459.html)  
  **Predicted** If UOHS cancels a tender procedure whose TED notice number is in the decision, expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public. Window closes 2023-07-06.  
  **Happened** 2022-12-02, 24 days later: Česká republika - Ministerstvo práce a sociálních věcí, Strategické poradenství v ICT II. [ted:672810-2022](https://ted.europa.eu/en/notice/-/detail/672810-2022)
- **Saw** 2023-09-07: Český hydrometeorologický ústav, UOHS cancels the tender procedure | challenged notice 94486-2023: Monitoring jakosti podzemních vod 2023 - 2024 (S0181/2023/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-19196.html)  
  **Predicted** If UOHS cancels a tender procedure whose TED notice number is in the decision, expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public. Window closes 2024-05-04.  
  **Happened** 2024-01-02, 117 days later: Český hydrometeorologický ústav, Monitoring jakosti podzemních vod 2024. [ted:123-2024](https://ted.europa.eu/en/notice/-/detail/123-2024)
- **Saw** 2024-12-09: Fakultní nemocnice Hradec Králové, UOHS cancels the tender procedure | challenged notice 254284-2024: Výpůjčka biochemické linky, včetně dodávky spotřebního materiálu a servisního zabezpečení (S0644/2024/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-22398.html)  
  **Predicted** If UOHS cancels a tender procedure whose TED notice number is in the decision, expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public. Window closes 2025-08-06.  
  **Happened** 2025-02-12, 65 days later: Fakultní nemocnice Hradec Králové, Výpůjčka biochemické linky, včetně dodávky spotřebního materiálu a servisního zabezpečení. [ted:96296-2025](https://ted.europa.eu/en/notice/-/detail/96296-2025)
- **Saw** 2025-03-24: Nemocnice Rudolfa a Stefanie Benešov, a.s., nemocnice Středočeského kraje, UOHS cancels the tender procedure | challenged notice 638933-2024: Rekonstrukce pavilonu gynekologie včetně vybudování 6. centrálního operačního sálu (S1001/2024/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-22746.html)  
  **Predicted** If UOHS cancels a tender procedure whose TED notice number is in the decision, expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public. Window closes 2025-11-19.  
  **Happened** 2025-03-31, 7 days later: Nemocnice Rudolfa a Stefanie Benešov, a.s., nemocnice Středočeského kraje, Rekonstrukce pavilonu gynekologie včetně vybudování 6. centrálního operačního sálu. [ted:205421-2025](https://ted.europa.eu/en/notice/-/detail/205421-2025)

Signals with no tender (false alarms): 2021-11-11 České vysoké učení technické v Praze (S0316/2021/VZ); 2022-10-10 Ministerstvo vnitra (S0309/2022/VZ); 2025-07-02 Ministerstvo obrany (S1054/2024/VZ).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:824889-2026](https://ted.europa.eu/en/notice/-/detail/824889-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
