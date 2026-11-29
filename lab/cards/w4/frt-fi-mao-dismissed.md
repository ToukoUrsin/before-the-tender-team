# DEAD: Finland: Market Court dismisses a procurement appeal (control class)

**Idea.** Control: the appeal was dismissed, the award stands, no new call is expected.
**Rule.** If the Finnish Market Court dismisses a procurement appeal, a new call from the same buyer for the same object within 365 days is not expected (control class, same source, same join).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings (markkinaoikeus.fi 2025-26; Finlex 2021-24)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.58, interval 0.43 to 0.79, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 322 in the file, 268 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 49 of 268 (95% interval 14% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 18%; n=268) |
| Baseline 2: matched organisations without the signal | 5.1% (271 control organisations) |
| Same organisations, same length of time just before the signal | 61% |
| Lift over random days | 0.58 (95% interval 0.43 to 0.79) |
| Lift over matched organisations | 3.46 (95% interval 1.97 to 6.08) |
| Lead time (signal to tender) | median 124.0 days; middle half 63.0 to 175.0; 92% at least 30 days ahead (n=49) |
| Real tenders in scope | 39143; caught 200 (0.5%); missed 38943 |
| Of those in Viran's dataset | 849 in scope, 15 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 298 | 14% (42) | 0.3% (105 of 39143) | 0.76 |
| balanced | 365 | 268 | 18% (49) | 0.5% (200 of 39143) | 0.58 |
| wide | 540 | 225 | 21% (48) | 0.7% (276 of 39143) | 0.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 268 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 14% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.58 (95% interval 0.43 to 0.79) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.46 (95% interval 1.97 to 6.08) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 124.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-19: before 15% (28 of 187), after 26% (21 of 81)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-19: before 15% (28 of 187), after 26% (21 of 81). Does not hold.

## Organisations
- 166 organisations in the signals, 164 found as buyers in the corpus (90 exact name, 17 by name inside name, 0 by key words, 57 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-21: Pohjois-Pohjanmaan elinkeino-, liikenne- ja ympäristökeskus, appeal dismissed: käyttöoikeussopimuksesta (MAO:121/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/121)  
  **Predicted** If the Finnish Market Court dismisses a procurement appeal, a new call from the same buyer for the same object within 365 days is not expected (control class, same source, same join). Window closes 2022-04-21.  
  **Happened** 2022-01-20, 274 days later: Elinkeino-, liikenne- ja ympäristökeskus, Tarjouskilpailu reittipohjaisista joukkoliikennepalveluista 2022/3/Pohjanmaa . [hilma:first-O63751-90628](https://www.hankintailmoitukset.fi/fi/public/procurement/63751/notice/90628/overview)
- **Saw** 2023-03-03: Sansia Oy, appeal dismissed: Sonkajärven kunnan koulukuljetusten yhteishankinnasta (MAO:104/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/104)  
  **Predicted** If the Finnish Market Court dismisses a procurement appeal, a new call from the same buyer for the same object within 365 days is not expected (control class, same source, same join). Window closes 2024-03-02.  
  **Happened** 2023-04-07, 35 days later: Sansia Oy, Ammattikeittiökoneiden ja -laitteiden huolto- ja korjauspalvelut. [ted:209547-2023](https://ted.europa.eu/en/notice/-/detail/209547-2023)
- **Saw** 2024-11-15: Karstulan kunta, appeal dismissed: Koivurannan teollisuusalueen infran rakentamishankkeen työmaan valvonta- ja rakennuttamistehtävien palveluhankinnasta (MAO:643/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/643)  
  **Predicted** If the Finnish Market Court dismisses a procurement appeal, a new call from the same buyer for the same object within 365 days is not expected (control class, same source, same join). Window closes 2025-11-15.  
  **Happened** 2025-03-19, 124 days later: Karstulan kunta, Koivurannan teollisuusalueen liittymäjärjestelyiden rakentaminen vt13-tiellä ja Rahkapääntien alussa, työmaan valvonta ja rakennuttamistehtävät. [hilma:2025-155243](https://www.hankintailmoitukset.fi/fi/public/procurement/107093/notice/155243/overview)
- **Saw** 2025-04-03: Väylävirasto, appeal dismissed: avustusjäänmurtajan konseptisuunnittelun ja mallikokeiden palveluhankinnasta (MAO:179/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao179-2025/)  
  **Predicted** If the Finnish Market Court dismisses a procurement appeal, a new call from the same buyer for the same object within 365 days is not expected (control class, same source, same join). Window closes 2026-04-03.  
  **Happened** 2025-09-25, 175 days later: Väylävirasto, Hankintakonsultti avustusjäänmurtajan telakkakilpailutukseen. [ted:627745-2025](https://ted.europa.eu/en/notice/-/detail/627745-2025)
- **Saw** 2025-05-06: Jyväskylän kaupunki, appeal dismissed: keskustan päiväkotikoulun rakennusurakasta (MAO:232/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao232-2025/)  
  **Predicted** If the Finnish Market Court dismisses a procurement appeal, a new call from the same buyer for the same object within 365 days is not expected (control class, same source, same join). Window closes 2026-05-06.  
  **Happened** 2025-07-08, 63 days later: Jyväskylän kaupunki, TIPA/Keskustan päiväkotikoulun sähköurakan valvonta. [hilma:2025-158908](https://www.hankintailmoitukset.fi/fi/public/procurement/109960/notice/158908/overview)

Signals with no tender (false alarms): 2025-05-16 Länsi-Uudenmaan hyvinvointialue (MAO:257/2025); 2021-10-21 Finavia Oyj (MAO:219/2021); 2023-11-16 Rajavartiolaitos (MAO:531/2023).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-hilma-calls-all.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
