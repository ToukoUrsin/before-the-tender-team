# PARTIAL: Czechia: EIA documentation put on public display (dokumentace) by a public buyer, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA documentation put on public display (dokumentace)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech body that buys through TED has the step 'EIA documentation put on public display (dokumentace)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 8.3% to 21% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.59 (95% interval 0.73 to 3.48) over a baseline of 8.9%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 159 in the file, 112 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 15 of 112 (95% interval 8.3% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.9% (organisation level; after the signal: 15%; n=96) |
| Baseline 2: matched organisations without the signal | 0% (107 control organisations) |
| Same organisations, same length of time just before the signal | 7.7% |
| Lift over random days | 1.59 (95% interval 0.73 to 3.48) |
| Lift over matched organisations | 31.00 (95% interval 1.88 to 511.89) |
| Lead time (signal to tender) | median 581.0 days; middle half 247.0 to 623.0; 100% at least 30 days ahead (n=15) |
| Real tenders in scope | 6850; caught 58 (0.9%); missed 6792 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 132 | 3.8% (5) | 0.4% (27 of 6850) | 0.62 |
| balanced | 730 | 112 | 13% (15) | 0.9% (58 of 6850) | 1.59 |
| wide | 1095 | 82 | 13% (11) | 1.2% (82 of 6850) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 112 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.3% to 21% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.59 (95% interval 0.73 to 3.48) over a baseline of 8.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.88 to 511.89) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 581.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-07: before 10% (8 of 78), after 21% (7 of 34)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-07: before 10% (8 of 78), after 21% (7 of 34). Holds.

## Organisations
- 65 organisations in the signals, 65 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 55 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-07: Správa železnic, státní organizace, Optimalizace a elektrizace trati Ostrava-Kunčice - Frýdek-Místek (MSK2254). [source](https://portal.cenia.cz/eiasea/detail/EIA_MSK2254?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA documentation put on public display (dokumentace)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-06-06.  
  **Happened** 2024-02-28, 631 days later: Správa železnic, státní organizace, Optimalizace a elektrizace trati Ostrava-Kunčice - Frýdek-Místek. [ted:122811-2024](https://ted.europa.eu/en/notice/-/detail/122811-2024)
- **Saw** 2023-10-19: C-Energy Planá s.r.o., EVO Planá - Energie z odpadu Táborska (OV2080). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV2080?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA documentation put on public display (dokumentace)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2025-10-18.  
  **Happened** 2024-06-18, 243 days later: C-energy s.r.o., EVO Planá - Energie z odpadu Táborska. [ted:360546-2024](https://ted.europa.eu/en/notice/-/detail/360546-2024)
- **Saw** 2024-05-03: Správa železnic, státní organizace, RS 1 VRT Prosenice – Ostrava-Svinov (MZP526). [source](https://portal.cenia.cz/eiasea/detail/EIA_MZP526?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA documentation put on public display (dokumentace)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-05-03.  
  **Happened** 2024-10-02, 152 days later: Správa železnic, státní organizace, „RS 1 VRT Prosenice – Ostrava-Svinov, I. část, Prosenice – Hranice na Moravě“; 
Předběžný archeologický výzkum. [ted:591077-2024](https://ted.europa.eu/en/notice/-/detail/591077-2024)
- **Saw** 2024-11-13: TTS energo s.r.o., Výstavba multipalivového kotle EU II (VYS1268). [source](https://portal.cenia.cz/eiasea/detail/EIA_VYS1268?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA documentation put on public display (dokumentace)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-11-13.  
  **Happened** 2026-07-28, 622 days later: TTS energo s.r.o., Výstavba multipalivového kotle EU II. [ted:519626-2026](https://ted.europa.eu/en/notice/-/detail/519626-2026)
- **Saw** 2024-11-25: Ředitelství silnic a dálnic s. p., D1 Kývalka - Holubice (OV7226). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV7226?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA documentation put on public display (dokumentace)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-11-25.  
  **Happened** 2026-06-29, 581 days later: Ředitelství silnic a dálnic s. p., Rozšíření D1 v úseku Kývalka - Holubice - Prediktivní archeologický průzkum. [ted:443417-2026](https://ted.europa.eu/en/notice/-/detail/443417-2026)

Signals with no tender (false alarms): 2022-01-21 Ředitelství silnic a dálnic s. p. (HKK1014); 2023-05-05 OKD, a.s. (MZP516); 2022-11-10 Liberty Ostrava a.s. (OV9226).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825072-2026](https://ted.europa.eu/en/notice/-/detail/825072-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
