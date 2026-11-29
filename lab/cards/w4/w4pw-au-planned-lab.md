# PARTIAL: Australia: planned procurements in annual procurement plans, lab

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned lab procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PARTIAL.** fails: enough signals (24 scoreable signals (need 30))

| | |
|---|---|
| Signals | 29 in the file, 24 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 10 of 24 (95% interval 24% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=24) |
| Baseline 2: matched organisations without the signal | 97% (13 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.92 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 0.93 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 10 codes ever seen in a notice |
| Lead time (signal to tender) | median 36.5 days; middle half 11.8 to 174.2; 60% at least 30 days ahead (n=10) |
| Real tenders in scope | 777; caught 10 (1.3%); missed 767 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 24 | 29% (7) | 0.9% (7 of 777) | 1.00 |
| balanced | 365 | 24 | 42% (10) | 1.3% (10 of 777) | 1.00 |
| wide | 730 | 24 | 42% (10) | 1.3% (10 of 777) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 24 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 24% to 61% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 10 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.92 to 1.08) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-21: before 38% (5 of 13), after 45% (5 of 11)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (10%). Signals dated by an archive copy or an estimate: 29. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 10; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-03-21: before 38% (5 of 13), after 45% (5 of 11). Holds.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-30: CSIRO, Provision of Goods and Services for Laboratory Gases for CSIRO | 41100000 - Laboratory and scientific equipment | Amended | planned Quarter 4 2020/2021 | ref TBA (78CB0A65-8F1E-4A91-A91A-A6A54F374E76). [source](https://web.archive.org/web/20210330223909/https://www.tenders.gov.au/App/Show/4fdc9ea2-9dd7-b623-2ce6-67947907f0f0)  
  **Predicted** If an Australian Government agency lists a planned lab procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2022-03-30.  
  **Happened** 2021-12-02, 247 days later: CSIRO, Provision of Laboratory Gases and related Services. [austender:9e55843a-a1a9-4499-94ca-a0e076cd6d2e](https://www.tenders.gov.au/Atm/Show/9e55843a-a1a9-4499-94ca-a0e076cd6d2e)
- **Saw** 2022-03-20: Department of Industry, Science and Resources, Supply and installation of a Gas Chromatography Mass Spectrometer | 41100000 - Laboratory and scientific equipment | As Published | planned Quarter 4 2021/2022 | ref 2021/22 - NMI - 028 (0FD8D892-FC52-4292-BF55-6E9FB4936F74). [source](https://web.archive.org/web/20220320215709/https://www.tenders.gov.au/App/Show/7f39c34f-cf31-3216-4b91-e11d54f157a3?page=3)  
  **Predicted** If an Australian Government agency lists a planned lab procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-20.  
  **Happened** 2022-03-30, 10 days later: Department of Industry, Science and Resources, Provision of Two Gas Chromatography Mass Spectrometers (GC-MS). [austender:2e722c89-1bfc-417a-b271-226908ab05b7](https://www.tenders.gov.au/Atm/Show/2e722c89-1bfc-417a-b271-226908ab05b7)
- **Saw** 2022-03-20: Department of Industry, Science and Resources, Scientific Instrumentation (5 to 10) for Sports Drug Testing - mass spectrometry systems of various types | 41100000 - Laboratory and scientific equipment | As Published | planned Quarter 3 2021/2022 | ref 2021/22 - NMI - 033 (F14569A0-8416-4542-9504-270D41C224DA). [source](https://web.archive.org/web/20220320215548/https://www.tenders.gov.au/App/Show/7f39c34f-cf31-3216-4b91-e11d54f157a3?page=2)  
  **Predicted** If an Australian Government agency lists a planned lab procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-20.  
  **Happened** 2022-03-24, 4 days later: Department of Industry, Science and Resources, Scientific Instrumentation for Sports Drug Testing. [austender:8222751f-2eab-4174-a46e-dca6b530a401](https://www.tenders.gov.au/Atm/Show/8222751f-2eab-4174-a46e-dca6b530a401)
- **Saw** 2022-10-25: Department of Industry, Science and Resources, Acquisition of 2 Time of Flight Liquid Chromatograph Mass Spectrometer systems | 41100000 - Laboratory and scientific equipment | As Published | planned Quarter 2 2022/2023 | ref 2022/23 - NMI - 014 (DB1CF38D-FE3C-4FE9-877A-EFB2BC021A71). [source](https://web.archive.org/web/20221025012043/https://www.tenders.gov.au/App/Show/7f39c34f-cf31-3216-4b91-e11d54f157a3?page=2)  
  **Predicted** If an Australian Government agency lists a planned lab procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2022-12-22, 58 days later: Department of Industry, Science and Resources, 2 x Ultra-Performance Liquid Chromatography High-Resolution Mass Spectrometry (UHPLC-HRMS) systems.. [austender:a1661b1c-2e22-448a-b113-39aedba667f1](https://www.tenders.gov.au/Atm/Show/a1661b1c-2e22-448a-b113-39aedba667f1)
- **Saw** 2023-11-14: Department of Industry, Science and Resources, Total Organic Fluorine - Analyser | 41100000 - Laboratory and scientific equipment | As Published | planned Quarter 2 2023/2024 | ref 016 - NMI - 2023/24 (DB8025AA-9B88-4340-B0A7-8D2662F7BF79). [source](https://web.archive.org/web/20231114165859/https://www.tenders.gov.au/App/Show/7f39c34f-cf31-3216-4b91-e11d54f157a3?page=2)  
  **Predicted** If an Australian Government agency lists a planned lab procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-11-13.  
  **Happened** 2023-12-20, 36 days later: Department of Industry, Science and Resources, Purchase of Total Organic Fluorine-Analyser (Combustion Ion Chromatography system). [austender:519ea4dd-83a0-4bed-b8ae-7c03c049ef62](https://www.tenders.gov.au/Atm/Show/519ea4dd-83a0-4bed-b8ae-7c03c049ef62)

Signals with no tender (false alarms): 2021-03-17 Australian Nuclear Science and Technology Organisation (ACEFA1B0-7DAA-4701-9CE0-6F7ABC97F49F); 2022-01-20 Department of Health, Disability and Ageing (D3965278-F074-4E97-8D07-94FC4418EAD7); 2022-10-25 Department of Industry, Science and Resources (5CC49E39-2FC4-4212-BD63-9CD8B4B8D56B).
Tenders with no signal (misses): [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:79b3ee80-5df7-432b-bf4c-7bf8a9c10352](https://www.tenders.gov.au/Atm/Show/79b3ee80-5df7-432b-bf4c-7bf8a9c10352) 2026-11-26; [austender:a25a3a45-eadd-4544-bebb-7a5cfb3b9275](https://www.tenders.gov.au/Atm/Show/a25a3a45-eadd-4544-bebb-7a5cfb3b9275) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.
