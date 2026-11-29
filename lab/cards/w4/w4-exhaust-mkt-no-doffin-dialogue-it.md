# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (it only)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 829 in the file, 586 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 177 of 586 (95% interval 27% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 30%; n=586) |
| Baseline 2: matched organisations without the signal | 2.6% (319 control organisations) |
| Same organisations, same length of time just before the signal | 7.1% |
| Lift over random days | 4.22 (95% interval 3.08 to 5.80) |
| Lift over matched organisations | 11.31 (95% interval 6.84 to 18.70) |
| Lead time (signal to tender) | median 116.0 days; middle half 63.0 to 189.0; 93% at least 30 days ahead (n=177) |
| Real tenders in scope | 55992; caught 417 (0.7%); missed 55575 |
| Of those in Viran's dataset | 823 in scope, 14 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 712 | 22% (156) | 0.4% (254 of 55992) | 4.44 |
| balanced | 365 | 586 | 30% (177) | 0.7% (417 of 55992) | 4.22 |
| wide | 540 | 503 | 33% (166) | 0.9% (506 of 55992) | 3.79 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 586 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 27% to 34% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.22 (95% interval 3.08 to 5.80) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.31 (95% interval 6.84 to 18.70) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 116.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-23: before 26% (108 of 410), after 39% (69 of 176)

## Leakage
- Signals with any linked tender: 250. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-23: before 26% (108 of 410), after 39% (69 of 176). Holds.

## Organisations
- 270 organisations in the signals, 270 found as buyers in the corpus (97 exact name, 0 by name inside name, 0 by key words, 173 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-24: DRAMMEN KOMMUNE, Invitasjon til markedsdialog vedrørende EPJ løsning for smittevern (2023-682476). [source](https://doffin.no/notices/2023-682476)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-03-23.  
  **Happened** 2023-09-29, 189 days later: DRAMMEN KOMMUNE, Anskaffelse av EPJ for smittevern. [doffin:2023-367040](https://doffin.no/notices/2023-367040)
- **Saw** 2024-07-05: Strand Kommune, RFI - Anskaffelse av backup-tjenester for RITS (2024-110409). [source](https://doffin.no/notices/2024-110409)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-07-05.  
  **Happened** 2024-10-29, 116 days later: Strand Kommune, BaaS at RITS. [ted:658442-2024](https://ted.europa.eu/en/notice/-/detail/658442-2024)
- **Saw** 2025-01-21: STATENS PENSJONSKASSE FORVALTNINGSBEDRIFT, RFI (markedsundersøkelse) - Styringssystem for sikkerhet (ISMS) (2025-100845). [source](https://doffin.no/notices/2025-100845)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-01-21.  
  **Happened** 2025-03-25, 63 days later: STATENS PENSJONSKASSE FORVALTNINGSBEDRIFT, Styringssystem for informasjonssikkerhet (ISMS). [doffin:2025-104661](https://doffin.no/notices/2025-104661)
- **Saw** 2025-02-17: Asker kommune, Invitasjon til markedsdialog om et KGV/KAV verktøy (2025-102246). [source](https://doffin.no/notices/2025-102246)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-02-17.  
  **Happened** 2025-11-25, 281 days later: Asker kommune, Verktøy for klimagassberegninger. [doffin:2025-117986](https://doffin.no/notices/2025-117986)
- **Saw** 2025-10-27: DRAMMEN KOMMUNE, Invitasjon til markedsdialog vedrørende ny ERP Løsning i Drammen kommune (2025-115432). [source](https://doffin.no/notices/2025-115432)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-10-27.  
  **Happened** 2025-12-04, 38 days later: DRAMMEN KOMMUNE, Løsning for samhandling og pasientflyt ved bruk av digitale tavler for Drammen kommune. [doffin:2025-119046](https://doffin.no/notices/2025-119046)

Signals with no tender (false alarms): 2022-01-12 Fredrikstad kommune (2022-367609); 2023-06-23 Miljødirektoratet (2023-660978); 2024-11-02 Ruter As (2024-115648).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
