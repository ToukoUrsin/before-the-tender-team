# PARTIAL: A direct award or contract change that gives the buyer's own merger as the reason

**Idea.** A merged body that prolongs an inherited contract 'because of the merger' has told the market that the joint tender is still to come.
**Rule.** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TenderNed: voluntary transparency notices, award notices without prior call and contract change notices whose text names the buyer's own merger or municipal amalgamation

**Verdict: PARTIAL.** fails: enough signals (2 scoreable signals (need 30)); fails: hit rate (50%, 95% interval 9.4% to 91% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.12 (95% interval 0.21 to 6.14) over a baseline of 42%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.36 (95% interval 0.21 to 8.84) over a baseline of 30%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-06-17: before 100% (1 of 1), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 10 in the file, 2 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 1 of 2 (95% interval 9.4% to 91%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 50%; n=2) |
| Baseline 2: matched organisations without the signal | 30% (40 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.12 (95% interval 0.21 to 6.14) |
| Lift over matched organisations | 1.36 (95% interval 0.21 to 8.84) |
| Lead time (signal to tender) | median 605.0 days; middle half 605.0 to 605.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 509; caught 2 (0.4%); missed 507 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: what kind of contract was prolonged or topped up
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["service or maintenance contract"] | 1 | 0% (0) | 0% (0 of 509) | 0.60 |
| balanced | ["service or maintenance contract", "supply contract"] | 2 | 50% (1) | 0.4% (2 of 509) | 1.12 |
| wide | ["service or maintenance contract", "supply contract", "IT system"] | 9 | 22% (2) | 0.8% (4 of 509) | 1.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 2 scoreable signals (need 30)
- FAIL **hit rate**: 50%, 95% interval 9.4% to 91% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.21 to 6.14) over a baseline of 42%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.36 (95% interval 0.21 to 8.84) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 605.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-17: before 100% (1 of 1), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-17: before 100% (1 of 1), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-17: CSG Liudger, Direct award or contract change justified by the buyer's own merger or founding: School furniture (Vrijwillige transparantie: verlenging overeenkomst huidige opdrachtnemer) (230682). [source](https://www.tenderned.nl/aankondigingen/overzicht/230682)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2023-06-17.  
  **Happened** 2023-02-12, 605 days later: St. Fierder Onderwijs, Europese aanbesteding voor het selecteren van een partner voor de levering en het onderhoud van onderwijs- en kantoormeubilair. [tenderned:288458](https://www.tenderned.nl/aankondigingen/overzicht/288458)

Signals with no tender (false alarms): 2021-12-05 Stichting Bevolkingsonderzoek Oost (246001).
Tenders with no signal (misses): [ted:677080-2026](https://ted.europa.eu/en/notice/-/detail/677080-2026) 2026-10-01; [ted:667948-2026](https://ted.europa.eu/en/notice/-/detail/667948-2026) 2026-09-29; [ted:662674-2026](https://ted.europa.eu/en/notice/-/detail/662674-2026) 2026-09-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-04 to 2026-10-01; plus lab/corpus_extra/w4oc-nl-tenderned-calls.jsonl (72890 tenders). Thresholds: lab/bench.py, top of file.
