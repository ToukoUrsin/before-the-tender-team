# PROVEN: Netherlands: market consultations on TenderNed, then the contract notice for the same object (medical and lab only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 304 in the file, 208 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 40 of 208 (95% interval 14% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.9% (organisation level; after the signal: 19%; n=208) |
| Baseline 2: matched organisations without the signal | 3.8% (182 control organisations) |
| Same organisations, same length of time just before the signal | 3.8% |
| Lift over random days | 3.76 (95% interval 1.97 to 7.15) |
| Lift over matched organisations | 4.88 (95% interval 2.37 to 10.04) |
| Lead time (signal to tender) | median 172.0 days; middle half 105.5 to 266.2; 92% at least 30 days ahead (n=40) |
| Real tenders in scope | 16857; caught 109 (0.7%); missed 16748 |
| Of those in Viran's dataset | 112 in scope, 12 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 256 | 11% (28) | 0.3% (50 of 16857) | 2.98 |
| balanced | 365 | 208 | 19% (40) | 0.7% (109 of 16857) | 3.76 |
| wide | 540 | 178 | 20% (36) | 0.8% (130 of 16857) | 2.65 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 208 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 14% to 25% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.76 (95% interval 1.97 to 7.15) over a baseline of 4.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.88 (95% interval 2.37 to 10.04) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 172.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-19: before 16% (23 of 145), after 27% (17 of 63)

## Leakage
- Signals with any linked tender: 76. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-19: before 16% (23 of 145), after 27% (17 of 63). Holds.

## Organisations
- 73 organisations in the signals, 73 found as buyers in the corpus (73 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-01: Leids Universitair Medisch Centrum (LUMC), Market consultation Transmission Electron Microscope | CPV 38511200 (TN-437119). [source](https://www.tenderned.nl/aankondigingen/overzicht/315427)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2024-10-31.  
  **Happened** 2024-02-13, 104 days later: Leids Universitair Medisch Centrum (LUMC), Transmission Electron Microscope. [ted:91858-2024](https://ted.europa.eu/en/notice/-/detail/91858-2024)
- **Saw** 2024-02-20: Erasmus MC, Mobiele Röntgenapparatuur | CPV 33111000 (TN-453387). [source](https://www.tenderned.nl/aankondigingen/overzicht/326771)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2025-02-19.  
  **Happened** 2024-12-23, 307 days later: Erasmus MC, Mobiele Röntgenapparatuur voor gebruik op zaal. [ted:787397-2024](https://ted.europa.eu/en/notice/-/detail/787397-2024)
- **Saw** 2024-03-25: Erasmus MC, Marktconsultatie Vermalers voor sanitaire pulp disposables | CPV 33191000 (TN-458544). [source](https://www.tenderned.nl/aankondigingen/overzicht/330412)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2025-03-25.  
  **Happened** 2024-05-03, 39 days later: Erasmus MC, Europese aanbesteding Vermalers voor sanitaire pulp disposables. [ted:263168-2024](https://ted.europa.eu/en/notice/-/detail/263168-2024)
- **Saw** 2025-04-18: Leids Universitair Medisch Centrum (LUMC), TAVI (percutane hartkleppen) | CPV 33182220 (TN-522914). [source](https://www.tenderned.nl/aankondigingen/overzicht/375630)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2026-04-18.  
  **Happened** 2025-10-06, 171 days later: Leids Universitair Medisch Centrum (LUMC), Percutane hartkleppen (TAVI). [ted:653004-2025](https://ted.europa.eu/en/notice/-/detail/653004-2025)
- **Saw** 2025-10-02: Academisch Ziekenhuis Maastricht, Marktconsultatie levering van AED's & Defibrillatoren | CPV 33182000 33182100 (TN-544400). [source](https://www.tenderned.nl/aankondigingen/overzicht/395271)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2026-10-02.  
  **Happened** 2026-06-24, 265 days later: Academisch Ziekenhuis Maastricht, EA Defibrillatoren. [v:tenderned:NL:430348](https://www.tenderned.nl/aankondigingen/overzicht/430348) (in Viran's dataset)

Signals with no tender (false alarms): 2021-01-26 Erasmus MC (TN-298338); 2023-04-15 Erasmus MC (TN-407691); 2024-09-19 Naturalis Biodiversity Center (TN-486794).
Tenders with no signal (misses): [tenderned:451238](https://www.tenderned.nl/aankondigingen/overzicht/451238) 2026-11-28; [ted:825022-2026](https://ted.europa.eu/en/notice/-/detail/825022-2026) 2026-11-27; [ted:826737-2026](https://ted.europa.eu/en/notice/-/detail/826737-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-nl-tenderned-all-calls.jsonl (44890 tenders). Thresholds: lab/bench.py, top of file.
