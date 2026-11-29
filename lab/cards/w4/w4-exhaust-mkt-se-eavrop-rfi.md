# PROVEN: Sweden: requests for information on e-Avrop, then the buyer's call on TED for the same object

**Idea.** A Swedish buyer that publishes a request for information (RFI) on e-Avrop is preparing a call; the call above the EU threshold shows up on TED.
**Rule.** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** e-Avrop (Sweden) public RFI pages, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1792 in the file, 1702 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 711 of 1702 (95% interval 39% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.9% (organisation level; after the signal: 42%; n=1702) |
| Baseline 2: matched organisations without the signal | 3.2% (370 control organisations) |
| Same organisations, same length of time just before the signal | 4.2% |
| Lift over random days | 7.11 (95% interval 5.83 to 8.67) |
| Lift over matched organisations | 13.06 (95% interval 9.99 to 17.05) |
| Lead time (signal to tender) | median 116.0 days; middle half 55.5 to 189.0; 90% at least 30 days ahead (n=711) |
| Real tenders in scope | 13049; caught 966 (7.4%); missed 12083 |
| Of those in Viran's dataset | 463 in scope, 32 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1746 | 29% (513) | 4.8% (625 of 13049) | 6.73 |
| balanced | 365 | 1702 | 42% (711) | 7.4% (966 of 13049) | 7.11 |
| wide | 540 | 1445 | 43% (622) | 8.4% (1100 of 13049) | 6.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1702 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 39% to 44% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.11 (95% interval 5.83 to 8.67) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.06 (95% interval 9.99 to 17.05) over a baseline of 3.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 116.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-10: before 40% (471 of 1191), after 47% (240 of 511)

## Leakage
- Signals with any linked tender: 795. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-10: before 40% (471 of 1191), after 47% (240 of 511). Holds.

## Organisations
- 167 organisations in the signals, 150 found as buyers in the corpus (147 exact name, 2 by name inside name, 1 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-28: Totalförsvarets Plikt- och Prövningsverk, Bokningstjänst prövanderesor (EAVROP-RFI-1811). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=1811)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2022-10-28.  
  **Happened** 2022-02-21, 116 days later: Totalförsvarets plikt- och prövningsverk, Bokningstjänst prövanderesor. [ted:93143-2022](https://ted.europa.eu/en/notice/-/detail/93143-2022)
- **Saw** 2022-04-13: Täby kommun, RFI e-arkiv (EAVROP-RFI-2018). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2018)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2023-04-13.  
  **Happened** 2022-05-13, 30 days later: Täby kommun, ELEVREGISTER, SKOLVALSSYSTEM OCH MELLANARKIV SYSTEM. [ted:253725-2022](https://ted.europa.eu/en/notice/-/detail/253725-2022)
- **Saw** 2024-03-12: Norrköpings kommun, Konsultförmedlare - Experter inom cybersäkerhet, AI och high-performance computing och avancerade digitala färdigheter (EAVROP-RFI-2827). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2827)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2025-03-12.  
  **Happened** 2024-05-06, 55 days later: Norrköpings kommun, Konsultförmedlare - Expertkonsulter inom bl.a. cybersäkerhet, AI och high-performance computing. [ted:268289-2024](https://ted.europa.eu/en/notice/-/detail/268289-2024)
- **Saw** 2024-03-19: Värnamo kommun, Geografiskt Informationssystem (GIS) (EAVROP-RFI-2828). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2828)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2025-03-19.  
  **Happened** 2024-12-02, 258 days later: Värnamo kommun, Geografiskt Informationssystem (GIS). [ted:735185-2024](https://ted.europa.eu/en/notice/-/detail/735185-2024)
- **Saw** 2024-03-22: Region Värmland, Eldrivna rullstolar B5, C1, C2, C3 (EAVROP-RFI-2836). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2836)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect its call on TED whose title or description contains the two rarest words of the RFI's title within 365 days. Window closes 2025-03-22.  
  **Happened** 2024-09-27, 189 days later: Region Värmland, Eldrivna rullstolar B5, C1, C2, C3 samt B och C klass högre brukarvikt. [ted:584058-2024](https://ted.europa.eu/en/notice/-/detail/584058-2024)

Signals with no tender (false alarms): 2021-09-22 Upphandlingsenheten Mora, Orsa, Älvdalen (EAVROP-RFI-1767); 2023-03-14 Huddinge kommun (EAVROP-RFI-2346); 2024-09-30 Söderköpings kommun (EAVROP-RFI-3043).
Tenders with no signal (misses): [ted:824955-2026](https://ted.europa.eu/en/notice/-/detail/824955-2026) 2026-11-27; [ted:824984-2026](https://ted.europa.eu/en/notice/-/detail/824984-2026) 2026-11-27; [ted:825286-2026](https://ted.europa.eu/en/notice/-/detail/825286-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
