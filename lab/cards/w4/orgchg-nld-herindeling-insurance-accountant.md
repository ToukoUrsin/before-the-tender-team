# PARTIAL: Netherlands: a merger law founds a new municipality -> insurance and accountant calls for the new body

**Idea.** The two kit items that carry the Dutch result: the insurance of the new municipality is tendered within weeks of the law, by a predecessor in the future name; the accountant about three months after the merger date.
**Rule.** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for competition on TenderNed for the insurance of the new municipality and one for its accountant, from one of the merging municipalities or from the new municipality, within 549 days of the publication of the law.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Staatsblad (officielebekendmakingen.nl), SRU search on titles with samenvoeging / herindeling / splitsing

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.86 (95% interval 1.16 to 2.99) over a baseline of 37%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 36 in the file, 36 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 25 of 36 (95% interval 53% to 82%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 69%; n=36) |
| Baseline 2: matched organisations without the signal | 31% (68 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 1.86 (95% interval 1.16 to 2.99) |
| Lift over matched organisations | 2.18 (95% interval 1.29 to 3.67) |
| Lead time (signal to tender) | median 154.0 days; middle half 38.0 to 233.0; 84% at least 30 days ahead (n=25) |
| Real tenders in scope | 3188; caught 48 (1.5%); missed 3140 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long after the publication of the law we wait for the kit call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 36 | 61% (22) | 1.2% (40 of 3188) | 2.28 |
| balanced | 549 | 36 | 69% (25) | 1.5% (48 of 3188) | 1.86 |
| wide | 730 | 36 | 78% (28) | 1.6% (51 of 3188) | 1.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 53% to 82% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.86 (95% interval 1.16 to 2.99) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.18 (95% interval 1.29 to 3.67) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 154.0 days (need 30)
- PASS **holds after the cut date**: cut 2018-08-31: before 62% (16 of 26), after 90% (9 of 10)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (8.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2018-08-31: before 62% (16 of 26), after 90% (9 of 10). Holds.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-03-30: Gemeente Meierijstad, Wet van 16 maart 2016 tot samenvoeging van de gemeenten Schijndel, Sint-Oedenrode en Veghel: new municipality Meierijstad from 2017-01-01 (merging: Schijndel, Sint-Oedenrode, Veghel). Predicted: a insurance call.. [source](https://zoek.officielebekendmakingen.nl/stb-2016-111.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for competition on TenderNed for the insurance of the new municipality and one for its accountant, from one of the merging municipalities or from the new municipality, within 549 days of the publication of the law. Window closes 2017-09-30.  
  **Happened** 2016-08-31, 154 days later: Gemeente Veghel, Europese aanbesteding aansprakelijkheidsverzekering ten behoeve van gemeente Meierijstad. [tenderned:89051](https://www.tenderned.nl/aankondigingen/overzicht/89051)
- **Saw** 2018-08-31: Gemeente Hoeksche Waard, Wet 11 juli 2018 tot samenvoeging van de gemeenten Binnenmaas, Cromstrijen, Korendijk, Oud-Beijerland en Strijen: new municipality Hoeksche Waard from 2019-01-01 (merging: Binnenmaas, Cromstrijen, Korendijk, Oud-Beijerland, Strijen). Predicted: a insurance call.. [source](https://zoek.officielebekendmakingen.nl/stb-2018-268.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for competition on TenderNed for the insurance of the new municipality and one for its accountant, from one of the merging municipalities or from the new municipality, within 549 days of the publication of the law. Window closes 2020-03-02.  
  **Happened** 2018-10-08, 38 days later: Gemeente Binnenmaas, Aansprakelijkheidsverzekering Gemeente Hoeksche Waard. [tenderned:148514](https://www.tenderned.nl/aankondigingen/overzicht/148514)
- **Saw** 2018-08-31: Gemeente Altena, Wet van 11 juli 2018 tot samenvoeging van de gemeenten Aalburg, Werkendam en Woudrichem: new municipality Altena from 2019-01-01 (merging: Aalburg, Werkendam, Woudrichem). Predicted: a insurance call.. [source](https://zoek.officielebekendmakingen.nl/stb-2018-272.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for competition on TenderNed for the insurance of the new municipality and one for its accountant, from one of the merging municipalities or from the new municipality, within 549 days of the publication of the law. Window closes 2020-03-02.  
  **Happened** 2018-09-10, 10 days later: Gemeente Werkendam, Aansprakelijkheidsverzekering gemeente Altena. [tenderned:146246](https://www.tenderned.nl/aankondigingen/overzicht/146246)
- **Saw** 2018-08-31: Gemeente Het Hogeland, Wet van 11 juli 2018 tot samenvoeging van de gemeenten Bedum, De Marne, Eemsmond en Winsum: new municipality Het Hogeland from 2019-01-01 (merging: Bedum, De Marne, Eemsmond, Winsum). Predicted: a insurance call.. [source](https://zoek.officielebekendmakingen.nl/stb-2018-278.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for competition on TenderNed for the insurance of the new municipality and one for its accountant, from one of the merging municipalities or from the new municipality, within 549 days of the publication of the law. Window closes 2020-03-02.  
  **Happened** 2019-08-27, 361 days later: gemeente Het Hogeland, Brandverzekering ten behoeve van Gemeente Het Hogeland. [tenderned:173610](https://www.tenderned.nl/aankondigingen/overzicht/173610)
- **Saw** 2021-07-22: Gemeente Maashorst, Wet van 14 juli 2021 tot samenvoeging van de gemeenten Landerd en Uden: new municipality Maashorst from 2022-01-01 (merging: Uden, Landerd). Predicted: a accountant (audit of the accounts) call.. [source](https://zoek.officielebekendmakingen.nl/stb-2021-373.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for competition on TenderNed for the insurance of the new municipality and one for its accountant, from one of the merging municipalities or from the new municipality, within 549 days of the publication of the law. Window closes 2023-01-22.  
  **Happened** 2022-03-12, 233 days later: Gemeente Maashorst, Accountancy gemeente Maashorst 2022-2027. [tenderned:255547](https://www.tenderned.nl/aankondigingen/overzicht/255547)

Signals with no tender (false alarms): 2016-03-30 Gemeente Meierijstad; 2017-03-24 Gemeente Westerwolde; 2018-08-31 Gemeente Noardeast-Fryslân.
Tenders with no signal (misses): [ted:674583-2026](https://ted.europa.eu/en/notice/-/detail/674583-2026) 2026-10-01; [tenderned:442330](https://www.tenderned.nl/aankondigingen/overzicht/442330) 2026-10-01; [ted:668562-2026](https://ted.europa.eu/en/notice/-/detail/668562-2026) 2026-09-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-04 to 2026-10-01; plus lab/corpus_extra/w4oc-nl-tenderned-calls.jsonl (72890 tenders). Thresholds: lab/bench.py, top of file.
