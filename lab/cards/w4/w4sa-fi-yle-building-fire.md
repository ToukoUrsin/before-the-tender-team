# PARTIAL: Finland: Yle reports a fire or collapse in a named public building

**Idea.** After a fire or collapse in a named public building, its owner tenders repair, demolition or replacement.
**Rule.** If Yle reports a fire or collapse in a named public building, expect a call from its owner for temporary premises, repair, demolition or rebuilding that names the building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle (Finnish public broadcaster) article search API, all articles 2017 to 28 Nov 2026 matching 35 failure words

**Verdict: PARTIAL.** fails: hit rate (7.1%, 95% interval 2.5% to 19% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.89 (95% interval 0.23 to 3.55) over a baseline of 8.1%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 7.00 (95% interval 0.37 to 131.48) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 51 in the file, 42 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.1%: 3 of 42 (95% interval 2.5% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.1% (organisation level; after the signal: 7.1%; n=42) |
| Baseline 2: matched organisations without the signal | 0% (67 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 0.89 (95% interval 0.23 to 3.55) |
| Lift over matched organisations | 7.00 (95% interval 0.37 to 131.48) |
| Lead time (signal to tender) | median 77.0 days; middle half 39.5 to 186.0; 67% at least 30 days ahead (n=3) |
| Real tenders in scope | 7165; caught 20 (0.3%); missed 7145 |
| Of those in Viran's dataset | 116 in scope, 1 caught |

## What to tune: how long we wait for the building's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 49 | 6.1% (3) | 0.1% (6 of 7165) | 0.93 |
| balanced | 365 | 42 | 7.1% (3) | 0.3% (20 of 7165) | 0.89 |
| wide | 730 | 30 | 17% (5) | 0.5% (39 of 7165) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 42 scoreable signals (need 30)
- FAIL **hit rate**: 7.1%, 95% interval 2.5% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.89 (95% interval 0.23 to 3.55) over a baseline of 8.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 7.00 (95% interval 0.37 to 131.48) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-15: before 6.9% (2 of 29), after 7.7% (1 of 13)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (33%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-15: before 6.9% (2 of 29), after 7.7% (1 of 13). Holds.

## Organisations
- 37 organisations in the signals, 37 found as buyers in the corpus (37 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-14: Saarijärven kaupunki, Saarijärven paloaseman (Saarijärvi): Saarijärven paloaseman väistötiloissa syttyi viime yönä tulipalo – aluepalomestarin mukaan kontit kärsivät niin pahoin, että ne pitää uusia. [source](https://yle.fi/a/3-12622699)  
  **Predicted** If Yle reports a fire or collapse in a named public building, expect a call from its owner for temporary premises, repair, demolition or rebuilding that names the building within 365 days. Window closes 2023-09-14.  
  **Happened** 2023-07-06, 295 days later: Saarijärven kaupunki, Saarijärven keskustan paloaseman väistötilat. [hilma:2023-132778](https://www.hankintailmoitukset.fi/fi/public/procurement/90748/notice/132778/overview)
- **Saw** 2023-01-09: Äänekosken kaupunki, Koulunmäen yhtenäiskoululla (Äänekoski): Äänekosken yhtenäiskoulun tulipalo sammutettu – puutyökurssilaisilta karkasi kipinä purukonttiin. [source](https://yle.fi/a/74-20012033)  
  **Predicted** If Yle reports a fire or collapse in a named public building, expect a call from its owner for temporary premises, repair, demolition or rebuilding that names the building within 365 days. Window closes 2024-01-09.  
  **Happened** 2023-01-11, 2 days later: Äänekosken kaupunki, Teknologiakeskuksen muutostyöt yläkoulun väistötiloiksi. [hilma:first-OLD-117159](https://www.hankintailmoitukset.fi/fi/public/procurement/80728/notice/117159/overview)
- **Saw** 2025-08-10: Hollolan kunta, Kankaan koulun (Hollola): Hollolan kunnanjohtaja: ”Tunnelma on todella apea ja järkyttynyt” – oppilaat siirretään lakkautettuun kouluun. [source](https://yle.fi/a/74-20176689)  
  **Predicted** If Yle reports a fire or collapse in a named public building, expect a call from its owner for temporary premises, repair, demolition or rebuilding that names the building within 365 days. Window closes 2026-08-10.  
  **Happened** 2025-10-26, 77 days later: Hollolan Tilapalvelu Oy, Kankaan koulun uudisrakennus, SR-urakka. [v:hilma:FI:32690_20251026](https://www.hankintailmoitukset.fi/fi/public/procedure/21858/enotice/32690/) (in Viran's dataset)

Signals with no tender (false alarms): 2021-01-28 Turun kaupunki; 2023-06-12 Kangasalan kaupunki; 2024-10-15 Outokummun kaupunki.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27; [ted:827321-2026](https://ted.europa.eu/en/notice/-/detail/827321-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/infra-failures.md; card infra-failures-fi-buildings", "n_signals": 11, "hit_rate": 0.91, "median_lead_days": 189, "baseline": 0.48, "verdict": "PARTIAL", "text": "first pass: 10 of 11 already-matched notices, lift 1.82, n too small, no forward rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
