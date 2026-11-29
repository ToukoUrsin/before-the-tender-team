# PARTIAL: USA, Georgia: Equipment line for a university building in the Board of Regents capital request before the institution's own instrument tender

**Idea.** When the Board of Regents asks for equipment money for a new science, laboratory or health building, the institution itself buys the instruments for it. Its requests for quotes appear in the Georgia Procurement Registry under the institution's name.
**Rule.** If the capital request has an Equipment line for a science, laboratory or health building of institution Y, expect a competitive request for quotes or proposals for a scientific or medical instrument from institution Y in the Georgia Procurement Registry within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Board of Regents of the University System of Georgia, board meeting agendas, appendix "Capital Request", category Equipment

**Verdict: PARTIAL.** fails: enough signals (16 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.76 (95% interval 0.78 to 3.98) over a baseline of 31%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.71 (95% interval 0.97 to 7.56) over a baseline of 19%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-09-08: before 64% (7 of 11), after 40% (2 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 57 in the file, 16 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 9 of 16 (95% interval 33% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 56%; n=16) |
| Baseline 2: matched organisations without the signal | 19% (2 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.76 (95% interval 0.78 to 3.98) |
| Lift over matched organisations | 2.71 (95% interval 0.97 to 7.56) |
| Lead time (signal to tender) | median 420.0 days; middle half 190.0 to 470.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 83; caught 15 (18%); missed 68 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: building type: science, laboratory or health with USD 2 million or more of equipment money / every science, laboratory or health building / every Equipment line
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.95 | 12 | 50% (6) | 9.6% (8 of 83) | 1.51 |
| balanced | 0.9 | 16 | 56% (9) | 18% (15 of 83) | 1.76 |
| wide | 0.0 | 47 | 38% (18) | 30% (25 of 83) | 1.20 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 16 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 33% to 77% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.76 (95% interval 0.78 to 3.98) over a baseline of 31%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.71 (95% interval 0.97 to 7.56) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 420.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-09-08: before 64% (7 of 11), after 40% (2 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-09-08: before 64% (7 of 11), after 40% (2 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 23 organisations in the signals, 21 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-09-15: Savannah State University, Capital request FY2017, category Equipment: Savannah State University - Science and Technology Facilities | requested USD 2,000,000 | building type: science / lab / research. [source](https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/fiscal-affairs-/services-/finance-business-operations-committee/agenda_2015_09.pdf)  
  **Predicted** If the capital request has an Equipment line for a science, laboratory or health building of institution Y, expect a competitive request for quotes or proposals for a scientific or medical instrument from institution Y in the Georgia Procurement Registry within 730 days. Window closes 2017-09-14.  
  **Happened** 2016-11-08, 420 days later: Savannah State University, GPC and DMA Lab Equipment. [gpr:ES-RFQ-54800-244](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=ES-RFQ-54800-244&sourceSystemType=eq)
- **Saw** 2018-09-11: Georgia Southern University, Capital request FY2020, category Equipment: Georgia Southern University - Center for Engineering and Research | requested USD 5,200,000 | building type: science / lab / research. [source](https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/agenda_2018_09.pdf)  
  **Predicted** If the capital request has an Equipment line for a science, laboratory or health building of institution Y, expect a competitive request for quotes or proposals for a scientific or medical instrument from institution Y in the Georgia Procurement Registry within 730 days. Window closes 2020-09-10.  
  **Happened** 2018-09-25, 14 days later: Georgia Southern University, Nursing Lab Equipment. [gpr:ES-RFQ-53900-715](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=ES-RFQ-53900-715&sourceSystemType=eq)
- **Saw** 2021-08-10: University of Georgia, Capital request FY2023, category Equipment: University of Georgia - Poultry Science Complex, Phase I | requested USD 3,200,000 | building type: science / lab / research. [source](https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/Agenda_2021_8_10.pdf)  
  **Predicted** If the capital request has an Equipment line for a science, laboratory or health building of institution Y, expect a competitive request for quotes or proposals for a scientific or medical instrument from institution Y in the Georgia Procurement Registry within 730 days. Window closes 2023-08-10.  
  **Happened** 2022-11-23, 470 days later: University of Georgia, UGA Laser Metal Cutter. [gpr:51800-eRFQ-000000470-2023](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=51800-eRFQ-000000470-2023&sourceSystemType=jag)
- **Saw** 2021-08-10: Albany State University, Capital request FY2023, category Equipment: Albany State University - Nursing and Health Science Simulation Lab Facility | requested USD 1,600,000 | building type: medical / health. [source](https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/Agenda_2021_8_10.pdf)  
  **Predicted** If the capital request has an Equipment line for a science, laboratory or health building of institution Y, expect a competitive request for quotes or proposals for a scientific or medical instrument from institution Y in the Georgia Procurement Registry within 730 days. Window closes 2023-08-10.  
  **Happened** 2023-01-18, 526 days later: Albany State University, Laboratory Equipment. [gpr:52100-eRFQ-000000503-2023](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=52100-eRFQ-000000503-2023&sourceSystemType=jag)
- **Saw** 2024-08-14: Georgia College and State University, Capital request FY2026, category Equipment: Georgia College & State University - Integrated Science Complex - Herty Hall Renovation | requested USD 1,400,000 | building type: science / lab / research. [source](https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/Board_of_Regents__August_14,_2024_Agenda_(p).pdf)  
  **Predicted** If the capital request has an Equipment line for a science, laboratory or health building of institution Y, expect a competitive request for quotes or proposals for a scientific or medical instrument from institution Y in the Georgia Procurement Registry within 730 days. Window closes 2026-08-14.  
  **Happened** 2025-02-20, 190 days later: Georgia College and State University, Simulation Center Oxygen (Compressed Air) and Vacuum Systems. [gpr:53600-eRFQ-000001346-2025](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=53600-eRFQ-000001346-2025&sourceSystemType=jag)

Signals with no tender (false alarms): 2016-09-14 University of West Georgia; 2019-09-10 University of Georgia; 2023-09-08 Georgia State University.
Tenders with no signal (misses): [gpr:PE-50300-RFP-2027-000000328](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-50300-RFP-2027-000000328&sourceSystemType=gpr20) 2026-07-14; [gpr:55700-eRFQ-000001676-2026](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=55700-eRFQ-000001676-2026&sourceSystemType=jag) 2026-03-03; [gpr:54800-eRFQ-000001604-2026](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=54800-eRFQ-000001604-2026&sourceSystemType=jag) 2026-01-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2007-11-13 to 2026-11-25; plus lab/corpus_extra/w4us-ga-usg-institution-events.jsonl (9670 tenders). Thresholds: lab/bench.py, top of file.
