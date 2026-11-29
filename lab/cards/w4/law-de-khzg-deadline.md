# PARTIAL: Germany: hospitals that had not tendered their mandatory digital services 12 months before the KHZG deduction deadline

**Idea.** A German hospital that has not yet tendered a patient portal, medication management or digital care documentation one year before the 2% deduction starts must commission them before 31 Dec 2024, so its call comes in that year.
**Rule.** If a German hospital that publishes on TED has no KHZG-type call by 31 Dec 2023, expect its first call for a KHZG digital service (patient portal, medication management, care documentation, decision support) within 366 days, before the 31 Dec 2024 commissioning deadline.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** § 5 Abs. 3h KHEntgG (Krankenhauszukunftsgesetz, in force 29 Oct 2020) + TED buyer history

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.23 (95% interval 0.91 to 1.66) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-31: before 15% (82 of 543), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 543 in the file, 543 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 82 of 543 (95% interval 12% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.1% (organisation level; after the signal: 15%; n=543) |
| Baseline 2: matched organisations without the signal | 12% (65 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.86 (95% interval 1.32 to 2.62) |
| Lift over matched organisations | 1.23 (95% interval 0.91 to 1.66) |
| Lead time (signal to tender) | median 159.5 days; middle half 109.2 to 232.0; 94% at least 30 days ahead (n=82) |
| Real tenders in scope | 202; caught 130 (64%); missed 72 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the rule start we wait (183 = first half of the last year, 366 = to the deadline, 731 = deadline plus a 12-month tail)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 543 | 8.1% (44) | 28% (57 of 202) | 1.74 |
| balanced | 366 | 543 | 15% (82) | 64% (130 of 202) | 1.86 |
| wide | 731 | 543 | 18% (95) | 93% (188 of 202) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 543 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 12% to 18% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.86 (95% interval 1.32 to 2.62) over a baseline of 8.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.23 (95% interval 0.91 to 1.66) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 159.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-31: before 15% (82 of 543), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 98. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-31: before 15% (82 of 543), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 543 organisations in the signals, 543 found as buyers in the corpus (328 exact name, 0 by name inside name, 0 by key words, 215 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-31: Fachklinikum Wiesen GmbH, Hospital covered by the 2% digitalisation deduction (§ 5 Abs. 3h KHEntgG) with no KHZG-type call on TED up to 12 months before the 31 Dec 2024 commissioning deadline. [source](https://www.gesetze-im-internet.de/khentgg/__5.html)  
  **Predicted** If a German hospital that publishes on TED has no KHZG-type call by 31 Dec 2023, expect its first call for a KHZG digital service (patient portal, medication management, care documentation, decision support) within 366 days, before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2024-06-04, 156 days later: AKG Klinik Hohwald GmbH, IT-Leistungen zum Aufbau eines Health Data Hub (HDH). [ted:329713-2024](https://ted.europa.eu/en/notice/-/detail/329713-2024)
- **Saw** 2023-12-31: Barmherzige Brüder gemeinnützige Krankenhaus GmbH, Hospital covered by the 2% digitalisation deduction (§ 5 Abs. 3h KHEntgG) with no KHZG-type call on TED up to 12 months before the 31 Dec 2024 commissioning deadline. [source](https://www.gesetze-im-internet.de/khentgg/__5.html)  
  **Predicted** If a German hospital that publishes on TED has no KHZG-type call by 31 Dec 2023, expect its first call for a KHZG digital service (patient portal, medication management, care documentation, decision support) within 366 days, before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2024-04-17, 108 days later: Barmherzige Brüder gemeinnützige Krankenhaus GmbH, Krankenhaus Barmherzige Brüder Regensburg, Datenspeicher. [ted:228454-2024](https://ted.europa.eu/en/notice/-/detail/228454-2024)
- **Saw** 2023-12-31: FEK Friedrich-Ebert-Krankenhaus Neumünster GmbH, Hospital covered by the 2% digitalisation deduction (§ 5 Abs. 3h KHEntgG) with no KHZG-type call on TED up to 12 months before the 31 Dec 2024 commissioning deadline. [source](https://www.gesetze-im-internet.de/khentgg/__5.html)  
  **Predicted** If a German hospital that publishes on TED has no KHZG-type call by 31 Dec 2023, expect its first call for a KHZG digital service (patient portal, medication management, care documentation, decision support) within 366 days, before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2024-08-19, 232 days later: Friedrich-Ebert-Krankenhaus Neumünster GmbH, Patientenportal. [ted:495993-2024](https://ted.europa.eu/en/notice/-/detail/495993-2024)
- **Saw** 2023-12-31: Borromäus Hospital Leer gGmbH, Hospital covered by the 2% digitalisation deduction (§ 5 Abs. 3h KHEntgG) with no KHZG-type call on TED up to 12 months before the 31 Dec 2024 commissioning deadline. [source](https://www.gesetze-im-internet.de/khentgg/__5.html)  
  **Predicted** If a German hospital that publishes on TED has no KHZG-type call by 31 Dec 2023, expect its first call for a KHZG digital service (patient portal, medication management, care documentation, decision support) within 366 days, before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2024-02-14, 45 days later: St. Bonifatius Hospitalgesellschaft e.V., Beschaffung von Spotcheck-Monitoren. [ted:95020-2024](https://ted.europa.eu/en/notice/-/detail/95020-2024)
- **Saw** 2023-12-31: AKK Altonaer Kinderkrankenhaus gGmbH, Hospital covered by the 2% digitalisation deduction (§ 5 Abs. 3h KHEntgG) with no KHZG-type call on TED up to 12 months before the 31 Dec 2024 commissioning deadline. [source](https://www.gesetze-im-internet.de/khentgg/__5.html)  
  **Predicted** If a German hospital that publishes on TED has no KHZG-type call by 31 Dec 2023, expect its first call for a KHZG digital service (patient portal, medication management, care documentation, decision support) within 366 days, before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2024-10-22, 296 days later: Universitätsklinikum Hamburg-Eppendorf, Health Harbor Hamburg (H³): Zentrale Infrastruktur teleradiologisches Netzwerk. [ted:639914-2024](https://ted.europa.eu/en/notice/-/detail/639914-2024)

Signals with no tender (false alarms): 2023-12-31 AGAPLESION ALLGEMEINES KRANKENHAUS HAGEN gGmbH; 2023-12-31 Kliniken Ostallgäu-Kaufbeuren; 2023-12-31 Oberhavel Klinik GmbH.
Tenders with no signal (misses): [ted:547873-2026](https://ted.europa.eu/en/notice/-/detail/547873-2026) 2026-08-07; [ted:533133-2026](https://ted.europa.eu/en/notice/-/detail/533133-2026) 2026-07-31; [ted:487665-2026](https://ted.europa.eu/en/notice/-/detail/487665-2026) 2026-07-15.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
