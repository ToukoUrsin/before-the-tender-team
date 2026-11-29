# PARTIAL: Czech Republic: hospital on the dated list of REACT-EU project applications (IROP call 98, equipment renewal of the backbone hospital network) -> its own medical-equipment tender naming the programme

**Idea.** The Czech managing body published, on 14 June 2021, every hospital project applying for REACT-EU money to renew equipment, with the amount and the state of evaluation. The list names the hospital and the money, not the device; each hospital then tenders for the equipment itself.
**Rule.** If a hospital is on the dated list of REACT-EU project applications, expect its own call for tenders on TED (CPV 33) that names REACT-EU or the project number within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Centre for Regional Development (CRR) of the Czech Republic: table of project applications in IROP call 98 (REACT-EU), data as of 14 June 2021

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.50 (95% interval 1.18 to 5.27) over a baseline of 7.2%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-06-14: before 19% (21 of 113), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 114 in the file, 113 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 21 of 113 (95% interval 12% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.2% (organisation level; after the signal: 19%; n=113) |
| Baseline 2: matched organisations without the signal | 0% (51 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 2.50 (95% interval 1.18 to 5.27) |
| Lift over matched organisations | 43.00 (95% interval 2.64 to 701.39) |
| Lead time (signal to tender) | median 291.0 days; middle half 207.0 to 298.0; 100% at least 30 days ahead (n=21) |
| Real tenders in scope | 11793; caught 67 (0.6%); missed 11726 |
| Of those in Viran's dataset | 37 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 113 | 4.4% (5) | 0.0% (4 of 11793) | 0.65 |
| balanced | 365 | 113 | 19% (21) | 0.6% (67 of 11793) | 2.50 |
| wide | 730 | 113 | 24% (27) | 2.1% (242 of 11793) | 4.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 113 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 12% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.50 (95% interval 1.18 to 5.27) over a baseline of 7.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 43.00 (95% interval 2.64 to 701.39) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 291.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-14: before 19% (21 of 113), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 28. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-14: before 19% (21 of 113), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 83 organisations in the signals, 82 found as buyers in the corpus (82 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-14: Karlovarská krajská nemocnice a.s., REACT-EU project application 'Zdravotnická technika ReactEU - Karlovy Vary, projekt I' (EU contribution CZK 237,402,149; state on 14 Jun 2021: Probíhá hodnocení Formálních náležitostí a přijatelnosti) (IROP98-099). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect its own call for tenders on TED (CPV 33) that names REACT-EU or the project number within 365 days. Window closes 2022-06-14.  
  **Happened** 2022-04-01, 291 days later: Karlovarská krajská nemocnice a.s., ReactEU-98-Cheb_Počítačová tomografie - CT - Cheb. [ted:168562-2022](https://ted.europa.eu/en/notice/-/detail/168562-2022)
- **Saw** 2021-06-14: Fakultní nemocnice v Motole, REACT-EU project application 'FN Motol - Rozvoj a modernizace pracovišť v návaznosti na standardizovanou síť urgentních příjmů' (EU contribution CZK 423,565,050; state on 14 Jun 2021: Pozitivně ukončeno hodnocení) (IROP98-029). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect its own call for tenders on TED (CPV 33) that names REACT-EU or the project number within 365 days. Window closes 2022-06-14.  
  **Happened** 2022-01-07, 207 days later: Fakultní nemocnice v Motole, FN Motol - Obměna zdravotnické techniky REACT-EU A1. [ted:6078-2022](https://ted.europa.eu/en/notice/-/detail/6078-2022)
- **Saw** 2021-06-14: Krajská zdravotní, a.s., REACT-EU project application 'Přístrojové vybavení nemocnice Most' (EU contribution CZK 137,557,000; state on 14 Jun 2021: Probíhá hodnocení Formálních náležitostí a přijatelnosti) (IROP98-095). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect its own call for tenders on TED (CPV 33) that names REACT-EU or the project number within 365 days. Window closes 2022-06-14.  
  **Happened** 2022-04-08, 298 days later: Krajská zdravotní, a.s., REACT-EU 98 - Skiaskopicko-skiagrafická sklopná stěna včetně příslušenství pro Krajskou zdravotní, a.s. - Nemocnice Litoměřice, o.z.. [ted:183012-2022](https://ted.europa.eu/en/notice/-/detail/183012-2022)
- **Saw** 2021-06-14: Fakultní nemocnice Ostrava, REACT-EU project application 'A1 REKONSTRUKCE KARIM - JEDNOTKY ORIM 1, 2 VČETNĚ VYBAVENÍ ZDRAVOTNICKOU TECHNIKOU KARIM A JIP' (EU contribution CZK 195,196,739; state on 14 Jun 2021: Pozitivně ukončeno hodnocení) (IROP98-028). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect its own call for tenders on TED (CPV 33) that names REACT-EU or the project number within 365 days. Window closes 2022-06-14.  
  **Happened** 2021-12-08, 177 days later: Fakultní nemocnice Ostrava, Přístroje pro ohřev a chlazení. [ted:626442-2021](https://ted.europa.eu/en/notice/-/detail/626442-2021)
- **Saw** 2021-06-14: Nemocnice Strakonice, a.s., REACT-EU project application 'Modernizace Nemocnice Strakonice, a.s.' (EU contribution CZK 150,000,000; state on 14 Jun 2021: Pozitivně ukončeno hodnocení) (IROP98-012). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect its own call for tenders on TED (CPV 33) that names REACT-EU or the project number within 365 days. Window closes 2022-06-14.  
  **Happened** 2022-04-27, 317 days later: Nemocnice Strakonice, a.s., React - EU - Modernizace Nemocnice Strakonice, a.s.. [ted:220461-2022](https://ted.europa.eu/en/notice/-/detail/220461-2022)

Signals with no tender (false alarms): 2021-06-14 Nemocnice Pardubického kraje, a.s. (IROP98-002); 2021-06-14 Fakultní Thomayerova nemocnice (IROP98-037); 2021-06-14 AGEL Středomoravská nemocniční a.s. (IROP98-072).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
