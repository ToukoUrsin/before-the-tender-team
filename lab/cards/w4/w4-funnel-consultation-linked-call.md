# PROVEN: TED market consultation, then a call that names it or carries the same buyer reference number

**Idea.** A buyer publishes a market consultation on TED; the call that follows from the same buyer formally names that notice or carries the same buyer reference number (TED field BT-22).
**Rule.** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2513 in the file, 753 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 117 of 753 (95% interval 13% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 92%; n=753) |
| Baseline 2: matched organisations without the signal | 86% (1889 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.05 (95% interval 1.01 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.04 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 318 codes ever seen in a notice |
| Lead time (signal to tender) | median 113.0 days; middle half 75.0 to 161.0; 96% at least 30 days ahead (n=117) |
| Real tenders in scope | 43183; caught 463 (1.1%); missed 42720 |
| Of those in Viran's dataset | 1331 in scope, 34 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1569 | 12% (188) | 0.8% (351 of 43183) | 1.09 |
| balanced | 365 | 753 | 16% (117) | 1.1% (463 of 43183) | 1.05 |
| wide | 540 | 187 | 10% (19) | 1.1% (470 of 43183) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 753 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 13% to 18% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 318 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.01 to 1.09) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-09: before 16% (83 of 529), after 15% (34 of 224)

## Leakage
- Signals with any linked tender: 318. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2513.
- Codes seen in any notice: 318; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-10-09: before 16% (83 of 529), after 15% (34 of 224). Holds.

## Organisations
- 898 organisations in the signals, 898 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 614 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-20: Ministerstvo pro místní rozvoj, Fotografické služby pro IROP 2025 (399929-2025). [source](https://ted.europa.eu/en/notice/-/detail/399929-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-06-20.  
  **Happened** 2025-09-03, 75 days later: Ministerstvo pro místní rozvoj, Fotografické služby pro IROP 2025. [ted:574578-2025](https://ted.europa.eu/en/notice/-/detail/574578-2025)
- **Saw** 2025-09-05: Etelä-Savon hyvinvointialue, Tekninen vuoropuhelu, Suun terveydenhuollon hammaslaboratoriopalvelut (579751-2025). [source](https://ted.europa.eu/en/notice/-/detail/579751-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-09-05.  
  **Happened** 2025-10-21, 46 days later: Etelä-Savon hyvinvointialue, Suun terveydenhuollon hammaslaboratoriopalvelut. [ted:692219-2025](https://ted.europa.eu/en/notice/-/detail/692219-2025)
- **Saw** 2025-09-15: Etelä-Suomen aluehallintovirasto, Käännöspalvelut (599405-2025). [source](https://ted.europa.eu/en/notice/-/detail/599405-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-09-15.  
  **Happened** 2026-01-06, 113 days later: Lupa- ja valvontavirasto, Käännöspalvelut. [ted:3786-2026](https://ted.europa.eu/en/notice/-/detail/3786-2026)
- **Saw** 2025-10-07: Poliisihallitus, Markkinakartoitus: UAS- laitteiden hankinta (654750-2025). [source](https://ted.europa.eu/en/notice/-/detail/654750-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-10-07.  
  **Happened** 2026-03-17, 161 days later: Poliisihallitus, UAS- laitteet puitejärjestely. [ted:182662-2026](https://ted.europa.eu/en/notice/-/detail/182662-2026)
- **Saw** 2025-11-04: Ympäristöministeriö, Tietopyyntö; EPBD-direktiivin mukaisten energiatehokkuutta koskevien uudis- ja korjausrakentamisen vähimmäisvaatimusten kustannusoptimaalisten tasojen laskenta  (727195-2025). [source](https://ted.europa.eu/en/notice/-/detail/727195-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-11-04.  
  **Happened** 2026-06-18, 226 days later: Ympäristöministeriö, EPBD-direktiivin mukaisten energiatehokkuutta  koskevien uudis- ja korjausrakentamisen vähimmäisvaatimusten  kustannusoptimaalisten tasojen laskenta ja raportointi. [ted:417927-2026](https://ted.europa.eu/en/notice/-/detail/417927-2026)

Signals with no tender (false alarms): 2025-03-28 Azienda Sanitaria Locale Salerno (201656-2025); 2025-09-30 Espoon seudun koulutuskuntayhtymä Omnia (636498-2025); 2025-10-14 ProRail B.V. (674060-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-named-or-same-reference.jsonl (52539 tenders). Thresholds: lab/bench.py, top of file.
