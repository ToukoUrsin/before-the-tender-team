# PARTIAL: Finland: Market Court annuls a procurement award (tender side: TED plus every Hilma call from 2021)

**Idea.** When the Finnish Market Court annuls an award, the buyer has to run the purchase again, so a new call for the same object follows.
**Rule.** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court procurement rulings: the court's own archive (markkinaoikeus.fi, 2025 on) and the same rulings on Finlex, the state's legal database (2021 to 2024, which the court's site no longer holds)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.23 to 1.59) over a baseline of 56%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 260 in the file, 240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 78%: 188 of 240 (95% interval 73% to 83%) |
| Baseline 1: same organisations, random days away from the signal's own window | 56% (organisation level; after the signal: 78%; n=240) |
| Baseline 2: matched organisations without the signal | 34% (293 control organisations) |
| Same organisations, same length of time just before the signal | 68% |
| Lift over random days | 1.40 (95% interval 1.23 to 1.59) |
| Lift over matched organisations | 2.33 (95% interval 1.93 to 2.82) |
| Lead time (signal to tender) | median 49.5 days; middle half 11.0 to 93.2; 61% at least 30 days ahead (n=188) |
| Real tenders in scope | 30947; caught 2177 (7.0%); missed 28770 |
| Of those in Viran's dataset | 751 in scope, 53 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 245 | 64% (156) | 3.6% (1106 of 30947) | 1.39 |
| balanced | 240 | 240 | 78% (188) | 7.0% (2177 of 30947) | 1.40 |
| wide | 365 | 221 | 80% (176) | 9.9% (3072 of 30947) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 240 scoreable signals (need 30)
- PASS **hit rate**: 78%, 95% interval 73% to 83% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.23 to 1.59) over a baseline of 56%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.33 (95% interval 1.93 to 2.82) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-02: before 83% (140 of 168), after 67% (48 of 72)

## Leakage
- Signals with any linked tender: 205. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 32 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-02: before 83% (140 of 168), after 67% (48 of 72). Holds.

## Organisations
- 160 organisations in the signals, 156 found as buyers in the corpus (139 exact name, 16 by name inside name, 1 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-15: Pääkaupunkiseudun Junakalusto Oy, Annulled: Sm5-junayksiköiden paineilmatuottoyksiköiden peruskunnostuksen palveluhankinnasta | keywords: julkinen hankinta – erityisalojen hankinta – neuvottelumenettely – hankinta-asiakirjojen muuttaminen kesken hankintamenettelyn – hankintamenettelyn vaiheittaisuus – vertailuperusteiden asettaminen (MAO:H75/2022). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2022/H75)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-11-10.  
  **Happened** 2022-09-02, 171 days later: Pääkaupunkiseudun Junakalusto Oy, Pääkaupunkiseudun Junakalusto Oy:n omaisuusvakuutus. [ted:480230-2022](https://ted.europa.eu/en/notice/-/detail/480230-2022)
- **Saw** 2022-05-13: Valtion tieto- ja viestintätekniikkakeskus Valtori, Annulled: pilvipalveluiden hankinnasta | keywords: julkinen hankinta – tarjouspyynnön epäselvyys (MAO:H151/2022). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2022/H151)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2023-01-08.  
  **Happened** 2022-07-01, 49 days later: Valtion tieto- ja viestintätekniikkakeskus Valtori, Yhteiskehittämisen alusta. [ted:354288-2022](https://ted.europa.eu/en/notice/-/detail/354288-2022)
- **Saw** 2023-03-13: Lahden kaupunki, Annulled: kunnallisteknisen suunnittelun palveluhankinnasta | keywords: julkinen hankinta – hankinta-asiakirjojen muuttaminen kesken hankintamenettelyn (MAO:115/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/115)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2023-11-08.  
  **Happened** 2023-03-24, 11 days later: Lahden kaupunki, Lahden Kisapuiston pääkatsomo, työmaavalvonnan ja rakennuttamisen asiantuntijapalvelut. [hilma:2023-123931](https://www.hankintailmoitukset.fi/fi/public/procurement/85117/notice/123931/overview)
- **Saw** 2023-03-28: HUS-yhtymä (aiemmin Helsingin ja Uudenmaan Sairaanhoitopiirin kuntayhtymä), Annulled: Siltasairaalaan 28 älylääkekaappia, niihin tarvittavat tietojärjestelmät ja integraatiot sekä niiden huollon ja ylläpidon Becton Dickinson Finland Oy:ltä | keywords: julkinen hankinta – suorahankinta (MAO:135/2023). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2023/135)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2023-11-23.  
  **Happened** 2023-03-31, 3 days later: HUS-yhtymä, Transrektaalinen ultraäänilaite (TRUS) Peijaksen sairaalan urologiaan. [hilma:2023-124856](https://www.hankintailmoitukset.fi/fi/public/procurement/85702/notice/124856/overview)
- **Saw** 2024-03-06: Väylävirasto, Annulled: järjestyksenvalvonta- ja vartiointipalveluita liikennejärjestelmässä koskevasta liitteen C kohdan 12 mukaisesta palveluhankinnasta | keywords: julkinen hankinta – tarjouspyynnössä asetettujen edellytysten hyväksyttävyys – määräaika tarjousten jättämiselle (MAO:129/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/129)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2024-11-01.  
  **Happened** 2024-06-06, 92 days later: Väylävirasto, Järjestyksenvalvonta- ja vartiointipalvelut liikennejärjestelmässä - puitejärjestely. [ted:335572-2024](https://ted.europa.eu/en/notice/-/detail/335572-2024)

Signals with no tender (false alarms): 2021-01-12 Hyrynsalmen kunta (MAO:13/2021); 2022-12-16 Helsingin ja Uudenmaan Sairaanhoitopiirin kuntayhtymä (MAO:H412/2022); 2025-03-24 Lapin hyvinvointialue (MAO:161/2025).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row market-court; market-court.md; WRITEUP.md section 3", "n_signals": 70, "hit_rate": 0.17, "median_lead_days": 102, "baseline": null, "verdict": "PARTIAL", "text": "12/70 annulments (17%) followed by a same-buyer same-object new call on TED, median 102 days (range 12-217); defect in the call 7/24 (29%), elsewhere 5/46 (11%)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-near-miss-fi-hilma-calls-2021-firstpub.jsonl (63110 tenders). Thresholds: lab/bench.py, top of file.
