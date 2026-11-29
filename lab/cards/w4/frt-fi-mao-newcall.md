# PARTIAL: Finland: Market Court annuls an award and orders a new competition

**Idea.** When the Market Court finds the call documents unlawful, the buyer cannot fix it by re-scoring: it must publish the purchase again.
**Rule.** If the Finnish Market Court annuls an award and says the error can only be corrected by a new competition, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings (markkinaoikeus.fi 2025-26; Finlex 2021-24)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.61 (95% interval 1.14 to 2.26) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 87 in the file, 73 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 62%: 45 of 73 (95% interval 50% to 72%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 62%; n=73) |
| Baseline 2: matched organisations without the signal | 7.1% (161 control organisations) |
| Same organisations, same length of time just before the signal | 68% |
| Lift over random days | 1.61 (95% interval 1.14 to 2.26) |
| Lift over matched organisations | 7.98 (95% interval 3.55 to 17.93) |
| Lead time (signal to tender) | median 126.0 days; middle half 81.0 to 216.0; 98% at least 30 days ahead (n=45) |
| Real tenders in scope | 21311; caught 130 (0.6%); missed 21181 |
| Of those in Viran's dataset | 477 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 82 | 37% (30) | 0.4% (85 of 21311) | 1.52 |
| balanced | 365 | 73 | 62% (45) | 0.6% (130 of 21311) | 1.61 |
| wide | 540 | 64 | 64% (41) | 0.8% (160 of 21311) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 73 scoreable signals (need 30)
- PASS **hit rate**: 62%, 95% interval 50% to 72% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.61 (95% interval 1.14 to 2.26) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.98 (95% interval 3.55 to 17.93) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-20: before 67% (35 of 52), after 48% (10 of 21)

## Leakage
- Signals with any linked tender: 50. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-20: before 67% (35 of 52), after 48% (10 of 21). Holds.

## Organisations
- 63 organisations in the signals, 63 found as buyers in the corpus (30 exact name, 10 by name inside name, 0 by key words, 23 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-09: Kouvolan kaupunki, court orders a new competition (defect in the call documents): liikennemerkkien ja niihin liittyvien tarvikkeiden yhden toimittajan puitejärjestelyn hankinnasta (MAO:49/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/49)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can only be corrected by a new competition, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2022-02-09.  
  **Happened** 2021-04-01, 51 days later: Kouvolan kaupunki, Kouvolan kaupungin liikennemerkkien hankinta 2021-2023. [hilma:first-O50883-69556](https://www.hankintailmoitukset.fi/fi/public/procurement/50883/notice/69556/overview)
- **Saw** 2021-03-03: VR-Yhtymä Oy, court orders a new competition (defect in the call documents): Revenue Management System -järjestelmän (jäljempänä myös RMS-järjestelmä) hankinnasta (MAO:75/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/75)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can only be corrected by a new competition, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2022-03-03.  
  **Happened** 2021-07-07, 126 days later: VR-Yhtymä Oy, Revenue Management System. [ted:343925-2021](https://ted.europa.eu/en/notice/-/detail/343925-2021)
- **Saw** 2021-08-10: Kajaanin kaupunki / Kainuun kuntien hankintarengas, court orders a new competition (defect in the call documents): kuntien vesilaitosten, ympäristöterveydenhuollon ja uimahallien laboratorionäytteiden analysointipalveluhankinnasta (MAO:196/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/196)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can only be corrected by a new competition, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2022-08-10.  
  **Happened** 2021-10-30, 81 days later: Kajaanin kaupunki, Laboratorionäytteiden analyysipalvelut vuosille 2022 - 2025. [hilma:first-O57226-85063](https://www.hankintailmoitukset.fi/fi/public/procurement/57226/notice/85063/overview)
- **Saw** 2023-11-17: HUS-yhtymä, court orders a new competition (defect in the call documents): inkontinenssituotteiden hankinnasta (MAO:536/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/536)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can only be corrected by a new competition, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2024-11-16.  
  **Happened** 2024-06-20, 216 days later: HUS-yhtymä, Inkontinenssituotteiden hankinta koti- ja laitosjakeluun. [ted:365799-2024](https://ted.europa.eu/en/notice/-/detail/365799-2024)
- **Saw** 2024-11-20: Kangasalan kaupunki, court orders a new competition (defect in the call documents): Kangasalan kaupungin rakennusautomaatiotöitä koskevasta rakennusurakasta (MAO:656/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/656)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can only be corrected by a new competition, expect a new call from the same buyer for the same object (its distinctive words in the title or description) within 365 days. Window closes 2025-11-20.  
  **Happened** 2025-09-02, 286 days later: Kangasalan kaupunki, Kirkkoharjun koulun peruskorjaushankkeen lämmitys-, vesi-, viemäri-, ilmanvaihto-, jäähdytys- ja automaatiojärjestelmien suunnittelu. [ted:572307-2025](https://ted.europa.eu/en/notice/-/detail/572307-2025)

Signals with no tender (false alarms): 2025-03-24 Lapin hyvinvointialue (MAO:161/2025); 2025-10-01 HUS-yhtymä (MAO:520/2025); 2023-06-21 Kemin kaupunki (MAO:293/2023).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825522-2026](https://ted.europa.eu/en/notice/-/detail/825522-2026) 2026-11-27; [ted:825617-2026](https://ted.europa.eu/en/notice/-/detail/825617-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-hilma-calls-all.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
