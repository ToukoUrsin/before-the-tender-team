# PARTIAL: TED: a lot closes with no winner -> same buyer relaunches the same object

**Idea.** When a buyer's result notice says a lot got no winner, the same buyer publishes a new call for the same object within 90 days.
**Rule.** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), all of TED: lot result BT-142 = no winner (clos-nw) or still open (open-nw)

**Verdict: PARTIAL.** fails: lead time (median 20.0 days (need 30))

| | |
|---|---|
| Signals | 166529 in the file, 151057 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 36536 of 151057 (95% interval 24% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 24%; n=150806) |
| Baseline 2: matched organisations without the signal | 0.2% (8966 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 2.32 (95% interval 2.28 to 2.36) |
| Lift over matched organisations | 124.91 (95% interval 111.36 to 140.11) |
| Lead time (signal to tender) | median 20.0 days; middle half 7.0 to 43.0; 38% at least 30 days ahead (n=36536) |
| Real tenders in scope | 1032884; caught 56229 (5.4%); missed 976655 |
| Of those in Viran's dataset | 9910 in scope, 594 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 161423 | 15% (24809) | 3.0% (30958 of 1032884) | 2.96 |
| balanced | 90 | 151057 | 24% (36536) | 5.4% (56229 of 1032884) | 2.32 |
| wide | 180 | 135769 | 30% (41153) | 7.1% (73783 of 1032884) | 1.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 151057 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 24% to 24% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.32 (95% interval 2.28 to 2.36) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 124.91 (95% interval 111.36 to 140.11) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 20.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-04: before 25% (26030 of 105775), after 23% (10506 of 45282)

## Leakage
- Signals with any linked tender: 53785. Tender on or before the signal (and none after): 0. Same procedure as the signal: 571. Share not ahead: 0.8%.
- Hits inside 7 days: 7983 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 166529.

## Out of time
- cut 2025-12-04: before 25% (26030 of 105775), after 23% (10506 of 45282). Holds.

## Organisations
- 35399 organisations in the signals, 35397 found as buyers in the corpus (7899 exact name, 1 by name inside name, 0 by key words, 27497 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-12: Gemeente Kraainem, Aankoop vrachtwagen container/ kipsysteem met grijparm | lot result codes: clos-nw | reason (BT-144): other (420256-2024). [source](https://ted.europa.eu/en/notice/-/detail/420256-2024)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2024-10-10.  
  **Happened** 2024-09-19, 69 days later: Gemeente Kraainem, Aankoop vrachtwagen container/ kipsysteem met grijparm. [ted:562299-2024](https://ted.europa.eu/en/notice/-/detail/562299-2024)
- **Saw** 2024-08-26: Stalowowolskie Centrum Usług Wspólnych, Opracowanie dokumentacji projektowej dla zadania pn. Przebudowa ulicy Słonecznej w Stalowej Woli | lot result codes: clos-nw | reason (BT-144): no-rece (511470-2024). [source](https://ted.europa.eu/en/notice/-/detail/511470-2024)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2024-11-24.  
  **Happened** 2024-08-29, 3 days later: Stalowowolskie Centrum Usług Wspólnych, Opracowanie dokumentacji projektowej przebudowy i budowy 
ul. Nowowiejskiego w Stalowej Woli. [ted:517288-2024](https://ted.europa.eu/en/notice/-/detail/517288-2024)
- **Saw** 2025-02-19: Gmina Imielno, „Unowocześnienie OSP Imielno (nowy średni samochód ratowniczo-pożarniczy oraz wyposażenie) szansą na zwiększenie potencjału jednostki KSRG” | lot result codes: clos-nw | reason (BT-144): no-rece (110642-2025). [source](https://ted.europa.eu/en/notice/-/detail/110642-2025)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2025-05-20.  
  **Happened** 2025-04-03, 43 days later: Gmina Imielno, „Unowocześnienie OSP Imielno (nowy średni samochód ratowniczo-pożarniczy oraz wyposażenie) szansą na zwiększenie potencjału jednostki KSRG” – powt.. [ted:215092-2025](https://ted.europa.eu/en/notice/-/detail/215092-2025)
- **Saw** 2026-03-24: DB RegioNetz Infrastruktur GmbH (Bukr 76), Planung ESTW Strecken 6618 und 6619 Erzgebirgsbahn Lph 2 - 7 - 6 Lose | lot result codes: clos-nw | reason (BT-144): other (200927-2026). [source](https://ted.europa.eu/en/notice/-/detail/200927-2026)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-06-22.  
  **Happened** 2026-03-31, 7 days later: DB RegioNetz Infrastruktur GmbH (Bukr 76), Planung ESTW Strecken 6618 und 6619 Erzgebirgsbahn Lph 2 - 7 - 6 Lose. [ted:220807-2026](https://ted.europa.eu/en/notice/-/detail/220807-2026)
- **Saw** 2026-04-30: Ministerstvo obrany, Kola sportovní pro ASC DUKLA 2026 | lot result codes: clos-nw,selec-w | reason (BT-144): tch-pr-error (299854-2026). [source](https://ted.europa.eu/en/notice/-/detail/299854-2026)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-07-29.  
  **Happened** 2026-05-20, 20 days later: Ministerstvo obrany, Kola sportovní pro ASC DUKLA 2026 II. [ted:346035-2026](https://ted.europa.eu/en/notice/-/detail/346035-2026)

Signals with no tender (false alarms): 2024-01-02 Gulbenes novada pašvaldība (1434-2024); 2024-12-20 Region Syddanmark (785542-2024); 2025-11-07 Miasto Chorzów Miasto na prawach powiatu (741243-2025).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/winners-curse-no-winner.md (Viran sample)", "n_signals": 395, "hit_rate": 0.3013, "median_lead_days": 29.0, "baseline": 0.0778, "verdict": "PARTIAL", "text": "119 of 395 (30%), random days 7.8%, lift 3.83, median lead 29 days (needs 30)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
