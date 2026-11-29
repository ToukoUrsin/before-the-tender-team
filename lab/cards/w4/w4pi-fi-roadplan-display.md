# PROVEN: Finland: road or rail plan goes on public display

**Idea.** The plan of a road or rail project is put on display 30 days for objections; the works tender for the same road number and place follows.
**Rule.** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and place within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 326 in the file, 188 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 54 of 188 (95% interval 23% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 29%; n=188) |
| Baseline 2: matched organisations without the signal | 0.9% (5 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 2.33 (95% interval 1.50 to 3.63) |
| Lift over matched organisations | 25.95 (95% interval 6.64 to 101.47) |
| Lead time (signal to tender) | median 338.0 days; middle half 191.8 to 486.2; 98% at least 30 days ahead (n=54) |
| Real tenders in scope | 968; caught 104 (11%); missed 864 |
| Of those in Viran's dataset | 14 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 264 | 13% (34) | 7.0% (68 of 968) | 1.65 |
| balanced | 730 | 188 | 29% (54) | 11% (104 of 968) | 2.33 |
| wide | 1095 | 112 | 31% (35) | 12% (112 of 968) | 2.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 188 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 23% to 36% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.33 (95% interval 1.50 to 3.63) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.95 (95% interval 6.64 to 101.47) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 338.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-21: before 29% (38 of 131), after 28% (16 of 57)

## Leakage
- Signals with any linked tender: 75. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-21: before 29% (38 of 131), after 28% (16 of 57). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-12-08: Väylävirasto, Ilmoitus tiesuunnitelman nähtäville asettamisesta : Maantien 6450 (Sumiaistentie) kevyen liikenteen väylä Suolahden taajamassa, Äänekoski, tiesuunnitelma. [source](https://vayla.fi/-/ilmoitus-tiesuunnitelman-nahtaville-asettamisesta-maantien-6450-sumiaistentie-kevyen-liikenteen-vayla-suolahden-taajamassa-aanekoski-tiesuunnitelma)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2022-12-08.  
  **Happened** 2022-03-25, 472 days later: Elinkeino-, liikenne- ja ympäristökeskus, Maantien 6450 jalankulku- ja pyöräilyväylä Suolahden taajamassa, KU, Äänekoski. [hilma:96989](https://www.hankintailmoitukset.fi/fi/notice/96989)
- **Saw** 2021-07-13: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta : Raakapuun kuormauspaikka, ratasuunnitelma, Oulainen. [source](https://vayla.fi/-/kuulutus-suunnitelman-nahtaville-asettamisesta-raakapuun-kuormauspaikka-ratasuunnitelma-oulainen)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2023-07-13.  
  **Happened** 2021-10-06, 85 days later: Väylävirasto, Haapajärven ja Oulaisten raakapuukuormauspaikkojen ST-urakka. [ted:504105-2021](https://ted.europa.eu/en/notice/-/detail/504105-2021)
- **Saw** 2022-06-06: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta: Tasoristeysturvallisuuden parantaminen rataosuudella Kontiomäki–Ristijärvi, välillä Laajanjoki–Heikkisenjoki, ratasuunnitelma; Paltamo, Ristijärvi. [source](https://vayla.fi/-/kuulutus-suunnitelman-nahtaville-asettamisesta-tasoristeysturvallisuuden-parantaminen-rataosuudella-kontiomaki-ristijarvi-valilla-laajanjoki-heikkisenjoki-ratasuunnitelma-paltamo-ristijarvi)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2024-06-05.  
  **Happened** 2024-01-05, 578 days later: Väylävirasto, Kontiomäki-Pesiökylä -radan parantaminen, Tasoristeys- ja tiejärjestelyt -urakka, ST. [ted:7717-2024](https://ted.europa.eu/en/notice/-/detail/7717-2024)
- **Saw** 2023-06-12: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta: Maantie 16275 Kumpusentien jalankulku- ja pyöräilyväylä välillä Köörtintie- kt 77, Siilinjärvi, tiesuunnitelma (JB3N). [source](https://vayliensuunnittelu.fi/s/jb3n/nahtavillaolo)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2025-06-11.  
  **Happened** 2023-12-20, 191 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt 16275 jalankulku- ja pyöräilyväylä välillä Kt 77- Köörtintie, Siilinjärvi. [hilma:140452](https://www.hankintailmoitukset.fi/fi/notice/140452)
- **Saw** 2024-11-21: Väylävirasto, Kuulutus suunnitelman nähtäville asettamisesta: Tasoristeysturvallisuuden parantaminen välillä Takaluoma-Piltonen, ratasuunnitelma; Ii (Y43V). [source](https://vayliensuunnittelu.fi/s/y43v/nahtavillaolo)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority puts a road or rail plan on public display, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2026-11-21.  
  **Happened** 2025-10-20, 333 days later: Väylävirasto, OULA Miettunen-Horsma tasoristeysjärjestelyt, ST (osallistumispyyntö). [ted:686889-2025](https://ted.europa.eu/en/notice/-/detail/686889-2025)

Signals with no tender (false alarms): 2020-09-29 Väylävirasto; 2023-01-25 Väylävirasto; 2024-01-26 Väylävirasto (JWFY).
Tenders with no signal (misses): [ted:810530-2026](https://ted.europa.eu/en/notice/-/detail/810530-2026) 2026-11-20; [ted:790196-2026](https://ted.europa.eu/en/notice/-/detail/790196-2026) 2026-11-13; [ted:772433-2026](https://ted.europa.eu/en/notice/-/detail/772433-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
