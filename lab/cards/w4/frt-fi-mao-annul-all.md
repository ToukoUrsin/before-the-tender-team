# PARTIAL: Finland: Market Court annuls a procurement award (all annulments, 2021-2026)

**Idea.** When the Market Court annuls an award, the buyer has to redo the purchase; in part of the cases that means a new call.
**Rule.** If the Finnish Market Court annuls a buyer's award or bans the contract, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings (markkinaoikeus.fi 2025-26; Finlex 2021-24)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.57 (95% interval 1.15 to 2.13) over a baseline of 32%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 156 in the file, 125 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 63 of 125 (95% interval 42% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 50%; n=125) |
| Baseline 2: matched organisations without the signal | 4.8% (216 control organisations) |
| Same organisations, same length of time just before the signal | 64% |
| Lift over random days | 1.57 (95% interval 1.15 to 2.13) |
| Lift over matched organisations | 9.77 (95% interval 4.53 to 21.07) |
| Lead time (signal to tender) | median 121.0 days; middle half 61.0 to 196.0; 94% at least 30 days ahead (n=63) |
| Real tenders in scope | 28635; caught 192 (0.7%); missed 28443 |
| Of those in Viran's dataset | 621 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 147 | 33% (48) | 0.4% (129 of 28635) | 1.74 |
| balanced | 365 | 125 | 50% (63) | 0.7% (192 of 28635) | 1.57 |
| wide | 540 | 106 | 55% (58) | 0.8% (229 of 28635) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 125 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 42% to 59% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.57 (95% interval 1.15 to 2.13) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.77 (95% interval 4.53 to 21.07) over a baseline of 4.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-16: before 54% (47 of 87), after 42% (16 of 38)

## Leakage
- Signals with any linked tender: 76. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-16: before 54% (47 of 87), after 42% (16 of 38). Holds.

## Organisations
- 105 organisations in the signals, 103 found as buyers in the corpus (46 exact name, 15 by name inside name, 0 by key words, 42 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-12: Hyrynsalmen kunta, court orders a new competition (defect in the call documents): Hyrynsalmen kunnan hoidossa olevien asemakaavateiden, yksityisteiden, piha- ja paikoitusalueiden sekä muiden alueiden talvikunnossapitoa koskevasta palveluhankinnasta (MAO:13/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/13)  
  **Predicted** If the Finnish Market Court annuls a buyer's award or bans the contract, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2022-01-12.  
  **Happened** 2021-10-03, 264 days later: Hyrynsalmen kunta, Hyrynsalmen tiestön ja alueiden talvikunnossapidon alueurakka. [hilma:first-O58687-82720](https://www.hankintailmoitukset.fi/fi/public/procurement/58687/notice/82720/overview)
- **Saw** 2021-03-08: Istekki Oy, court orders a new competition (defect in the call documents): tietoverkon laitteita sekä niihin liittyviä tuki- ja asiantuntijapalveluita koskevasta tavarahankinnasta (MAO:77/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/77)  
  **Predicted** If the Finnish Market Court annuls a buyer's award or bans the contract, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2022-03-08.  
  **Happened** 2021-05-07, 60 days later: Istekki Oy, Tietoverkon laitteet. [ted:227767-2021](https://ted.europa.eu/en/notice/-/detail/227767-2021)
- **Saw** 2024-01-15: Helsingin kaupunki, court orders a new competition (defect in the call documents): Helsingin kaupunkiympäristön yleisten alueiden kaupunkikalusteita koskevasta tavarahankinnasta (MAO:24/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/24)  
  **Predicted** If the Finnish Market Court annuls a buyer's award or bans the contract, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2025-01-14.  
  **Happened** 2024-02-17, 33 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Toteutussuunnittelu: Yleisten alueiden ympäristösuunnittelu- ja asiantuntijapalvelu. [hilma:first-P4570-5657](https://www.hankintailmoitukset.fi/fi/public/procedure/4570/enotice/5657/)
- **Saw** 2024-09-05: Sansia Oy, court orders a new competition (defect in the call documents): lääkeannosteluautomaattipalvelun hankinnasta (MAO:489/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/489)  
  **Predicted** If the Finnish Market Court annuls a buyer's award or bans the contract, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2025-09-05.  
  **Happened** 2025-03-18, 194 days later: Sansia Oy, Lääkeannosteluautomaatit, Pohjois-Savon hyvinvointialue. [ted:174161-2025](https://ted.europa.eu/en/notice/-/detail/174161-2025)
- **Saw** 2025-02-11: HUS-yhtymä, court orders a new competition (defect in the call documents): työnohjauspalvelujen hankinnasta (MAO:81/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao81-2025/)  
  **Predicted** If the Finnish Market Court annuls a buyer's award or bans the contract, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2026-02-11.  
  **Happened** 2025-06-12, 121 days later: HUS-yhtymä, Työnohjauspalveluiden hankinta. [hilma:first-P17503-26029](https://www.hankintailmoitukset.fi/fi/public/procedure/17503/enotice/26029/)

Signals with no tender (false alarms): 2025-02-27 Kurikan kaupunki (MAO:111/2025); 2025-10-29 Pelkosenniemen kunta (MAO:591/2025); 2023-08-23 Turun kaupunki (MAO:382/2023).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-hilma-calls-all.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
