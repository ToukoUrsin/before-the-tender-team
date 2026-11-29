# PROVEN: TED prior notice, then a call that names it or carries the same buyer reference number

**Idea.** A buyer publishes a prior notice on TED; the call that follows from the same buyer formally names that notice or carries the same buyer reference number (TED field BT-22).
**Rule.** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 46724 in the file, 27924 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 11047 of 27924 (95% interval 39% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 96%; n=25590) |
| Baseline 2: matched organisations without the signal | 84% (9286 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.08 (95% interval 1.08 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.13 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 16907 codes ever seen in a notice |
| Lead time (signal to tender) | median 50.0 days; middle half 24.0 to 98.0; 71% at least 30 days ahead (n=11047) |
| Real tenders in scope | 360613; caught 26213 (7.3%); missed 334400 |
| Of those in Viran's dataset | 5063 in scope, 334 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 38824 | 35% (13549) | 6.3% (22655 of 360613) | 1.11 |
| balanced | 365 | 27924 | 40% (11047) | 7.3% (26213 of 360613) | 1.08 |
| wide | 540 | 19348 | 39% (7599) | 7.4% (26541 of 360613) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 27924 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 39% to 40% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 16907 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.08 (95% interval 1.08 to 1.09) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-11: before 39% (7602 of 19569), after 41% (3445 of 8355)

## Leakage
- Signals with any linked tender: 16907. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1128 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 46724.
- Codes seen in any notice: 16907; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-11: before 39% (7602 of 19569), after 41% (3445 of 8355). Holds.

## Organisations
- 9427 organisations in the signals, 9427 found as buyers in the corpus (2488 exact name, 0 by name inside name, 0 by key words, 6939 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-15: Koulutuskuntayhtymä OSAO, Työterveyspalveluiden markkinavuoropuhelu (620706-2024). [source](https://ted.europa.eu/en/notice/-/detail/620706-2024)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2025-10-15.  
  **Happened** 2025-04-02, 169 days later: Koulutuskuntayhtymä OSAO, Työterveyshuoltopalvelut koulutuskuntayhtymä OSAOn ja OSAO Edu Oy:n henkilöstölle. [ted:213260-2025](https://ted.europa.eu/en/notice/-/detail/213260-2025)
- **Saw** 2025-03-07: Siguldas novada pašvaldība, Ielu seguma atjaunošana Siguldas pilsētā (152035-2025). [source](https://ted.europa.eu/en/notice/-/detail/152035-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-03-07.  
  **Happened** 2025-03-31, 24 days later: Siguldas novada pašvaldība, Ielu seguma atjaunošana Siguldas pilsētā. [ted:202769-2025](https://ted.europa.eu/en/notice/-/detail/202769-2025)
- **Saw** 2025-06-04: Landkreis Rosenheim - Kreiseigener Hochbau, Erweiterung der Beruflichen Oberschule Rosenheim - Kleinbauten Außenanlagen (361291-2025). [source](https://ted.europa.eu/en/notice/-/detail/361291-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-06-04.  
  **Happened** 2025-06-10, 6 days later: Landkreis Rosenheim - Kreiseigener Hochbau, Erweiterung der Beruflichen Oberschule Rosenheim - Kleinbauten Außenanlagen. [ted:371466-2025](https://ted.europa.eu/en/notice/-/detail/371466-2025)
- **Saw** 2025-11-11: Agência para o Investimento e Comércio Externo de Portugal, E. P. E., Aquisição de computadores portáteis para a AICEP (745550-2025). [source](https://ted.europa.eu/en/notice/-/detail/745550-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-11-11.  
  **Happened** 2025-12-31, 50 days later: Agência para o Investimento e Comércio Externo de Portugal, EPE, Aquisição de computadores portáteis para a AICEP. [ted:869310-2025](https://ted.europa.eu/en/notice/-/detail/869310-2025)
- **Saw** 2025-11-19: Region Midtjylland, Høring Osteosyntese og skulderimplantater (766107-2025). [source](https://ted.europa.eu/en/notice/-/detail/766107-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-11-19.  
  **Happened** 2026-02-25, 98 days later: Region Midtjylland, Osteosyntesematerialer og skulderimplantater. [ted:133071-2026](https://ted.europa.eu/en/notice/-/detail/133071-2026)

Signals with no tender (false alarms): 2024-07-01 SIA "Rīgas ūdens" (388999-2024); 2024-12-11 Stadt Kaltenkirchen (755401-2024); 2025-02-10 Diputación Foral de Bizkaia - Departamento de Transportes, Movilidad y Turismo (88695-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-named-or-same-reference.jsonl (52539 tenders). Thresholds: lab/bench.py, top of file.
