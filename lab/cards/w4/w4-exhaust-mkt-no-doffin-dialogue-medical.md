# PROVEN: Norway: market-dialogue, supplier-conference and RFI notices on Doffin, then the call for the same object (medical and lab only)

**Idea.** A Norwegian buyer that invites suppliers to a market dialogue, a supplier conference or a request for information is writing a specification; its call for the same thing follows.
**Rule.** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, advisory notices (no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 397 in the file, 309 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 160 of 309 (95% interval 46% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 52%; n=309) |
| Baseline 2: matched organisations without the signal | 0.8% (103 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 3.37 (95% interval 2.54 to 4.47) |
| Lift over matched organisations | 51.77 (95% interval 17.01 to 157.55) |
| Lead time (signal to tender) | median 115.0 days; middle half 51.2 to 182.2; 88% at least 30 days ahead (n=160) |
| Real tenders in scope | 26477; caught 1100 (4.2%); missed 25377 |
| Of those in Viran's dataset | 434 in scope, 15 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 352 | 38% (134) | 2.2% (588 of 26477) | 3.70 |
| balanced | 365 | 309 | 52% (160) | 4.2% (1100 of 26477) | 3.37 |
| wide | 540 | 268 | 56% (149) | 5.4% (1420 of 26477) | 2.87 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 309 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 46% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.37 (95% interval 2.54 to 4.47) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 51.77 (95% interval 17.01 to 157.55) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-09: before 49% (106 of 216), after 58% (54 of 93)

## Leakage
- Signals with any linked tender: 199. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (5.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-09: before 49% (106 of 216), after 58% (54 of 93). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (25 exact name, 0 by name inside name, 0 by key words, 31 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-25: Sykehusbygg HF, Markedsdialog Defibrillatorer (2022-349547). [source](https://doffin.no/notices/2022-349547)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2023-08-25.  
  **Happened** 2023-02-23, 182 days later: Sykehusbygg HF, K9580 Defibrillatorer. [doffin:2023-630476](https://doffin.no/notices/2023-630476)
- **Saw** 2023-09-18: Elverum kommune, Dialogkonferanse Medisinskteknisk utstyr (2023-352260). [source](https://doffin.no/notices/2023-352260)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2024-09-17.  
  **Happened** 2024-01-10, 114 days later: Elverum kommune, EL-23-17 Medisinskteknisk utstyr. [doffin:2024-100351](https://doffin.no/notices/2024-100351)
- **Saw** 2024-01-15: SYKEHUSINNKJØP HF, Psykiatrisenger: markedsdialog (2024-100502). [source](https://doffin.no/notices/2024-100502)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2025-01-14.  
  **Happened** 2024-09-20, 249 days later: SYKEHUSINNKJØP HF, Psykiatrisenger til Psykisk helsevern Nordbyhagen (PHN). [doffin:2024-113397](https://doffin.no/notices/2024-113397)
- **Saw** 2025-09-30: OFA IKS, Markedsdialog vedrørende rammeavtale for legemidler og multidose (2025-113951). [source](https://doffin.no/notices/2025-113951)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-09-30.  
  **Happened** 2025-10-24, 24 days later: OFA IKS, Rammeavtale for legemidler og multidose. [doffin:2025-115311](https://doffin.no/notices/2025-115311)
- **Saw** 2025-10-27: SYKEHUSINNKJØP HF, RFI: Laparoskopiske produkter til helseforetakene i Helse Nord (2025-115460). [source](https://doffin.no/notices/2025-115460)  
  **Predicted** If a Norwegian buyer publishes a market-dialogue, supplier-conference or RFI notice on Doffin, expect its call for competition whose title or description contains the two rarest words of the notice's title, on Doffin or TED within 365 days. Window closes 2026-10-27.  
  **Happened** 2025-12-15, 49 days later: SYKEHUSINNKJØP HF, Konkurranse: Laparoskopiske produkter til helseforetakene i Helse Nord. [doffin:2025-120149](https://doffin.no/notices/2025-120149)

Signals with no tender (false alarms): 2022-01-14 SYKEHUSINNKJØP HF (2022-307902); 2023-08-02 AVINOR AS (2023-301565); 2024-10-08 SYKEHUSINNKJØP HF (2024-114319).
Tenders with no signal (misses): [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118475](https://doffin.no/notices/2026-118475) 2026-11-28; [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-mkt-no-doffin-calls.jsonl (51257 tenders). Thresholds: lab/bench.py, top of file.
