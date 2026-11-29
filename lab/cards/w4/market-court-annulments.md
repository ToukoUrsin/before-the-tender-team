# PARTIAL: Finland: Market Court annuls a procurement award

**Idea.** When the Finnish Market Court annuls an award, the buyer has to run the purchase again, so a new call for the same object follows.
**Rule.** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings: the court's own archive (markkinaoikeus.fi, 2025 on) and the same rulings on Finlex, the state's legal database (2021 to 2024, which the court's site no longer holds)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.37 (95% interval 1.19 to 1.59) over a baseline of 52%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 260 in the file, 240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 171 of 240 (95% interval 65% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 71%; n=240) |
| Baseline 2: matched organisations without the signal | 31% (310 control organisations) |
| Same organisations, same length of time just before the signal | 58% |
| Lift over random days | 1.37 (95% interval 1.19 to 1.59) |
| Lift over matched organisations | 2.28 (95% interval 1.86 to 2.79) |
| Lead time (signal to tender) | median 58.0 days; middle half 15.0 to 100.0; 66% at least 30 days ahead (n=171) |
| Real tenders in scope | 19022; caught 1614 (8.5%); missed 17408 |
| Of those in Viran's dataset | 751 in scope, 53 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 245 | 56% (137) | 4.3% (815 of 19022) | 1.37 |
| balanced | 240 | 240 | 71% (171) | 8.5% (1614 of 19022) | 1.37 |
| wide | 365 | 221 | 74% (163) | 12% (2274 of 19022) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 240 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 65% to 77% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.37 (95% interval 1.19 to 1.59) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.28 (95% interval 1.86 to 2.79) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-02: before 78% (131 of 168), after 56% (40 of 72)

## Leakage
- Signals with any linked tender: 190. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 25 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-02: before 78% (131 of 168), after 56% (40 of 72). Holds.

## Organisations
- 160 organisations in the signals, 156 found as buyers in the corpus (139 exact name, 16 by name inside name, 1 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-01: Sansia Oy, Annulled: pelastuslaitosten sammutus-, säiliö-, säiliösammutus- ja raivausautojen koritöiden hankinnasta | keywords: Sansia Oy – pelastuslaitosten sammutus-, säiliö-, säiliösammutus- ja raivausautojen korityöt – julkinen hankinta – soveltuvuusvaatimusten hyväksyttävyys – hankinnan kohteen määrittele (MAO:H101/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/H101)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-01-27.  
  **Happened** 2021-11-26, 178 days later: Sansia Oy, Sammutus-, säiliö- ja säiliö-sammutusautojen korityöt. [ted:603096-2021](https://ted.europa.eu/en/notice/-/detail/603096-2021)
- **Saw** 2021-06-29: Helsingin kaupunki, Annulled: tulkkauspalvelut Tulka Oy:ltä | keywords: Helsingin kaupunki – tulkkauspalvelut – julkinen hankinta – suorahankinta – kilpailuttamisvelvollisuuden laiminlyöminen (MAO:H132/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/H132)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-02-24.  
  **Happened** 2021-10-05, 98 days later: Vantaan kaupunki, Tulkkauspalveluiden hankinta. [ted:502776-2021](https://ted.europa.eu/en/notice/-/detail/502776-2021)
- **Saw** 2021-08-25: Kansaneläkelaitos, Annulled: Hankinta-asiat Kansaneläkelaitos (jäljempänä myös hankintayksikkö) on ilmoittanut 30.7.2020 julkaistulla käyttöoikeussopimusta koskevalla hankintailmoituksella ja 24.8.2020 julkaistulla korjausilmoitu | keywords: Kansaneläkelaitos – taksimatkat ja palvelut – julkinen hankinta – hankinnasta (MAO:201/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/201)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-04-22.  
  **Happened** 2021-10-22, 58 days later: Kansaneläkelaitos, Ihon sairauksia sairastavien aikuisten sopeutumisvalmennuskurssi. [ted:539563-2021](https://ted.europa.eu/en/notice/-/detail/539563-2021)
- **Saw** 2021-11-11: Salon kaupunki, Annulled: vammaispalvelulain ja sosiaalihuoltolain mukaisten kuljetusten hankinnasta | keywords: Salon kaupunki – vammaispalvelulain ja sosiaalihuoltolain mukaiset kuljetukset – julkinen hankinta – tarjouksen tarjouspyynnön mukaisuus (MAO:H280/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/H280)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-07-09.  
  **Happened** 2021-11-26, 15 days later: Salon kaupunki, Vammaispalvelulain mukaisen henkilökohtaisen avun hankinta. [ted:606663-2021](https://ted.europa.eu/en/notice/-/detail/606663-2021)
- **Saw** 2022-02-25: Joensuun kaupungin alainen Pohjois-Karjalan hankintatoimi, Annulled: Lieksan kaupungin koulu- ja kimppakyytikuljetuksia koskevasta yhteishankinnasta | keywords: julkinen hankinta – tarjoajan sulkeminen tarjouskilpailusta – harkinnanvarainen poissulkemisperuste – tarjoajan soveltuvuus (MAO:H55/2022). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2022/H55)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-10-23.  
  **Happened** 2022-03-02, 5 days later: Pohjois-Karjalan hankintatoimi, Toiminnallisen työkyvyn arviointipalvelut, Joensuun kaupunki. [ted:112498-2022](https://ted.europa.eu/en/notice/-/detail/112498-2022)

Signals with no tender (false alarms): 2021-01-12 Hyrynsalmen kunta (MAO:13/2021); 2022-12-16 Helsingin ja Uudenmaan Sairaanhoitopiirin kuntayhtymä (MAO:H412/2022); 2025-03-24 Helsingin kaupunki (MAO:153/2025).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row market-court; market-court.md; WRITEUP.md section 3", "n_signals": 70, "hit_rate": 0.17, "median_lead_days": 102, "baseline": null, "verdict": "PARTIAL", "text": "12/70 annulments (17%) followed by a same-buyer same-object new call on TED, median 102 days (range 12-217); defect in the call 7/24 (29%), elsewhere 5/46 (11%)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
