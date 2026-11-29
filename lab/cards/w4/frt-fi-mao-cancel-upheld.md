# PARTIAL: Finland: Market Court upholds the buyer's decision to cancel a procurement

**Idea.** The buyer cancelled the tender, a bidder appealed, the court dismissed the appeal: the need is still there and the buyer must publish again.
**Rule.** If the Finnish Market Court dismisses an appeal against a buyer's decision to cancel (keskeyttää) a procurement, expect a new call from the same buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings (markkinaoikeus.fi 2025-26; Finlex 2021-24)

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 2.47 (95% interval 0.82 to 7.38) over a baseline of 15%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 12.14 (95% interval 1.15 to 128.73) over a baseline of 1.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 29 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 8 of 20 (95% interval 22% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 40%; n=20) |
| Baseline 2: matched organisations without the signal | 1.0% (69 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 2.47 (95% interval 0.82 to 7.38) |
| Lift over matched organisations | 12.14 (95% interval 1.15 to 128.73) |
| Lead time (signal to tender) | median 70.5 days; middle half 36.0 to 180.0; 75% at least 30 days ahead (n=8) |
| Real tenders in scope | 14291; caught 21 (0.1%); missed 14270 |
| Of those in Viran's dataset | 280 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 25 | 32% (8) | 0.1% (15 of 14291) | 2.30 |
| balanced | 365 | 20 | 40% (8) | 0.1% (21 of 14291) | 2.47 |
| wide | 540 | 15 | 53% (8) | 0.2% (24 of 14291) | 2.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 22% to 61% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.47 (95% interval 0.82 to 7.38) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 12.14 (95% interval 1.15 to 128.73) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-24: before 20% (2 of 10), after 60% (6 of 10)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-24: before 20% (2 of 10), after 60% (6 of 10). Holds.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 11 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-14: Suomen riistakeskus, appeal against the cancellation of the procurement dismissed: erikoisviljelysten suojaukseen tarkoitettua metallista riista-aitaa koskevasta tavarahankinnasta (MAO:68/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/68)  
  **Predicted** If the Finnish Market Court dismisses an appeal against a buyer's decision to cancel (keskeyttää) a procurement, expect a new call from the same buyer for the same object within 365 days. Window closes 2024-02-14.  
  **Happened** 2023-02-28, 14 days later: Suomen riistakeskus, Erikoisviljelysten suojaukseen tarkoitettu sähköinen hirviaita. [hilma:2023-121542](https://www.hankintailmoitukset.fi/fi/public/procurement/83579/notice/121542/overview)
- **Saw** 2024-05-24: Heinolan vuokra-asunnot Oy, appeal against the cancellation of the procurement dismissed: rivitalojen lämmitystapamuutoksia koskevasta rakennusurakasta (MAO:300/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/300)  
  **Predicted** If the Finnish Market Court dismisses an appeal against a buyer's decision to cancel (keskeyttää) a procurement, expect a new call from the same buyer for the same object within 365 days. Window closes 2025-05-24.  
  **Happened** 2024-07-05, 42 days later: Heinolan vuokra-asunnot Oy, Rivitalojen lämmitystapamuutokset: maalämpö 6 kpl ja ilmavesilämpöpumppu 2 kpl. [hilma:2024-147859](https://www.hankintailmoitukset.fi/fi/public/procurement/101275/notice/147859/overview)
- **Saw** 2024-06-28: Rovaniemen kaupunki, appeal against the cancellation of the procurement dismissed: puistojen sekä virkistys- ja liikunta-alueiden kunnossapitourakasta (MAO:391/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/391)  
  **Predicted** If the Finnish Market Court dismisses an appeal against a buyer's decision to cancel (keskeyttää) a procurement, expect a new call from the same buyer for the same object within 365 days. Window closes 2025-06-28.  
  **Happened** 2024-12-21, 176 days later: Rovaniemen kaupunki, Rovaniemen puistojen sekä virkistys- ja liikunta-alueiden kunnossapitourakka 2025-2029. [hilma:first-P12834-18470](https://www.hankintailmoitukset.fi/fi/public/procedure/12834/enotice/18470/)
- **Saw** 2025-06-19: Tampereen kaupunki, appeal against the cancellation of the procurement dismissed: taajamatraktorin tavarahankinnasta (MAO:323/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao323-2025/)  
  **Predicted** If the Finnish Market Court dismisses an appeal against a buyer's decision to cancel (keskeyttää) a procurement, expect a new call from the same buyer for the same object within 365 days. Window closes 2026-06-19.  
  **Happened** 2025-07-07, 18 days later: Tampereen kaupunki, Taajamatraktori. [hilma:2025-158893](https://www.hankintailmoitukset.fi/fi/public/procurement/109949/notice/158893/overview)
- **Saw** 2025-09-29: Lahden kaupunki, appeal against the cancellation of the procurement dismissed: maanteitse tapahtuvan joukkoliikennepalvelun hankinnasta (MAO:509/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao509-2025/)  
  **Predicted** If the Finnish Market Court dismisses an appeal against a buyer's decision to cancel (keskeyttää) a procurement, expect a new call from the same buyer for the same object within 365 days. Window closes 2026-09-29.  
  **Happened** 2026-04-09, 192 days later: Lahden kaupunki, Ympäristömeludirektiivin mukainen katu-, tie- ja ratameluselvitys Lahdessa 2027. [hilma:2026-046092](https://www.hankintailmoitukset.fi/fi/public/procedure/30737/enotice/46092/)

Signals with no tender (false alarms): 2025-06-05 Jyväskylän kaupunki (MAO:300/2025); 2021-06-23 Senaatti-kiinteistöt (MAO:171/2021); 2023-03-21 Kangasalan kaupunki (MAO:126/2023).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825401-2026](https://ted.europa.eu/en/notice/-/detail/825401-2026) 2026-11-27; [ted:825617-2026](https://ted.europa.eu/en/notice/-/detail/825617-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-hilma-calls-all.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
