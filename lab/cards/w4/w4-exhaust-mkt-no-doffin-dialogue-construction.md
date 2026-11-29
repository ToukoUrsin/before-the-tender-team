# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (construction only)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 468 in the file, 351 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 131 of 351 (95% interval 32% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.4% (organisation level; after the signal: 37%; n=351) |
| Baseline 2: matched organisations without the signal | 1.2% (218 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.91 (95% interval 2.76 to 5.54) |
| Lift over matched organisations | 26.84 (95% interval 11.03 to 65.32) |
| Lead time (signal to tender) | median 99.0 days; middle half 56.5 to 165.0; 92% at least 30 days ahead (n=131) |
| Real tenders in scope | 46338; caught 296 (0.6%); missed 46042 |
| Of those in Viran's dataset | 626 in scope, 7 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 405 | 29% (117) | 0.4% (208 of 46338) | 5.01 |
| balanced | 365 | 351 | 37% (131) | 0.6% (296 of 46338) | 3.91 |
| wide | 540 | 306 | 44% (134) | 0.8% (375 of 46338) | 4.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 351 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 32% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.91 (95% interval 2.76 to 5.54) over a baseline of 9.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.84 (95% interval 11.03 to 65.32) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 99.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-04: before 42% (103 of 245), after 26% (28 of 106)

## Leakage
- Signals with any linked tender: 181. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-04: before 42% (103 of 245), after 26% (28 of 106). Holds.

## Organisations
- 178 organisations in the signals, 178 found as buyers in the corpus (59 exact name, 0 by name inside name, 0 by key words, 119 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-01: SYKEHUSINNKJØP HF, Invitasjon til markedsdialog: Nytt tilbygg og helikopterlandingsplass på Rikshospitalet (2022-391338). [source](https://doffin.no/notices/2022-391338)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-03-01.  
  **Happened** 2022-08-13, 165 days later: SYKEHUSINNKJØP HF, Tilbygg D2/D3 og helikopterplattform AW101 Rikshospitalet. [doffin:2022-318799](https://doffin.no/notices/2022-318799)
- **Saw** 2022-06-04: FAGNE AS, Markedsdialog (RFI) - utbygging av 66 kV (132 kV) kraftledning Ølen - Våg - Bratthammer (2022-397332). [source](https://doffin.no/notices/2022-397332)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-06-04.  
  **Happened** 2022-07-12, 38 days later: FAGNE AS, Anskaffelse av kontrakt - utbygging av 66 k (132 kV) kraftledning Ølen - Våg - Bratthammer. [doffin:2022-334613](https://doffin.no/notices/2022-334613)
- **Saw** 2022-06-16: Trondheim kommune, Markedsdialog før utlysning av rammeavtale for prosjektering av lekearealer i Trondheim kommune (2022-326646). [source](https://doffin.no/notices/2022-326646)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-06-16.  
  **Happened** 2022-09-23, 99 days later: Trondheim kommune, Rammeavtale rådgiving og prosjektering av lekearealer. [doffin:2022-926503](https://doffin.no/notices/2022-926503)
- **Saw** 2023-12-12: Trøndelag fylkeskommune, Invitasjon til leverandørkonferanse om prosjekt "Dagsturhytta Trøndelag" (2023-102125). [source](https://doffin.no/notices/2023-102125)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-12-11.  
  **Happened** 2024-09-13, 276 days later: Trøndelag fylkeskommune, Part 1 Dagsturhytta Trøndelag. [ted:551001-2024](https://ted.europa.eu/en/notice/-/detail/551001-2024)
- **Saw** 2024-05-10: Trondheim kommune, Markedsdialog - konseptvalgutredning - opprydding forurensing i Trondheim ved Killingdal/Ilsvika (2024-106883). [source](https://doffin.no/notices/2024-106883)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-05-10.  
  **Happened** 2024-07-05, 56 days later: Trondheim kommune, 99671826 - Killingdal - Konseptvalgsutredning - Redusere forurensing til Trondheimsfjorden ved Killingdal/Ilsvika. [doffin:2024-110470](https://doffin.no/notices/2024-110470)

Signals with no tender (false alarms): 2022-01-06 KYSTVERKET (2022-363391); 2023-12-19 Fredrikstad kommune (2023-102551); 2024-12-23 KYSTVERKET (2024-118630).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
