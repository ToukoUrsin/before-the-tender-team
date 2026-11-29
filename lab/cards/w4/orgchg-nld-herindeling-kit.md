# PARTIAL: Netherlands: a merger law founds a new municipality -> its set-up contracts (kit), all eight items

**Idea.** A new municipality needs one accountant, one insurance programme, one HR and finance system, one school transport contract and so on; these should be tendered once for the new body soon after the law, by a predecessor or by the new municipality.
**Rule.** If a law founding a new municipality by merger is published in the Staatsblad, expect one call for competition on TenderNed for each set-up contract of the new municipality (accountant, insurance, HR/payroll/finance system, school transport, telephony, waste collection, banking, occupational health) from one of the merging municipalities or from the new municipality within 549 days of the publication of the law.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Staatsblad (officielebekendmakingen.nl), SRU search on titles with samenvoeging / herindeling / splitsing

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.23 (95% interval 0.77 to 1.96) over a baseline of 17%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.72 (95% interval 1.02 to 2.92) over a baseline of 12%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 144 in the file, 144 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 31 of 144 (95% interval 16% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 22%; n=144) |
| Baseline 2: matched organisations without the signal | 12% (68 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.23 (95% interval 0.77 to 1.96) |
| Lift over matched organisations | 1.72 (95% interval 1.02 to 2.92) |
| Lead time (signal to tender) | median 203.0 days; middle half 50.0 to 268.5; 87% at least 30 days ahead (n=31) |
| Real tenders in scope | 3188; caught 55 (1.7%); missed 3133 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long after the publication of the law we wait for the kit call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 144 | 18% (26) | 1.4% (45 of 3188) | 1.53 |
| balanced | 549 | 144 | 22% (31) | 1.7% (55 of 3188) | 1.23 |
| wide | 730 | 144 | 27% (39) | 2.0% (64 of 3188) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 144 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 16% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.23 (95% interval 0.77 to 1.96) over a baseline of 17%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.72 (95% interval 1.02 to 2.92) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 203.0 days (need 30)
- PASS **holds after the cut date**: cut 2018-08-31: before 20% (21 of 104), after 25% (10 of 40)

## Leakage
- Signals with any linked tender: 47. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (6.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2018-08-31: before 20% (21 of 104), after 25% (10 of 40). Holds.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-08-31: Gemeente Vijfheerenlanden, Wet van 11 juli 2018 tot samenvoeging van de gemeenten Leerdam, Vianen en Zederik en wijziging van de grens tussen de provincies Utrecht en Zuid-Holland: new municipality Vijfheerenlanden from 2019-01-01 (merging: Leerdam, Vianen, Zederik). Predicted: a HR, payroll or finance system call.. [source](https://zoek.officielebekendmakingen.nl/stb-2018-270.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect one call for competition on TenderNed for each set-up contract of the new municipality (accountant, insurance, HR/payroll/finance system, school transport, telephony, waste collection, banking, occupational health) from one of the merging municipalities or from the new municipality within 549 days of the publication of the law. Window closes 2020-03-02.  
  **Happened** 2019-03-22, 203 days later: Gemeente Vijfheerenlanden, Gemeente Vijfheerenlanden - Europees openbare aanbesteding e-HRM systeem. [tenderned:161486](https://www.tenderned.nl/aankondigingen/overzicht/161486)
- **Saw** 2018-08-31: Gemeente Hoeksche Waard, Wet 11 juli 2018 tot samenvoeging van de gemeenten Binnenmaas, Cromstrijen, Korendijk, Oud-Beijerland en Strijen: new municipality Hoeksche Waard from 2019-01-01 (merging: Binnenmaas, Cromstrijen, Korendijk, Oud-Beijerland, Strijen). Predicted: a HR, payroll or finance system call.. [source](https://zoek.officielebekendmakingen.nl/stb-2018-268.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect one call for competition on TenderNed for each set-up contract of the new municipality (accountant, insurance, HR/payroll/finance system, school transport, telephony, waste collection, banking, occupational health) from one of the merging municipalities or from the new municipality within 549 days of the publication of the law. Window closes 2020-03-02.  
  **Happened** 2019-05-24, 266 days later: Gemeente Hoeksche Waard, HRM- en Salarisapplicatie gemeente Hoeksche Waard. [tenderned:166493](https://www.tenderned.nl/aankondigingen/overzicht/166493)
- **Saw** 2018-08-31: Gemeente Noardeast-Fryslân, Wet van 11 juli 2018 tot samenvoeging van de gemeenten Dongeradeel, Ferwerderadiel en Kollumerland en Nieuwkruisland: new municipality Noardeast-Fryslân from 2019-01-01 (merging: Dongeradeel, Ferwerderadiel, Kollumerland en Nieuwkruisland, Kollumerland). Predicted: a insurance call.. [source](https://zoek.officielebekendmakingen.nl/stb-2018-284.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect one call for competition on TenderNed for each set-up contract of the new municipality (accountant, insurance, HR/payroll/finance system, school transport, telephony, waste collection, banking, occupational health) from one of the merging municipalities or from the new municipality within 549 days of the publication of the law. Window closes 2020-03-02.  
  **Happened** 2018-09-20, 20 days later: DDFK Gemeenten, Aanbesteding Uitgebreide Gevaren Verzekering Gemeenten Dongeradeel, Ferwerderadiel en Kollumerland c.a. (per 01-01-2019 Gemeente Noardeast-Fryslán) en gemeente Dantumadiel. [tenderned:147052](https://www.tenderned.nl/aankondigingen/overzicht/147052)
- **Saw** 2018-08-31: Gemeente Westerkwartier, Wet van 11 juli 2018 tot samenvoeging van de gemeenten Grootegast, Leek, Marum en Zuidhorn en een deel van het grondgebied van de gemeente Winsum: new municipality Westerkwartier from 2019-01-01 (merging: Grootegast, Leek, Marum, Zuidhorn). Predicted: a insurance call.. [source](https://zoek.officielebekendmakingen.nl/stb-2018-280.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect one call for competition on TenderNed for each set-up contract of the new municipality (accountant, insurance, HR/payroll/finance system, school transport, telephony, waste collection, banking, occupational health) from one of the merging municipalities or from the new municipality within 549 days of the publication of the law. Window closes 2020-03-02.  
  **Happened** 2019-10-10, 405 days later: Gemeente Westerkwartier, Aansprakelijkheidsverzekering per 1 januari 2020. [tenderned:177462](https://www.tenderned.nl/aankondigingen/overzicht/177462)
- **Saw** 2022-07-18: Gemeente Voorne aan Zee, Wet van 14 juli 2022, houdende samenvoeging van de gemeenten Brielle, Hellevoetsluis en Westvoorne: new municipality Voorne aan Zee from 2023-01-01 (merging: Brielle, Hellevoetsluis, Westvoorne). Predicted: a accountant (audit of the accounts) call.. [source](https://zoek.officielebekendmakingen.nl/stb-2022-307.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect one call for competition on TenderNed for each set-up contract of the new municipality (accountant, insurance, HR/payroll/finance system, school transport, telephony, waste collection, banking, occupational health) from one of the merging municipalities or from the new municipality within 549 days of the publication of the law. Window closes 2024-01-18.  
  **Happened** 2022-09-01, 45 days later: Gemeente Hellevoetsluis, Accountantsdiensten Voorne aan Zee. [tenderned:270895](https://www.tenderned.nl/aankondigingen/overzicht/270895)

Signals with no tender (false alarms): 2016-03-30 Gemeente Meierijstad; 2018-08-31 Gemeente Hoeksche Waard; 2018-08-31 Gemeente Vijfheerenlanden.
Tenders with no signal (misses): [ted:674583-2026](https://ted.europa.eu/en/notice/-/detail/674583-2026) 2026-10-01; [tenderned:442330](https://www.tenderned.nl/aankondigingen/overzicht/442330) 2026-10-01; [ted:668562-2026](https://ted.europa.eu/en/notice/-/detail/668562-2026) 2026-09-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-04 to 2026-10-01; plus lab/corpus_extra/w4oc-nl-tenderned-calls.jsonl (72890 tenders). Thresholds: lab/bench.py, top of file.
