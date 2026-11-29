# PROVEN: TED market consultation, then a call under the same buyer reference number

**Idea.** A buyer publishes a market consultation on TED; the call that follows from the same buyer carries the same buyer reference number (TED field BT-22) as that notice.
**Rule.** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2513 in the file, 753 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 105 of 753 (95% interval 12% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 92%; n=753) |
| Baseline 2: matched organisations without the signal | 86% (1889 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.05 (95% interval 1.02 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.04 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 276 codes ever seen in a notice |
| Lead time (signal to tender) | median 115.0 days; middle half 75.0 to 165.0; 95% at least 30 days ahead (n=105) |
| Real tenders in scope | 43183; caught 388 (0.9%); missed 42795 |
| Of those in Viran's dataset | 1331 in scope, 28 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1569 | 10% (164) | 0.7% (299 of 43183) | 1.09 |
| balanced | 365 | 753 | 14% (105) | 0.9% (388 of 43183) | 1.05 |
| wide | 540 | 187 | 9.1% (17) | 0.9% (393 of 43183) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 753 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 276 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.02 to 1.09) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-09: before 14% (74 of 529), after 14% (31 of 224)

## Leakage
- Signals with any linked tender: 276. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2513.
- Codes seen in any notice: 276; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-10-09: before 14% (74 of 529), after 14% (31 of 224). Holds.

## Organisations
- 898 organisations in the signals, 898 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 614 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-20: Ministerstvo pro místní rozvoj, Fotografické služby pro IROP 2025 (399929-2025). [source](https://ted.europa.eu/en/notice/-/detail/399929-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-06-20.  
  **Happened** 2025-09-03, 75 days later: Ministerstvo pro místní rozvoj, Fotografické služby pro IROP 2025. [ted:574578-2025](https://ted.europa.eu/en/notice/-/detail/574578-2025)
- **Saw** 2025-06-30: Nederlands Instituut Publieke Veiligheid, HR-systeem (418770-2025). [source](https://ted.europa.eu/en/notice/-/detail/418770-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-06-30.  
  **Happened** 2025-10-23, 115 days later: Nederlands Instituut Publieke Veiligheid, HR Systeem. [ted:698994-2025](https://ted.europa.eu/en/notice/-/detail/698994-2025)
- **Saw** 2025-09-29: Vantaan ja Keravan hyvinvointialue, TIETOPYYNTÖ: Tikkurilan terveys- ja perhekeskuksen hankinta vuokrahankkeena (632993-2025). [source](https://ted.europa.eu/en/notice/-/detail/632993-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-09-29.  
  **Happened** 2025-11-11, 43 days later: Vantaan ja Keravan hyvinvointialue, Osallistumispyyntö: Tikkurilan terveys- ja perhekeskuksen hankinta vuokrahankkeena. [ted:746558-2025](https://ted.europa.eu/en/notice/-/detail/746558-2025)
- **Saw** 2025-11-03: Gemeente Utrecht, Beheer en onderhoud PSIM Prismata (725948-2025). [source](https://ted.europa.eu/en/notice/-/detail/725948-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-11-03.  
  **Happened** 2026-04-17, 165 days later: Gemeente Utrecht, Beveiligingscomponenten. [ted:263007-2026](https://ted.europa.eu/en/notice/-/detail/263007-2026)
- **Saw** 2025-11-04: Ympäristöministeriö, Tietopyyntö; EPBD-direktiivin mukaisten energiatehokkuutta koskevien uudis- ja korjausrakentamisen vähimmäisvaatimusten kustannusoptimaalisten tasojen laskenta  (727195-2025). [source](https://ted.europa.eu/en/notice/-/detail/727195-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-11-04.  
  **Happened** 2026-06-18, 226 days later: Ympäristöministeriö, EPBD-direktiivin mukaisten energiatehokkuutta  koskevien uudis- ja korjausrakentamisen vähimmäisvaatimusten  kustannusoptimaalisten tasojen laskenta ja raportointi. [ted:417927-2026](https://ted.europa.eu/en/notice/-/detail/417927-2026)

Signals with no tender (false alarms): 2025-03-28 Azienda Sanitaria Locale Salerno (201656-2025); 2025-10-21 Stara (Helsingin kaupungin rakentamispalveluliikelaitos) (692251-2025); 2025-10-20 UWV (687190-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-same-reference.jsonl (12535 tenders). Thresholds: lab/bench.py, top of file.
