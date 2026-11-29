# PROVEN: The buyer announces its plan: a TED prior information notice, then the buyer's call for the same object

**Idea.** A buyer that publishes a prior information notice has budget and a plan, so the call follows.
**Rule.** If a buyer publishes a prior information notice, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** TED prior information and planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 74241 in the file, 55606 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 23745 of 55606 (95% interval 42% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.8% (organisation level; after the signal: 43%; n=50136) |
| Baseline 2: matched organisations without the signal | 0.4% (10512 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 4.83 (95% interval 4.69 to 4.98) |
| Lift over matched organisations | 98.99 (95% interval 87.21 to 112.35) |
| Lead time (signal to tender) | median 45.0 days; middle half 19.0 to 92.0; 66% at least 30 days ahead (n=23745) |
| Real tenders in scope | 573272; caught 44403 (7.8%); missed 528869 |
| Of those in Viran's dataset | 5602 in scope, 469 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 66411 | 39% (25737) | 6.7% (38425 of 573272) | 6.95 |
| balanced | 365 | 55606 | 43% (23745) | 7.8% (44403 of 573272) | 4.83 |
| wide | 540 | 47098 | 43% (20378) | 8.1% (46210 of 573272) | 4.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55606 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 42% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.83 (95% interval 4.69 to 4.98) over a baseline of 8.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 98.99 (95% interval 87.21 to 112.35) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 41% (16147 of 38955), after 46% (7598 of 16651)

## Leakage
- Signals with any linked tender: 31616. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2509 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 74241.

## Out of time
- cut 2025-01-28: before 41% (16147 of 38955), after 46% (7598 of 16651). Holds.

## Organisations
- 12566 organisations in the signals, 12565 found as buyers in the corpus (12565 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-17: Gmina Wrocław - Urząd Miejski Wrocławia, Prior information notice (Prior information notice without call for competition): Obsługa przystanków w zakresie wywieszania rozkładów jazdy i informacji pasażerskich. [source](https://ted.europa.eu/en/notice/-/detail/31582-2023)  
  **Predicted** If a buyer publishes a prior information notice, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2024-01-17.  
  **Happened** 2023-07-07, 171 days later: Gmina Wrocław - Urząd Miejski Wrocławia, Obsługa przystanków w zakresie wywieszania rozkładów jazdy i informacji pasażerskich. [ted:407592-2023](https://ted.europa.eu/en/notice/-/detail/407592-2023)
- **Saw** 2023-10-09: VSIA „Paula Stradiņa klīniskā universitātes slimnīca”, Prior information notice (Prior information notice without call for competition): Oftalmoloģijas ierīču piegāde. [source](https://ted.europa.eu/en/notice/-/detail/606460-2023)  
  **Predicted** If a buyer publishes a prior information notice, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2024-10-08.  
  **Happened** 2023-11-23, 45 days later: VSIA „Paula Stradiņa klīniskā universitātes slimnīca”, Oftalmoloģijas ierīču piegāde. [ted:712068-2023](https://ted.europa.eu/en/notice/-/detail/712068-2023)
- **Saw** 2025-01-28: Latvijas Investīciju un attīstības aģentūra, Prior information notice (pin-only): Foruma “Events Club Associations Forum 2025” svinīgo vakariņu organizēšana. [source](https://ted.europa.eu/en/notice/-/detail/58917-2025)  
  **Predicted** If a buyer publishes a prior information notice, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-02-03, 6 days later: Latvijas Investīciju un attīstības aģentūra, Foruma “Events Club Associations Forum 2025” svinīgo vakariņu organizēšana. [ted:73597-2025](https://ted.europa.eu/en/notice/-/detail/73597-2025)
- **Saw** 2025-06-27: Rīgas Stradiņa universitāte, Prior information notice (pin-rtl): Dažādu reaģentu un ķīmisko produktu iegāde – 9.kārta. [source](https://ted.europa.eu/en/notice/-/detail/416329-2025)  
  **Predicted** If a buyer publishes a prior information notice, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-06-27.  
  **Happened** 2025-07-16, 19 days later: Rīgas Stradiņa universitāte, Dažādu reaģentu un ķīmisko produktu iegāde – 4.kārta. [ted:462723-2025](https://ted.europa.eu/en/notice/-/detail/462723-2025)
- **Saw** 2025-09-16: HUS Group, Prior information notice (pin-only): Request for information: Radiotherapy immobilization masks. [source](https://ted.europa.eu/en/notice/-/detail/604365-2025)  
  **Predicted** If a buyer publishes a prior information notice, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-09-16.  
  **Happened** 2025-12-17, 92 days later: HUS Group, HUS 363-2025 Radiotherapy immobilization masks. [ted:839683-2025](https://ted.europa.eu/en/notice/-/detail/839683-2025)

Signals with no tender (false alarms): 2023-01-02 Azienda Provinciale per i Servizi Sanitari; 2024-01-16 Województwo Małopolskie; 2024-12-18 Office Finacial Services and Advisory.
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
