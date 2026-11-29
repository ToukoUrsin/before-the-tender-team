# PROVEN: Sweden: requests for information on e-Avrop, then the buyer's call on TED for the same object (medical and lab only)

**Idea.** A Swedish buyer that publishes a request for information (RFI) on e-Avrop is preparing a call; the call above the EU threshold shows up on TED.
**Rule.** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** e-Avrop (Sweden) public RFI pages, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 267 in the file, 255 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 129 of 255 (95% interval 44% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.4% (organisation level; after the signal: 51%; n=255) |
| Baseline 2: matched organisations without the signal | 3.4% (118 control organisations) |
| Same organisations, same length of time just before the signal | 3.6% |
| Lift over random days | 5.90 (95% interval 3.89 to 8.97) |
| Lift over matched organisations | 14.23 (95% interval 7.43 to 27.25) |
| Lead time (signal to tender) | median 155.0 days; middle half 81.0 to 204.0; 95% at least 30 days ahead (n=129) |
| Real tenders in scope | 7406; caught 195 (2.6%); missed 7211 |
| Of those in Viran's dataset | 315 in scope, 22 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 267 | 28% (75) | 1.2% (90 of 7406) | 5.28 |
| balanced | 365 | 255 | 51% (129) | 2.6% (195 of 7406) | 5.90 |
| wide | 540 | 185 | 50% (93) | 3.1% (230 of 7406) | 5.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 255 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 44% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.90 (95% interval 3.89 to 8.97) over a baseline of 8.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.23 (95% interval 7.43 to 27.25) over a baseline of 3.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 155.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-13: before 46% (82 of 178), after 61% (47 of 77)

## Leakage
- Signals with any linked tender: 147. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-13: before 46% (82 of 178), after 61% (47 of 77). Holds.

## Organisations
- 36 organisations in the signals, 36 found as buyers in the corpus (35 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-25: Region Värmland, Pulsoximetrar med tillbehör (EAVROP-RFI-1905). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=1905)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2023-01-25.  
  **Happened** 2022-10-28, 276 days later: Region Värmland, Pulsoximetrar med tillbehör. [ted:593969-2022](https://ted.europa.eu/en/notice/-/detail/593969-2022)
- **Saw** 2022-09-16: Västerås stad, Drogtester (EAVROP-RFI-2133). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2133)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2023-09-16.  
  **Happened** 2022-12-06, 81 days later: Västerås stad, Drogtester. [ted:677994-2022](https://ted.europa.eu/en/notice/-/detail/677994-2022)
- **Saw** 2023-05-16: Upphandlingscenter Falun Borlänge-regionen, Läkemedelsrobotar till egenvårdsbedömda inom hemtjänst och funktionshinderomsorgen/ hos brukare kund (EAVROP-RFI-2450). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2450)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2024-05-15.  
  **Happened** 2023-06-22, 37 days later: Upphandlingscenter Falun Borlänge-regionen, Läkemedelsrobotar till egenvårdsbedömda inom hemtjänst och funktionshinderomsorgen/ hos brukare kund. [ted:372399-2023](https://ted.europa.eu/en/notice/-/detail/372399-2023)
- **Saw** 2025-08-18: Region Västernorrland, Portabla ramper (EAVROP-RFI-3484). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=3484)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2026-08-18.  
  **Happened** 2026-01-20, 155 days later: Region Västernorrland, Portabla ramper. [ted:40176-2026](https://ted.europa.eu/en/notice/-/detail/40176-2026)
- **Saw** 2025-10-30: Region Halland, Request for information (RFI) gällande dentala behandlingsenheter (EAVROP-RFI-3688). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=3688)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2026-10-30.  
  **Happened** 2026-05-22, 204 days later: REGION HALLAND, Dentala behandlingsstolar och dental inredning. [ted:353071-2026](https://ted.europa.eu/en/notice/-/detail/353071-2026)

Signals with no tender (false alarms): 2021-09-24 Karlstads kommun (EAVROP-RFI-1770); 2023-05-08 Region Värmland (EAVROP-RFI-2441); 2025-01-23 Sveriges geologiska undersökning (EAVROP-RFI-3157).
Tenders with no signal (misses): [ted:824955-2026](https://ted.europa.eu/en/notice/-/detail/824955-2026) 2026-11-27; [ted:825286-2026](https://ted.europa.eu/en/notice/-/detail/825286-2026) 2026-11-27; [ted:826349-2026](https://ted.europa.eu/en/notice/-/detail/826349-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
