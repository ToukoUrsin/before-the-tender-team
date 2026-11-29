# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (notices not sent to TED)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 625 in the file, 358 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 119 of 358 (95% interval 29% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.8% (organisation level; after the signal: 33%; n=358) |
| Baseline 2: matched organisations without the signal | 1.1% (255 control organisations) |
| Same organisations, same length of time just before the signal | 6.7% |
| Lift over random days | 6.75 (95% interval 4.19 to 10.88) |
| Lift over matched organisations | 27.79 (95% interval 10.74 to 71.92) |
| Lead time (signal to tender) | median 93.0 days; middle half 66.5 to 161.0; 96% at least 30 days ahead (n=119) |
| Real tenders in scope | 49016; caught 249 (0.5%); missed 48767 |
| Of those in Viran's dataset | 730 in scope, 5 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 473 | 25% (117) | 0.3% (161 of 49016) | 7.67 |
| balanced | 365 | 358 | 33% (119) | 0.5% (249 of 49016) | 6.75 |
| wide | 540 | 280 | 39% (108) | 0.6% (277 of 49016) | 5.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 358 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 29% to 38% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.75 (95% interval 4.19 to 10.88) over a baseline of 4.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.79 (95% interval 10.74 to 71.92) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-11: before 36% (89 of 250), after 28% (30 of 108)

## Leakage
- Signals with any linked tender: 182. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-11: before 36% (89 of 250), after 28% (30 of 108). Holds.

## Organisations
- 190 organisations in the signals, 189 found as buyers in the corpus (76 exact name, 0 by name inside name, 0 by key words, 113 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-01: INNLANDET FYLKESKOMMUNE, RFI for fremtidig anskaffelse av Prøveverktøy (2024-106341). [source](https://doffin.no/notices/2024-106341)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-05-01.  
  **Happened** 2024-12-24, 237 days later: INNLANDET FYLKESKOMMUNE, Prøveverktøy - Kvalifisering. [doffin:2024-118689](https://doffin.no/notices/2024-118689)
- **Saw** 2024-12-19: UNIVERSITETET I BERGEN, ANSK-24-0444 Markedsundersøkelse (RFI) skadedyrkontroll (2024-118313). [source](https://doffin.no/notices/2024-118313)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-12-19.  
  **Happened** 2025-02-22, 65 days later: UNIVERSITETET I BERGEN, ANSK-25-0491 Løpende tjenestekontrakt skadedyrkontroll. [doffin:2025-102681](https://doffin.no/notices/2025-102681)
- **Saw** 2025-03-05: Politiets fellestjenester, Bedriftshelsetjenester - RFI - Markedsundersøkelse (2025-103369). [source](https://doffin.no/notices/2025-103369)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-03-05.  
  **Happened** 2025-04-15, 41 days later: Politiets fellestjenester, Bedriftshelsetjenester. [doffin:2025-106076](https://doffin.no/notices/2025-106076)
- **Saw** 2025-03-13: Færder kommune, Markedsdialog dykkertjenester (2025-103852). [source](https://doffin.no/notices/2025-103852)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-03-13.  
  **Happened** 2025-08-20, 160 days later: Færder kommune, Dykkertjenester VA - Færder kommune. [doffin:2025-111973](https://doffin.no/notices/2025-111973)
- **Saw** 2025-06-07: Norsk Helsenett SF, Markedsundersøkelse (RFI) i forbindelse med forestående anskaffelse av bedriftshelsetjenester - Norsk helsenett SF (2025-108959). [source](https://doffin.no/notices/2025-108959)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-06-07.  
  **Happened** 2025-09-08, 93 days later: Norsk Helsenett SF, Felles rammeavtale om bedriftshelsetjenester for Norsk helsenett SF og helseforvaltningen. [doffin:2025-112826](https://doffin.no/notices/2025-112826)

Signals with no tender (false alarms): 2022-03-08 Felles innkjøpskontor for Nord-Gudbrandsdalen (2022-349251); 2024-08-22 Fredrikstad kommune (2024-111928); 2025-04-05 Rana Kommune (2025-105435).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
