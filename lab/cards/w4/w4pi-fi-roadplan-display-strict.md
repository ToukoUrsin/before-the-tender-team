# PROVEN: Finland: road or rail plan goes on public display (strict name join)

**Idea.** The plan of a road or rail project is put on display 30 days for objections; the works tender for the same road number and place follows.
**Rule.** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 326 in the file, 188 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 39 of 188 (95% interval 16% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.1% (organisation level; after the signal: 21%; n=188) |
| Baseline 2: matched organisations without the signal | 0.2% (5 control organisations) |
| Same organisations, same length of time just before the signal | 8.7% |
| Lift over random days | 2.51 (95% interval 1.45 to 4.34) |
| Lift over matched organisations | 43.89 (95% interval 5.48 to 351.19) |
| Lead time (signal to tender) | median 291.0 days; middle half 179.5 to 481.5; 97% at least 30 days ahead (n=39) |
| Real tenders in scope | 968; caught 77 (8.0%); missed 891 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 264 | 9.8% (26) | 5.0% (48 of 968) | 1.97 |
| balanced | 730 | 188 | 21% (39) | 8.0% (77 of 968) | 2.51 |
| wide | 1095 | 112 | 27% (30) | 8.7% (84 of 968) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 188 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 16% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.51 (95% interval 1.45 to 4.34) over a baseline of 8.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 43.89 (95% interval 5.48 to 351.19) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 291.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-21: before 24% (31 of 131), after 14% (8 of 57)

## Leakage
- Signals with any linked tender: 57. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-21: before 24% (31 of 131), after 14% (8 of 57). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-12-08: Väylävirasto, Ilmoitus tiesuunnitelman nähtäville asettamisesta : Maantien 6450 (Sumiaistentie) kevyen liikenteen väylä Suolahden taajamassa, Äänekoski, tiesuunnitelma. [source](https://vayla.fi/-/ilmoitus-tiesuunnitelman-nahtaville-asettamisesta-maantien-6450-sumiaistentie-kevyen-liikenteen-vayla-suolahden-taajamassa-aanekoski-tiesuunnitelma)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2022-12-08.  
  **Happened** 2022-03-25, 472 days later: Elinkeino-, liikenne- ja ympäristökeskus, Maantien 6450 jalankulku- ja pyöräilyväylä Suolahden taajamassa, KU, Äänekoski. [hilma:96989](https://www.hankintailmoitukset.fi/fi/notice/96989)
- **Saw** 2021-03-09: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta: Maksniemen liikennepaikka, ratasuunnitelma, Simo. [source](https://vayla.fi/-/kuulutus-suunnitelman-nahtaville-asettamisesta-maksniemen-liikennepaikka-ratasuunnitelma-simo)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2023-03-09.  
  **Happened** 2021-12-25, 291 days later: Väylävirasto, Oulu-Kemi Rakentamisurakka 1, Maksniemi. [hilma:89228](https://www.hankintailmoitukset.fi/fi/notice/89228)
- **Saw** 2021-08-04: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta: Pesiökylän raakapuun kuormauspaikka ratasuunnitelma, Suomussalmi. [source](https://vayla.fi/-/kuulutus-suunnitelman-nahtaville-asettamisesta-pesiokylan-raakapuun-kuormauspaikka-ratasuunnitelma-suomussalmi)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2023-08-04.  
  **Happened** 2022-01-19, 168 days later: Väylävirasto, IR218641 Kontiomäki-Pesiökylä päällysrakenneurakka 2 (PRU2). [ted:30562-2022](https://ted.europa.eu/en/notice/-/detail/30562-2022)
- **Saw** 2022-06-06: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta: Tasoristeysturvallisuuden parantaminen rataosuudella Hyrynsalmi–Pesiökylä, välillä Tuomijoki–Hiidenjoki; Hyrynsalmi, Suomussalmi. [source](https://vayla.fi/-/kuulutus-suunnitelman-nahtaville-asettamisesta-tasoristeysturvallisuuden-parantaminen-rataosuudella-hyrynsalmi-pesiokyla-valilla-tuomijoki-hiidenjoki-hyrynsalmi-suomussalmi)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2024-06-05.  
  **Happened** 2022-08-05, 60 days later: Väylävirasto, Kontiomäki-Pesiökylä turvalaiteurakka. [ted:430401-2022](https://ted.europa.eu/en/notice/-/detail/430401-2022)
- **Saw** 2024-02-20: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta: Tasoristeysturvallisuuden parantaminen välillä Miettunen-Seipiö, ratasuunnitelma, Ii (PCSK). [source](https://vayliensuunnittelu.fi/s/pcsk/nahtavillaolo)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2026-02-19.  
  **Happened** 2025-10-20, 608 days later: Väylävirasto, OULA Miettunen-Horsma tasoristeysjärjestelyt, ST (osallistumispyyntö). [ted:686889-2025](https://ted.europa.eu/en/notice/-/detail/686889-2025)

Signals with no tender (false alarms): 2020-09-29 Väylävirasto; 2023-01-25 Väylävirasto; 2024-02-14 Väylävirasto (82VV).
Tenders with no signal (misses): [ted:810530-2026](https://ted.europa.eu/en/notice/-/detail/810530-2026) 2026-11-20; [ted:790196-2026](https://ted.europa.eu/en/notice/-/detail/790196-2026) 2026-11-13; [ted:772433-2026](https://ted.europa.eu/en/notice/-/detail/772433-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
