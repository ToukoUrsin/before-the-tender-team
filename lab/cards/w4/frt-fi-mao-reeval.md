# PARTIAL: Finland: Market Court annuls an award and orders a new evaluation (control class)

**Idea.** Control: the court annulled the award but only the scoring was wrong, so the buyer may re-evaluate the tenders it already has.
**Rule.** If the Finnish Market Court annuls an award and says the error can be corrected by a new evaluation of the tenders, a new call from the same buyer for the same object within 365 days is NOT required (measured as the control class).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings (markkinaoikeus.fi 2025-26; Finlex 2021-24)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.36 (95% interval 0.71 to 2.60) over a baseline of 28%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 49 in the file, 36 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 14 of 36 (95% interval 25% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 39%; n=36) |
| Baseline 2: matched organisations without the signal | 7.2% (103 control organisations) |
| Same organisations, same length of time just before the signal | 66% |
| Lift over random days | 1.36 (95% interval 0.71 to 2.60) |
| Lift over matched organisations | 4.68 (95% interval 1.50 to 14.61) |
| Lead time (signal to tender) | median 71.0 days; middle half 45.0 to 156.0; 86% at least 30 days ahead (n=14) |
| Real tenders in scope | 16281; caught 39 (0.2%); missed 16242 |
| Of those in Viran's dataset | 407 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 45 | 31% (14) | 0.2% (29 of 16281) | 1.77 |
| balanced | 365 | 36 | 39% (14) | 0.2% (39 of 16281) | 1.36 |
| wide | 540 | 28 | 46% (13) | 0.3% (45 of 16281) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 25% to 55% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.36 (95% interval 0.71 to 2.60) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.68 (95% interval 1.50 to 14.61) over a baseline of 7.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-27: before 40% (10 of 25), after 36% (4 of 11)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (7.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-27: before 40% (10 of 25), after 36% (4 of 11). Holds.

## Organisations
- 40 organisations in the signals, 38 found as buyers in the corpus (22 exact name, 1 by name inside name, 0 by key words, 15 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-22: HUS-yhtymä, court orders a new evaluation of the same tenders: kotikäyttöön soveltuvien korkean ja erittäin korkean riskin painehaavapatjojen yhteishankinnasta (MAO:381/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/381)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can be corrected by a new evaluation of the tenders, a new call from the same buyer for the same object within 365 days is NOT required (measured as the control class). Window closes 2024-08-21.  
  **Happened** 2023-10-03, 42 days later: HUS-yhtymä, HUS Apuvälinekeskus - Kotikäyttöön tarkoitetut sähkötoimiset sängyt sekä vuodepöydät ja lisäpalvelut (osto, vuokra). [hilma:first-P458-477](https://www.hankintailmoitukset.fi/fi/public/procedure/458/enotice/477/)
- **Saw** 2024-06-19: Ilmajoen kunta, court orders a new evaluation of the same tenders: Koskenkorvan koulun KVR-urakasta (MAO:360/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/360)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can be corrected by a new evaluation of the tenders, a new call from the same buyer for the same object within 365 days is NOT required (measured as the control class). Window closes 2025-06-19.  
  **Happened** 2024-11-13, 147 days later: Ilmajoen kunta, Koskenkorvan koulu, Ilmajoki. [hilma:first-P10717-15143](https://www.hankintailmoitukset.fi/fi/public/procedure/10717/enotice/15143/)
- **Saw** 2024-12-10: Oulun Ammattikorkeakoulu Oy, court orders a new evaluation of the same tenders: nestekromatografimassaspektrometri-LC-MS-laitteistokokonaisuuden hankinnasta (MAO:699/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/699)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can be corrected by a new evaluation of the tenders, a new call from the same buyer for the same object within 365 days is NOT required (measured as the control class). Window closes 2025-12-10.  
  **Happened** 2025-02-06, 58 days later: Oulun Ammattikorkeakoulu Oy, Nestekromatografimassaspektrometri LC-MS. [hilma:2025-153423](https://www.hankintailmoitukset.fi/fi/public/procurement/105647/notice/153423/overview)
- **Saw** 2025-04-14: Satakunnan hyvinvointialue, court orders a new evaluation of the same tenders: rekrytointijärjestelmän palveluhankinnasta (MAO:200/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao200-2025/)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can be corrected by a new evaluation of the tenders, a new call from the same buyer for the same object within 365 days is NOT required (measured as the control class). Window closes 2026-04-14.  
  **Happened** 2025-04-29, 15 days later: Satakunnan hyvinvointialue, Sijaisrekrytointijärjestelmä. [ted:275319-2025](https://ted.europa.eu/en/notice/-/detail/275319-2025)
- **Saw** 2025-11-25: Vantaan kaupunki, court orders a new evaluation of the same tenders: perustietotekniikkapalveluiden hankinnasta (MAO:663/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/ma663-2025/)  
  **Predicted** If the Finnish Market Court annuls an award and says the error can be corrected by a new evaluation of the tenders, a new call from the same buyer for the same object within 365 days is NOT required (measured as the control class). Window closes 2026-11-25.  
  **Happened** 2026-05-28, 184 days later: Vantaan kaupunki, Perustietotekniikkapalveluiden hankinta. [ted:364326-2026](https://ted.europa.eu/en/notice/-/detail/364326-2026)

Signals with no tender (false alarms): 2025-02-27 Kurikan kaupunki (MAO:111/2025); 2025-10-29 Pelkosenniemen kunta (MAO:591/2025); 2023-05-23 Väylävirasto (MAO:242/2023).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-hilma-calls-all.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
