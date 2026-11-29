# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (titles with a dialogue or conference word (not RFI only))

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1894 in the file, 1374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 558 of 1374 (95% interval 38% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.9% (organisation level; after the signal: 41%; n=1374) |
| Baseline 2: matched organisations without the signal | 1.2% (360 control organisations) |
| Same organisations, same length of time just before the signal | 9.5% |
| Lift over random days | 4.09 (95% interval 3.44 to 4.85) |
| Lift over matched organisations | 33.05 (95% interval 20.49 to 53.31) |
| Lead time (signal to tender) | median 112.0 days; middle half 61.2 to 176.8; 92% at least 30 days ahead (n=558) |
| Real tenders in scope | 60983; caught 1908 (3.1%); missed 59075 |
| Of those in Viran's dataset | 869 in scope, 52 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1625 | 30% (486) | 1.9% (1156 of 60983) | 4.22 |
| balanced | 365 | 1374 | 41% (558) | 3.1% (1908 of 60983) | 4.09 |
| wide | 540 | 1202 | 44% (534) | 3.9% (2366 of 60983) | 3.84 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1374 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 38% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.09 (95% interval 3.44 to 4.85) over a baseline of 9.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 33.05 (95% interval 20.49 to 53.31) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 112.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-17: before 39% (380 of 963), after 43% (178 of 411)

## Leakage
- Signals with any linked tender: 750. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-17: before 39% (380 of 963), after 43% (178 of 411). Holds.

## Organisations
- 395 organisations in the signals, 395 found as buyers in the corpus (136 exact name, 1 by name inside name, 0 by key words, 258 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-02: DRAMMEN KOMMUNE, Markedsdialog - renholdsartikler, plast-, tørkepapir- og emballasjeprodukter (2023-666182). [source](https://doffin.no/notices/2023-666182)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-02-02.  
  **Happened** 2023-03-10, 36 days later: DRAMMEN KOMMUNE, Renholds-, plast-, tørkepapir-, catering- og emballasjeprodukter. [doffin:2023-692316](https://doffin.no/notices/2023-692316)
- **Saw** 2024-02-14: Universitetet i Oslo, Markedsdialog (RFI) - Leilighetshotell i Oslo (2024-102049). [source](https://doffin.no/notices/2024-102049)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-02-13.  
  **Happened** 2024-11-06, 266 days later: Universitetet i Oslo, Overnatting leilighetshotell - Rammeavtale. [doffin:2024-115798](https://doffin.no/notices/2024-115798)
- **Saw** 2024-02-19: Trondheim kommune, Vektertjenester - Markedsdialog (2024-102323). [source](https://doffin.no/notices/2024-102323)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-02-18.  
  **Happened** 2024-06-10, 112 days later: Trondheim kommune, Rammeavtale kjøp av vektertjenester. [doffin:2024-108636](https://doffin.no/notices/2024-108636)
- **Saw** 2024-08-26: STATSBYGG, RFI - Markedsdialog - 1105601 UiO Livsvitenskap brukerutstyr K935 Optisk mikroskop (2024-112090). [source](https://doffin.no/notices/2024-112090)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-08-26.  
  **Happened** 2025-02-18, 176 days later: STATSBYGG, 1105601 UiO Livsvitenskap brukerutstyr K935 Optisk mikroskopi. [doffin:2025-102370](https://doffin.no/notices/2025-102370)
- **Saw** 2025-04-04: Bærum kommune, Markedsdialog for rammeavtale for kjøp og vedlikehold av basis programvarelisenser med tilhørende tjenester (2025-105401). [source](https://doffin.no/notices/2025-105401)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-04-04.  
  **Happened** 2025-06-04, 61 days later: Bærum kommune, Kvalifiseringsfase - Rammeavtale for basis programvarelisenser og programvarevedlikehold med tilhørende tjenester. [doffin:2025-108777](https://doffin.no/notices/2025-108777)

Signals with no tender (false alarms): 2022-01-05 Statens innkjøpssenter v/DFØ (2022-356226); 2023-09-18 Fredrikstad kommune (2023-355292); 2024-11-01 Anskaffelser i Akershus, Buskerud og Østfold KO (2024-115625).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
