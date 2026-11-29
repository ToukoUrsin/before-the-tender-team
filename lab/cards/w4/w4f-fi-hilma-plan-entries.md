# PARTIAL: Finland: a planned-procurement entry on Hilma, then the buyer's call

**Idea.** A Finnish buyer that lists a purchase among its planned procurements on Hilma has decided to buy, so its call follows.
**Rule.** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Hilma (hankintailmoitukset.fi): planned procurement entries (Suunnitellut hankinnat), the buyers' own advance list

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.25 (95% interval 1.16 to 1.35) over a baseline of 54%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.28 (95% interval 1.19 to 1.39) over a baseline of 53%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1296 in the file, 864 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 586 of 864 (95% interval 65% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 54% (organisation level; after the signal: 68%; n=864) |
| Baseline 2: matched organisations without the signal | 53% (218 control organisations) |
| Same organisations, same length of time just before the signal | 59% |
| Lift over random days | 1.25 (95% interval 1.16 to 1.35) |
| Lift over matched organisations | 1.28 (95% interval 1.19 to 1.39) |
| Lead time (signal to tender) | median 49.0 days; middle half 11.0 to 102.0; 61% at least 30 days ahead (n=586) |
| Real tenders in scope | 13130; caught 2463 (19%); missed 10667 |
| Of those in Viran's dataset | 402 in scope, 125 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1108 | 59% (650) | 13% (1731 of 13130) | 1.36 |
| balanced | 365 | 864 | 68% (586) | 19% (2463 of 13130) | 1.25 |
| wide | 540 | 650 | 77% (502) | 24% (3174 of 13130) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 864 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 65% to 71% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.25 (95% interval 1.16 to 1.35) over a baseline of 54%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.28 (95% interval 1.19 to 1.39) over a baseline of 53%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-20: before 68% (409 of 605), after 68% (177 of 259)

## Leakage
- Signals with any linked tender: 865. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 81 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-20: before 68% (409 of 605), after 68% (177 of 259). Holds.

## Organisations
- 75 organisations in the signals, 71 found as buyers in the corpus (36 exact name, 0 by name inside name, 0 by key words, 35 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-19: Kansaneläkelaitos, Hilma planned procurement: Arkkitehti- ja sisustussuunnittelun puitesopimus. [source](https://www.hankintailmoitukset.fi/fi/public/plan/111)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2025-02-18.  
  **Happened** 2024-05-31, 102 days later: Kansaneläkelaitos, Sisäilmakonsultointipalvelun hankinta Kelan kiinteistöpalveluihin. [hilma:P7877](https://www.hankintailmoitukset.fi/fi/public/procedure/7877/enotice/10460/)
- **Saw** 2024-03-20: Kanta-Hämeen hyvinvointialue, Hilma planned procurement: C-kaaren hankinta Kanta-Hämeen hyvinvointialueen leikkaus-ja toimenpideosastolle. [source](https://www.hankintailmoitukset.fi/fi/public/plan/173)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2025-03-20.  
  **Happened** 2024-03-24, 4 days later: Kanta-Hämeen hyvinvointialue, Ahveniston sairaalaan (Assi) hankinta suoradigitaalisesta mammografialaitteesta varustettuna tomosynteesikuvantamisella, biopsiayksiköllä ja varjoainemammografiavalmiudella. [hilma:P5826](https://www.hankintailmoitukset.fi/fi/public/procedure/5826/enotice/7370/)
- **Saw** 2024-04-12: Terveyden ja hyvinvoinnin laitos, Hilma planned procurement: Laboratoriotarvikkeet. [source](https://www.hankintailmoitukset.fi/fi/public/plan/183)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2025-04-12.  
  **Happened** 2024-10-29, 200 days later: Terveyden ja hyvinvoinnin laitos, Oikeuslääkintäyksikön kasettitulostimien muste-ja näytekasetit. [hilma:O103298](https://www.hankintailmoitukset.fi/fi/public/procurement/103298/notice/150463/overview)
- **Saw** 2024-04-27: Pohjois-Pohjanmaan hyvinvointialue, Hilma planned procurement: Ortopedian ja traumatologian tarvikkeet: Selkärangan implantit ja fiksaatiojärjestelmät. [source](https://www.hankintailmoitukset.fi/fi/public/plan/214)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2025-04-27.  
  **Happened** 2024-05-08, 11 days later: Pohjois-Pohjanmaan hyvinvointialue, Hengityksenhoidon tarvikkeet. [ted:272270-2024](https://ted.europa.eu/en/notice/-/detail/272270-2024)
- **Saw** 2025-10-15: Päijät-Hämeen hyvinvointialue, Hilma planned procurement: Radiologian lääkärityövoiman vuokraaminen. [source](https://www.hankintailmoitukset.fi/fi/public/plan/884)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2026-10-15.  
  **Happened** 2025-12-03, 49 days later: Päijät-Hämeen hyvinvointialue, Yhteisöllisen asumisen palvelut ikääntyneille. [ted:802092-2025](https://ted.europa.eu/en/notice/-/detail/802092-2025)

Signals with no tender (false alarms): 2024-01-02 Lahden kaupunki; 2024-07-01 Pohjois-Pohjanmaan hyvinvointialue; 2025-02-28 Hansel Oy.
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-first-2021.jsonl (70288 tenders). Thresholds: lab/bench.py, top of file.
