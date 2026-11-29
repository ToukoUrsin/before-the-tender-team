# PROVEN: Finland: road or rail plan approved

**Idea.** The transport regulator approves the plan; the works tender follows.
**Rule.** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and place within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 316 in the file, 169 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 49 of 169 (95% interval 23% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 29%; n=168) |
| Baseline 2: matched organisations without the signal | 0.6% (5 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.73 (95% interval 1.66 to 4.47) |
| Lift over matched organisations | 33.00 (95% interval 6.59 to 165.16) |
| Lead time (signal to tender) | median 119.0 days; middle half 41.0 to 359.0; 80% at least 30 days ahead (n=49) |
| Real tenders in scope | 981; caught 110 (11%); missed 871 |
| Of those in Viran's dataset | 14 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 246 | 19% (47) | 8.7% (85 of 981) | 3.26 |
| balanced | 730 | 169 | 29% (49) | 11% (110 of 981) | 2.73 |
| wide | 1095 | 124 | 34% (42) | 12% (116 of 981) | 3.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 169 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 23% to 36% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.73 (95% interval 1.66 to 4.47) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 33.00 (95% interval 6.59 to 165.16) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-11: before 34% (40 of 119), after 18% (9 of 50)

## Leakage
- Signals with any linked tender: 70. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (4.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-11: before 34% (40 of 119), after 18% (9 of 50). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-11: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Tasoristeysturvallisuuden parantaminen rataosuudella Ristijärvi-Hyrynsalmi, välillä Heikkisenjoki-Emäjoki; ratasuunnitelma, Ristijärvi. [source](https://vayla.fi/-/kuulutus-suunnitelman-hyvaksymispaatoksesta-tasoristeysturvallisuuden-parantaminen-rataosuudella-ristijarvi-hyrynsalmi-va-lilla-heikkisenjoki-emajoki-ratasuunnitelma-ristijarvi)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2025-01-10.  
  **Happened** 2024-01-05, 359 days later: Väylävirasto, Kontiomäki-Pesiökylä -radan parantaminen, Tasoristeys- ja tiejärjestelyt -urakka, ST. [ted:7717-2024](https://ted.europa.eu/en/notice/-/detail/7717-2024)
- **Saw** 2023-04-25: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Maantien 181 parantaminen rakentamalla kiertoliittymä Saustilantie ja Karunantien liittymään, Sauvo, tiesuunnitelma (4WP8). [source](https://vayliensuunnittelu.fi/s/4wp8/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2025-04-24.  
  **Happened** 2023-05-04, 9 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt181 kiertoliittymä Saustilantien ja Karunantien liittymään, Sauvo, KU. [hilma:127655](https://www.hankintailmoitukset.fi/fi/notice/127655)
- **Saw** 2023-05-11: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Maantien 12266 (Auvaismäentie) parantaminen rakentamalla jalankulku- ja pyöräilyväylä välille Koskennurmenkatu-Paattistentie, Turku (XZ3U). [source](https://vayliensuunnittelu.fi/s/xz3u/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2025-05-10.  
  **Happened** 2023-09-07, 119 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt 12266 (Auvaismäentie) parantaminen rakentamalla jalankulku- ja pyöräilyväylä välille Koskennurmenkatu-Paattistentie, KU. [hilma:136075](https://www.hankintailmoitukset.fi/fi/notice/136075)
- **Saw** 2023-08-22: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Valtatien 3 Helsinki-Hämeenlinna parantaminen rakentamalla Moreenin eritasoliittymä, Hämeenlinna ja Janakkala (Q25B). [source](https://vayliensuunnittelu.fi/s/q25b/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2025-08-21.  
  **Happened** 2025-01-23, 520 days later: Väylävirasto, Vt3 Moreenin eritasoliittymä, KU. [ted:48226-2025](https://ted.europa.eu/en/notice/-/detail/48226-2025)
- **Saw** 2024-08-30: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Maantien 16633 Haukanmaantien parantaminen välillä maantien 644 liittymä – Oravasaaren risteyssilta, Jyväskylä, tiesuunnitelma (NJ3G). [source](https://vayliensuunnittelu.fi/s/nj3g/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2026-08-30.  
  **Happened** 2024-10-10, 41 days later: Väylävirasto, Vt 4 Oravasaaren eritasoliittymä, Jyväskylä, ST-urakka. [ted:611426-2024](https://ted.europa.eu/en/notice/-/detail/611426-2024)

Signals with no tender (false alarms): 2020-07-29 Väylävirasto; 2022-12-07 Väylävirasto; 2023-11-01 Väylävirasto (342C).
Tenders with no signal (misses): [ted:810530-2026](https://ted.europa.eu/en/notice/-/detail/810530-2026) 2026-11-20; [ted:790196-2026](https://ted.europa.eu/en/notice/-/detail/790196-2026) 2026-11-13; [ted:772433-2026](https://ted.europa.eu/en/notice/-/detail/772433-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
