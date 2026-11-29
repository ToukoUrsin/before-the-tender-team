# PROVEN: Norway: advisory notices on Doffin not sent to TED, same object (it)

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 395 in the file, 280 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 66 of 280 (95% interval 19% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.1% (organisation level; after the signal: 24%; n=279) |
| Baseline 2: matched organisations without the signal | 1.8% (250 control organisations) |
| Same organisations, same length of time just before the signal | 4.3% |
| Lift over random days | 7.15 (95% interval 3.67 to 13.92) |
| Lift over matched organisations | 12.09 (95% interval 5.15 to 28.39) |
| Lead time (signal to tender) | median 88.0 days; middle half 48.0 to 152.0; 94% at least 30 days ahead (n=66) |
| Real tenders in scope | 41245; caught 127 (0.3%); missed 41118 |
| Of those in Viran's dataset | 676 in scope, 10 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 341 | 18% (60) | 0.2% (85 of 41245) | 6.27 |
| balanced | 365 | 280 | 24% (66) | 0.3% (127 of 41245) | 7.15 |
| wide | 540 | 235 | 24% (56) | 0.4% (145 of 41245) | 6.93 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 280 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 19% to 29% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.15 (95% interval 3.67 to 13.92) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.09 (95% interval 5.15 to 28.39) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 22% (43 of 197), after 28% (23 of 83)

## Leakage
- Signals with any linked tender: 87. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-28: before 22% (43 of 197), after 28% (23 of 83). Holds.

## Organisations
- 184 organisations in the signals, 183 found as buyers in the corpus (61 exact name, 1 by name inside name, 0 by key words, 121 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-01: INNLANDET FYLKESKOMMUNE, RFI for fremtidig anskaffelse av Prøveverktøy (2024-106341). [source](https://doffin.no/notices/2024-106341)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-05-01.  
  **Happened** 2024-12-24, 237 days later: INNLANDET FYLKESKOMMUNE, Prøveverktøy - Kvalifisering. [doffin:2024-118689](https://doffin.no/notices/2024-118689)
- **Saw** 2024-05-17: IKT Agder IKS, Fagsystem PPT (2024-107322). [source](https://doffin.no/notices/2024-107322)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-05-17.  
  **Happened** 2024-06-21, 35 days later: IKT Agder IKS, Fagsystem Barnevern. [doffin:2024-109441](https://doffin.no/notices/2024-109441)
- **Saw** 2024-12-21: Høgskolen i Østfold, Markedsdialog - HRM System (2024-118542). [source](https://doffin.no/notices/2024-118542)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-12-21.  
  **Happened** 2025-05-19, 149 days later: Høgskolen i Østfold, Procurement of an HRM system. [ted:322096-2025](https://ted.europa.eu/en/notice/-/detail/322096-2025)
- **Saw** 2025-05-20: Troms fylkeskommune, Konsulent til ERP-anskaffelse (RFI) (2025-107819). [source](https://doffin.no/notices/2025-107819)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-05-20.  
  **Happened** 2025-08-15, 87 days later: Troms fylkeskommune, Konsulent - anskaffelse av ERP-system. [doffin:2025-111758](https://doffin.no/notices/2025-111758)
- **Saw** 2025-06-24: Statsforvalterens fellestjenester, Anskaffelse av påmeldingssystem (2025-109734). [source](https://doffin.no/notices/2025-109734)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-06-24.  
  **Happened** 2025-08-11, 48 days later: Statsforvalterens fellestjenester, Anskaffelse av påmeldingssystem. [v:doffin:NO:2025-111623](https://doffin.no/en/Notice/Details/2025-111623) (in Viran's dataset)

Signals with no tender (false alarms): 2023-01-02 Kristiansund kommune (2023-611031); 2024-01-27 Oslo kommune v/ Utviklings- og kompetanseetaten (2024-101128); 2024-11-13 Kristiansund kommune (2024-116225).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
