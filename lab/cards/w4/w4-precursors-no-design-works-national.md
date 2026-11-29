# PARTIAL: Norway: a design contract on TED names a project, then the works tender on TED or in the national list

**Idea.** Same rule as the TED design-to-works signal, with the works notices of the national portal Doffin (doffin.no), from 2023-01-02 added as tenders, because most works lots stay below the EU threshold.
**Rule.** If a Norwegian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study services; design contests) of Norwegian buyers

**Verdict: PARTIAL.** fails: hit rate (8.1%, 95% interval 4.0% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (lift 6.82 (95% interval 0.94 to 49.34) over a baseline of 0.7%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (22% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 248 in the file, 87 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.1%: 7 of 87 (95% interval 4.0% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0.7% (176 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 6.82 (95% interval 0.94 to 49.34) |
| Lead time (signal to tender) | median 211.0 days; middle half 153.5 to 351.5; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 9698; caught 24 (0.2%); missed 9674 |
| Of those in Viran's dataset | 126 in scope, 1 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 39 | 10% (4) | 0.1% (13 of 9698) | n/a |
| balanced | 0.67 | 87 | 8.1% (7) | 0.2% (24 of 9698) | n/a |
| wide | 0.34 | 121 | 13% (16) | 0.7% (64 of 9698) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 87 scoreable signals (need 30)
- FAIL **hit rate**: 8.1%, 95% interval 4.0% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: lift 6.82 (95% interval 0.94 to 49.34) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 22% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 211.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-11: before 8.2% (5 of 61), after 7.7% (2 of 26)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 9. Share not ahead: 22%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 245.

## Out of time
- cut 2024-04-11: before 8.2% (5 of 61), after 7.7% (2 of 26). Holds.

## Organisations
- 123 organisations in the signals, 123 found as buyers in the corpus (123 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-14: Bergen kommune - Bymiljøetaten, BME EEA 2023-12 Pilot development of new market stalls. [source](https://ted.europa.eu/en/notice/-/detail/352642-2023)  
  **Predicted** If a Norwegian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-06-13.  
  **Happened** 2023-08-28, 75 days later: Bergen kommune - Bymiljøetaten, BME EEA 2023-14 Pilot development of new market stalls - New call for tenders. [ted:519254-2023](https://ted.europa.eu/en/notice/-/detail/519254-2023)
- **Saw** 2023-10-06: Bergen kommune - Etat for utbygging, K0241 EFU-10659 The Hanseatic Museum - procurement of an exhibition supplier. [source](https://ted.europa.eu/en/notice/-/detail/600503-2023)  
  **Predicted** If a Norwegian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-10-05.  
  **Happened** 2024-11-18, 409 days later: Bergen kommune - Etat for utbygging, K0241 EFU-10930 The Hanseatic Museum exhibition project - procurement of preservation of objects. [ted:702175-2024](https://ted.europa.eu/en/notice/-/detail/702175-2024)
- **Saw** 2023-12-21: Alta kommune, K045 - Rådgivergruppe Saga skole - Utvidelse. [source](https://doffin.no/en/Notice/Details/2023-102957)  
  **Predicted** If a Norwegian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-12-20.  
  **Happened** 2024-10-10, 294 days later: Alta kommune, Totalentreprise Saga skole (Ny utlysning). [v:doffin:NO:2024-114544](https://doffin.no/en/Notice/Details/2024-114544) (in Viran's dataset)
- **Saw** 2024-04-29: Bærum kommune, HASLUM KREMATORIUM transformation and upgrading of the building and gravferdsritet. [source](https://ted.europa.eu/en/notice/-/detail/254004-2024)  
  **Predicted** If a Norwegian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2026-04-29.  
  **Happened** 2024-11-26, 211 days later: Bærum kommune, 1001016 - New cremation furnace - Haslum Creamatorium. [ted:719554-2024](https://ted.europa.eu/en/notice/-/detail/719554-2024)
- **Saw** 2024-07-11: Bergen kommune, K0241 EFU-10659 The Hanseatic Museum , procurement of an in-place supplier. [source](https://ted.europa.eu/en/notice/-/detail/415633-2024)  
  **Predicted** If a Norwegian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2026-07-11.  
  **Happened** 2024-11-18, 130 days later: Bergen kommune - Etat for utbygging, K0241 EFU-10930 The Hanseatic Museum exhibition project - procurement of preservation of objects. [ted:702175-2024](https://ted.europa.eu/en/notice/-/detail/702175-2024)

Signals with no tender (false alarms): 2023-01-31 KRISTIANSAND KOMMUNE; 2023-07-03 Tromsø kommune; 2024-03-14 Sogndal kommune.
Tenders with no signal (misses): [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118467](https://doffin.no/notices/2026-118467) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/no-doffin-notices.jsonl (64946 tenders). Thresholds: lab/bench.py, top of file.
