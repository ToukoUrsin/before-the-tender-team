# PARTIAL: Finland: Market Court annuls a procurement award (sensitivity check: only rulings whose object was read cleanly)

**Idea.** When the Finnish Market Court annuls an award, the buyer has to run the purchase again, so a new call for the same object follows.
**Rule.** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings: the court's own archive (markkinaoikeus.fi, 2025 on) and the same rulings on Finlex, the state's legal database (2021 to 2024, which the court's site no longer holds)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.39 (95% interval 1.17 to 1.66) over a baseline of 49%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 211 in the file, 196 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 134 of 196 (95% interval 62% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 49% (organisation level; after the signal: 68%; n=196) |
| Baseline 2: matched organisations without the signal | 32% (293 control organisations) |
| Same organisations, same length of time just before the signal | 54% |
| Lift over random days | 1.39 (95% interval 1.17 to 1.66) |
| Lift over matched organisations | 2.15 (95% interval 1.72 to 2.70) |
| Lead time (signal to tender) | median 68.0 days; middle half 18.0 to 109.0; 70% at least 30 days ahead (n=134) |
| Real tenders in scope | 17111; caught 1169 (6.8%); missed 15942 |
| Of those in Viran's dataset | 630 in scope, 32 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 201 | 52% (104) | 3.4% (588 of 17111) | 1.38 |
| balanced | 240 | 196 | 68% (134) | 6.8% (1169 of 17111) | 1.39 |
| wide | 365 | 181 | 71% (128) | 9.3% (1600 of 17111) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 196 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 62% to 74% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.39 (95% interval 1.17 to 1.66) over a baseline of 49%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.15 (95% interval 1.72 to 2.70) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 68.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-27: before 76% (104 of 137), after 51% (30 of 59)

## Leakage
- Signals with any linked tender: 149. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-27: before 76% (104 of 137), after 51% (30 of 59). Holds.

## Organisations
- 138 organisations in the signals, 135 found as buyers in the corpus (121 exact name, 13 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-20: Keski-Suomen sairaanhoitopiirin kuntayhtymä, Annulled: Sairaala Novan roska- ja jäteastioiden tavarahankinnasta | keywords: Keski-Suomen sairaanhoitopiirin kuntayhtymä – Sairaala Novan roska- ja jäteastiat – julkinen hankinta – epäselvä tarjouspyyntö – tarjouksen tarjouspyynnön mukaisuus (MAO:119/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/119)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2021-12-16.  
  **Happened** 2021-10-20, 183 days later: Keski-Suomen sairaanhoitopiirin kuntayhtymä, Keski-Suomen sairaanhoitopiirin jätehuoltopalvelut. [ted:533337-2021](https://ted.europa.eu/en/notice/-/detail/533337-2021)
- **Saw** 2022-02-25: Joensuun kaupungin alainen Pohjois-Karjalan hankintatoimi, Annulled: Lieksan kaupungin koulu- ja kimppakyytikuljetuksia koskevasta yhteishankinnasta | keywords: julkinen hankinta – tarjoajan sulkeminen tarjouskilpailusta – harkinnanvarainen poissulkemisperuste – tarjoajan soveltuvuus (MAO:H55/2022). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2022/H55)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-10-23.  
  **Happened** 2022-03-02, 5 days later: Pohjois-Karjalan hankintatoimi, Toiminnallisen työkyvyn arviointipalvelut, Joensuun kaupunki. [ted:112498-2022](https://ted.europa.eu/en/notice/-/detail/112498-2022)
- **Saw** 2022-10-28: Eurajoen kunta, Annulled: Eurajoen yleisurheilukentän perusparannusurakan hankinnasta | keywords: julkinen hankinta – tarjojajan soveltuvuus – hankintapäätöksen perusteleminen (MAO:H341/2022). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2022/H341)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2023-06-25.  
  **Happened** 2023-01-04, 68 days later: Eurajoen kunta, Eurajoen monitoimihalli. [ted:5602-2023](https://ted.europa.eu/en/notice/-/detail/5602-2023)
- **Saw** 2023-03-13: Lahden kaupunki, Annulled: kunnallisteknisen suunnittelun palveluhankinnasta | keywords: julkinen hankinta – hankinta-asiakirjojen muuttaminen kesken hankintamenettelyn (MAO:115/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/115)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2023-11-08.  
  **Happened** 2023-06-27, 106 days later: Lahden kaupunki, Tarjouspyyntö, kunnallisteknisen suunnittelun puitesopimus 2023-2025 ja optio 2 vuotta. [ted:384153-2023](https://ted.europa.eu/en/notice/-/detail/384153-2023)
- **Saw** 2023-12-04: Varsinais-Suomen hyvinvointialue, Annulled: henkilöstön merkkipäivälahjojen sähköisen palvelun hankinnasta | keywords: julkinen hankinta – referenssit – tarjoajan soveltuvuus – tarjouksen tarjouspyynnön mukaisuus (MAO:565/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/565)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2024-07-31.  
  **Happened** 2023-12-21, 17 days later: Varsinais-Suomen hyvinvointialue, Työnohjauspalvelut Varsinais-Suomen hyvinvointialueelle. [ted:775009-2023](https://ted.europa.eu/en/notice/-/detail/775009-2023)

Signals with no tender (false alarms): 2021-01-12 Hyrynsalmen kunta (MAO:13/2021); 2022-12-09 Kainuun sosiaali- ja terveydenhuollon kuntayhtymä (MAO:H392/2022); 2025-03-20 Suomenlinnan Liikenne Oy (MAO:159/2025).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825487-2026](https://ted.europa.eu/en/notice/-/detail/825487-2026) 2026-11-27; [ted:825522-2026](https://ted.europa.eu/en/notice/-/detail/825522-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row market-court; market-court.md; WRITEUP.md section 3", "n_signals": 70, "hit_rate": 0.17, "median_lead_days": 102, "baseline": null, "verdict": "PARTIAL", "text": "12/70 annulments (17%) followed by a same-buyer same-object new call on TED, median 102 days (range 12-217); defect in the call 7/24 (29%), elsewhere 5/46 (11%)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
