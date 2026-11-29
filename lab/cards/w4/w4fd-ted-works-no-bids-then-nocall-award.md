# PARTIAL: Nobody bid on a construction works tender, and the works are then awarded without a call

**Idea.** A works tender nobody bid on leaves the building need; the buyer may negotiate directly with a contractor on the same terms.
**Rule.** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (reason: no tenders received; construction works, CPV 45)

**Verdict: PARTIAL.** fails: hit rate (5.6%, 95% interval 4.6% to 6.9% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1634 in the file, 1634 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.6%: 92 of 1634 (95% interval 4.6% to 6.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.1% (organisation level; after the signal: 5.6%; n=1634) |
| Baseline 2: matched organisations without the signal | 0% (1398 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 36.56 (95% interval 10.51 to 127.25) |
| Lift over matched organisations | 185.00 (95% interval 11.49 to 2977.53) |
| Lead time (signal to tender) | median 90.0 days; middle half 63.8 to 119.8; 94% at least 30 days ahead (n=92) |
| Real tenders in scope | 7682; caught 100 (1.3%); missed 7582 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1634 | 2.8% (46) | 0.7% (52 of 7682) | 18.41 |
| balanced | 180 | 1634 | 5.6% (92) | 1.3% (100 of 7682) | 36.56 |
| wide | 365 | 1349 | 7.2% (97) | 1.6% (121 of 7682) | 169.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1634 scoreable signals (need 30)
- FAIL **hit rate**: 5.6%, 95% interval 4.6% to 6.9% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 36.56 (95% interval 10.51 to 127.25) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 185.00 (95% interval 11.49 to 2977.53) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-25: before 6.1% (70 of 1144), after 4.5% (22 of 490)

## Leakage
- Signals with any linked tender: 118. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0.8%.
- Hits inside 7 days: 2 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1634.

## Out of time
- cut 2025-08-25: before 6.1% (70 of 1144), after 4.5% (22 of 490). Holds.

## Organisations
- 926 organisations in the signals, 926 found as buyers in the corpus (926 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-27: Kreis Segeberg - Der Landrat, Result notice, no winner in any lot (no tenders received): Dachabdichtung- und Klempnerarbeiten, Neubau Bürogebäude, Bad Segeberg. [source](https://ted.europa.eu/en/notice/-/detail/724176-2024)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-05-26.  
  **Happened** 2025-03-26, 119 days later: Kreis Segeberg - Der Landrat, Dachabdichtung- und Klempnerarbeiten, Neubau Bürogebäude, Bad Segeberg. [tednc:192778-2025](https://ted.europa.eu/en/notice/-/detail/192778-2025)
- **Saw** 2025-03-25: Fraport AG, Result notice, no winner in any lot (no tenders received): Brandmeldeanlage. [source](https://ted.europa.eu/en/notice/-/detail/192344-2025)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-09-21.  
  **Happened** 2025-08-26, 154 days later: Fraport AG, Brandmeldeanlage. [tednc:554124-2025](https://ted.europa.eu/en/notice/-/detail/554124-2025)
- **Saw** 2025-06-25: Marktgemeinde Frastanz, Result notice, no winner in any lot (no tenders received): Sonnenschutz - BIZ Fellengatter Frastanz. [source](https://ted.europa.eu/en/notice/-/detail/407500-2025)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-12-22.  
  **Happened** 2025-09-22, 89 days later: Marktgemeinde Frastanz, Sonnenschutz - BIZ Fellengatter Frastanz. [tednc:618865-2025](https://ted.europa.eu/en/notice/-/detail/618865-2025)
- **Saw** 2025-08-25: Gemeinde Grefrath, Result notice, no winner in any lot (no tenders received): Um- und Neubau Rathaus Grefrath - Zimmerarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/551341-2025)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-02-21.  
  **Happened** 2025-10-03, 39 days later: Gemeinde Grefrath, Um- und Neubau Rathaus Grefrath - Zimmerarbeiten. [tednc:648320-2025](https://ted.europa.eu/en/notice/-/detail/648320-2025)
- **Saw** 2025-10-15: Brandenburgischer Landesbetrieb für Liegenschaften und Bauen (BLB) - Zentrale Vergabestelle, Result notice, no winner in any lot (no tenders received): BAM TTS Kompetenzzentrum Wasserstofftechnologie, Prio 1 und 2, RLT / Heizung. [source](https://ted.europa.eu/en/notice/-/detail/678196-2025)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-04-13.  
  **Happened** 2025-12-17, 63 days later: Brandenburgischer Landesbetrieb für Liegenschaften und Bauen (BLB) - Zentrale Vergabestelle, BAM TTS Kompetenzzentrum Wasserstofftechnologie, Prio 1 und 2, RLT / Heizung. [tednc:836902-2025](https://ted.europa.eu/en/notice/-/detail/836902-2025)

Signals with no tender (false alarms): 2024-01-02 Der Kreisausschuss des Main-Taunus-Kreises; 2024-10-21 Stadt Hof; 2025-08-07 DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16).
Tenders with no signal (misses): [tednc:824707-2026](https://ted.europa.eu/en/notice/-/detail/824707-2026) 2026-11-27; [tednc:824873-2026](https://ted.europa.eu/en/notice/-/detail/824873-2026) 2026-11-27; [tednc:825331-2026](https://ted.europa.eu/en/notice/-/detail/825331-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
