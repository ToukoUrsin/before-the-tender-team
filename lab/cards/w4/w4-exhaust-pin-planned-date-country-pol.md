# PROVEN: TED prior notices with a planned date: POL

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2199 in the file, 1781 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 1354 of 1781 (95% interval 74% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 76%; n=1781) |
| Baseline 2: matched organisations without the signal | 11% (784 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 2.03 (95% interval 1.90 to 2.17) |
| Lift over matched organisations | 7.15 (95% interval 6.23 to 8.20) |
| Lead time (signal to tender) | median 42.0 days; middle half 29.0 to 78.0; 74% at least 30 days ahead (n=1354) |
| Real tenders in scope | 24734; caught 3172 (13%); missed 21562 |
| Of those in Viran's dataset | 117 in scope, 25 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1923 | 65% (1250) | 9.2% (2275 of 24734) | 2.33 |
| balanced | 90 | 1781 | 76% (1354) | 13% (3172 of 24734) | 2.03 |
| wide | 270 | 1545 | 84% (1291) | 17% (4090 of 24734) | 1.43 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1781 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 74% to 78% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.03 (95% interval 1.90 to 2.17) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.15 (95% interval 6.23 to 8.20) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-11: before 74% (924 of 1247), after 81% (430 of 534)

## Leakage
- Signals with any linked tender: 1796. Tender on or before the signal (and none after): 13. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 64 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2199.

## Out of time
- cut 2025-09-11: before 74% (924 of 1247), after 81% (430 of 534). Holds.

## Organisations
- 601 organisations in the signals, 601 found as buyers in the corpus (33 exact name, 0 by name inside name, 0 by key words, 568 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-02: Centrum Informatyki Resortu Finansów, Poland – Network equipment – Dostawa rozwiązania wirtualizacji sieci data center | planned date of the contract notice (BT-127): 2024-09-30 | notice type pin-rtl (392455-2024). [source](https://ted.europa.eu/en/notice/-/detail/392455-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-29.  
  **Happened** 2024-07-31, 29 days later: Centrum Informatyki Resortu Finansów, Dostawa rozwiązania wirtualizacji sieci data center. [ted:459049-2024](https://ted.europa.eu/en/notice/-/detail/459049-2024)
- **Saw** 2024-09-25: Lasy Państwowe Nadleśnictwo Grotniki, Poland – Forestry services – Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Grotniki w roku 2025 | planned date of the contract notice (BT-127): 2024-10-29 | notice type pin-rtl (575959-2024). [source](https://ted.europa.eu/en/notice/-/detail/575959-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-01-27.  
  **Happened** 2024-11-06, 42 days later: Lasy Państwowe Nadleśnictwo Grotniki, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Grotniki w roku 2025. [ted:675271-2024](https://ted.europa.eu/en/notice/-/detail/675271-2024)
- **Saw** 2025-01-23: Miasto Piotrków Trybunalski, Poland – Construction work for pipelines, communication and power lines, for highways, roads, airfields and railways; flatwork – Rozbudowa i budowa wybranych ulic w Piotrkowie Trybunalskim | planned date of the contract notice (BT-127): 2025-06-30 | notice type pin-rtl (48617-2025). [source](https://ted.europa.eu/en/notice/-/detail/48617-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-28.  
  **Happened** 2025-06-06, 134 days later: Miasto Piotrków Trybunalski, Rozbudowa i budowa wybranych ulic w Piotrkowie Trybunalskim. [ted:366693-2025](https://ted.europa.eu/en/notice/-/detail/366693-2025)
- **Saw** 2025-08-08: Centrum e-Zdrowia, Poland – Software package and information systems – Dostawa licencji Dynatrace lub równoważnych | planned date of the contract notice (BT-127): 2025-08-30 | notice type pin-rtl (520454-2025). [source](https://ted.europa.eu/en/notice/-/detail/520454-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-11-28.  
  **Happened** 2025-08-20, 12 days later: Centrum e-Zdrowia, Dostawa oprogramowania do komunikacji audio-wideo. [ted:544259-2025](https://ted.europa.eu/en/notice/-/detail/544259-2025)
- **Saw** 2026-01-13: Skarb Państwa - 2. Wojskowy Oddział Gospodarczy, Poland – Tailoring services – USŁUGA USZYCIA UMUNDUROWANIA GALOWEGO ORAZ KOSZUL DLA ŻOŁNIERZY | planned date of the contract notice (BT-127): 2026-03-26 | notice type pin-only (19623-2026). [source](https://ted.europa.eu/en/notice/-/detail/19623-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-06-24.  
  **Happened** 2026-04-01, 78 days later: Skarb Państwa - 2. Wojskowy Oddział Gospodarczy, USŁUGA USZYCIA UMUNDUROWANIA GALOWEGO ORAZ KOSZUL DLA ŻOŁNIERZY. [ted:224569-2026](https://ted.europa.eu/en/notice/-/detail/224569-2026)

Signals with no tender (false alarms): 2023-11-17 Powiat Kartuski (700323-2023); 2024-06-24 Południowy Koncern Węglowy S.A. (373175-2024); 2025-05-02 Gmina Środa Śląska (281492-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824742-2026](https://ted.europa.eu/en/notice/-/detail/824742-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
