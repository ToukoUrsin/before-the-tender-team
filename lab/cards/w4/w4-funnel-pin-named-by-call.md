# PROVEN: TED prior notice that a later call formally names

**Idea.** A buyer publishes a prior information notice; the call that follows names that notice in its own form fields.
**Rule.** If a buyer publishes a prior information notice on TED, expect a call on TED that formally names that notice (previous planning or previous notice field) within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 46724 in the file, 27924 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 8866 of 27924 (95% interval 31% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 96%; n=25647) |
| Baseline 2: matched organisations without the signal | 84% (9286 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.08 (95% interval 1.08 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.13 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 13812 codes ever seen in a notice |
| Lead time (signal to tender) | median 46.0 days; middle half 21.0 to 91.0; 68% at least 30 days ahead (n=8866) |
| Real tenders in scope | 360613; caught 22661 (6.3%); missed 337952 |
| Of those in Viran's dataset | 5063 in scope, 214 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 38824 | 29% (11182) | 5.4% (19561 of 360613) | 1.11 |
| balanced | 365 | 27924 | 32% (8866) | 6.3% (22661 of 360613) | 1.08 |
| wide | 540 | 19348 | 31% (6057) | 6.4% (22925 of 360613) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 27924 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 31% to 32% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 13812 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.08 (95% interval 1.08 to 1.09) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 46.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-11: before 31% (6079 of 19569), after 33% (2787 of 8355)

## Leakage
- Signals with any linked tender: 13812. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1029 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 46724.
- Codes seen in any notice: 13812; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-11: before 31% (6079 of 19569), after 33% (2787 of 8355). Holds.

## Organisations
- 9427 organisations in the signals, 9427 found as buyers in the corpus (2488 exact name, 0 by name inside name, 0 by key words, 6939 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-25: Lotnicza Akademia Wojskowa, Dostawa silników lotniczych Continental IO-240B-32B (716276-2024). [source](https://ted.europa.eu/en/notice/-/detail/716276-2024)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED that formally names that notice (previous planning or previous notice field) within 365 days. Window closes 2025-11-25.  
  **Happened** 2025-02-24, 91 days later: Lotnicza Akademia Wojskowa, Przedmiotem zamówienia jest dostawa silników lotniczych Continental IO­240B­32B do statków powietrznych Diamond, z podziałem na zadania.. [ted:122029-2025](https://ted.europa.eu/en/notice/-/detail/122029-2025)
- **Saw** 2025-04-17: Agentúra pre núdzové zásoby ropy a ropných výrobkov, v angl. jazyku Emergency Oil Stocks Agency, Výber uznaného skladovateľa núdzových zásob ropných výrobkov pre časovo obmedzené obdobie (250905-2025). [source](https://ted.europa.eu/en/notice/-/detail/250905-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED that formally names that notice (previous planning or previous notice field) within 365 days. Window closes 2026-04-17.  
  **Happened** 2025-05-08, 21 days later: Agentúra pre núdzové zásoby ropy a ropných výrobkov, v angl. jazyku Emergency Oil Stocks Agency, VÝBER UZNANÝCH SKLADOVATEĽOV NÚDZOVÝCH ZÁSOB ROPNÝCH VÝROBKOV PODĽA § 8 ODS. 2 ZÁKONA Č. 218/2013 Z. Z.. [ted:295808-2025](https://ted.europa.eu/en/notice/-/detail/295808-2025)
- **Saw** 2025-05-20: VSIA Latvijas Valsts ceļi, “Tiltu būvprojektu izstrāde un autoruzraudzība (Sudas tilts autoceļa P3 Garkalne – Alauksts 36,20 km un Ogres tilts autoceļa V972 Madliena – Lēdmane 10,50 km) ( (322625-2025). [source](https://ted.europa.eu/en/notice/-/detail/322625-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED that formally names that notice (previous planning or previous notice field) within 365 days. Window closes 2026-05-20.  
  **Happened** 2025-05-26, 6 days later: VSIA Latvijas Valsts ceļi, Tiltu būvprojektu izstrāde un autoruzraudzība (Sudas tilts autoceļa P3 Garkalne – Alauksts 36,20 km un Ogres tilts autoceļa V972 Madliena – Lēdmane 10,50 km) (2 līgumi). [ted:337635-2025](https://ted.europa.eu/en/notice/-/detail/337635-2025)
- **Saw** 2025-06-19: Městská nemocnice Ostrava, příspěvková organizace, Zajištění standardů kybernetické bezpečnosti v Městské nemocnici Ostrava (396826-2025). [source](https://ted.europa.eu/en/notice/-/detail/396826-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED that formally names that notice (previous planning or previous notice field) within 365 days. Window closes 2026-06-19.  
  **Happened** 2025-11-25, 159 days later: Městská nemocnice Ostrava, příspěvková organizace, Zajištění standardů kybernetické bezpečnosti v Městské nemocnici Ostrava. [ted:780791-2025](https://ted.europa.eu/en/notice/-/detail/780791-2025)
- **Saw** 2025-11-07: Instytut Biologii Doświadczalnej im. M.Nenckiego PAN, Dostawa komputerów, dostawa urządzeń peryferyjnych, dostawa materiałów komputerowych oraz oprogramowania, z dopuszczeniem składania ofert częściowych (740164-2025). [source](https://ted.europa.eu/en/notice/-/detail/740164-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED that formally names that notice (previous planning or previous notice field) within 365 days. Window closes 2026-11-07.  
  **Happened** 2025-12-23, 46 days later: Instytut Biologii Doświadczalnej im. M.Nenckiego PAN, Dostawa komputerów, dostawa urządzeń peryferyjnych, dostawa materiałów komputerowych oraz oprogramowania, z dopuszczeniem składania ofert częściowych, oznaczenie sprawy: AZP-261-51/2025. [ted:858503-2025](https://ted.europa.eu/en/notice/-/detail/858503-2025)

Signals with no tender (false alarms): 2024-07-01 SIA "Rīgas ūdens" (388999-2024); 2024-12-13 Judetul Harghita (765895-2024); 2025-10-09 SYKEHUSINNKJØP HF (662293-2025).
Tenders with no signal (misses): [ted:824543-2026](https://ted.europa.eu/en/notice/-/detail/824543-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-formal-refs.jsonl (45959 tenders). Thresholds: lab/bench.py, top of file.
