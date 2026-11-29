# PROVEN: Finland: start of planning announced, then the design tender

**Idea.** Check whether the design tender comes after the start notice.
**Rule.** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its design tender (CPV 71) naming the same road number and place within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 362 in the file, 296 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 42 of 296 (95% interval 11% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 14%; n=296) |
| Baseline 2: matched organisations without the signal | 0.1% (5 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.77 (95% interval 1.58 to 4.84) |
| Lift over matched organisations | 60.71 (95% interval 5.75 to 640.70) |
| Lead time (signal to tender) | median 114.0 days; middle half 85.5 to 185.2; 86% at least 30 days ahead (n=42) |
| Real tenders in scope | 760; caught 59 (7.8%); missed 701 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 334 | 11% (36) | 6.0% (46 of 760) | 2.73 |
| balanced | 365 | 296 | 14% (42) | 7.8% (59 of 760) | 2.77 |
| wide | 730 | 234 | 20% (47) | 8.9% (68 of 760) | 2.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 296 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 11% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.77 (95% interval 1.58 to 4.84) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 60.71 (95% interval 5.75 to 640.70) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 114.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-15: before 16% (34 of 208), after 9.1% (8 of 88)

## Leakage
- Signals with any linked tender: 59. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-15: before 16% (34 of 208), after 9.1% (8 of 88). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-10-01: Väylävirasto, Aloituskuulutus: Raakapuun kuormauspaikka, ratasuunnitelma, Oulainen. [source](https://vayla.fi/-/aloituskuulutus-raakapuun-kuormauspaikka-ratasuunnitelma-oulainen)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its design tender (CPV 71) naming the same road number and place within 365 days. Window closes 2021-10-01.  
  **Happened** 2020-10-25, 24 days later: Väylävirasto, Metsäteollisuuden investoinneille merkittäviksi katsottujen raakapuunkuormauspaikkojen rakentaminen ja parantaminen, rakennuttamisen ja valvonnan hankinta. [ted:514399-2020](https://www.hankintailmoitukset.fi/fi/notice/56733)
- **Saw** 2020-11-03: Väylävirasto, Kuulutus suunnittelun aloittamisesta sekä suunnittelun aikaisesta vuorovaikutuksesta: Maksniemen liikennepaikka, ratasuunnitelma, Simo. [source](https://vayla.fi/-/kuulutus-suunnittelun-aloittamisesta-seka-suunnittelun-aikaisesta-vuorovaikutuksesta-maksniemen-liikennepaikka-ratasuunnitelma-simo)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its design tender (CPV 71) naming the same road number and place within 365 days. Window closes 2021-11-03.  
  **Happened** 2021-04-29, 177 days later: Väylävirasto, Rakentamissuunnittelu Oulu-Kemi, uudet liikennepaikat. [hilma:71781](https://www.hankintailmoitukset.fi/fi/notice/71781)
- **Saw** 2023-06-29: Väylävirasto, Kuulutus suunnittelun aloittamisesta: Maantie 269 parantaminen rakentamalla JKPP-väylä välille Tahkoluodontie - Kirrinsannantie, Pori (SGW6). [source](https://vayliensuunnittelu.fi/s/sgw6/aloituskuulutus)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its design tender (CPV 71) naming the same road number and place within 365 days. Window closes 2024-06-28.  
  **Happened** 2023-09-21, 84 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt269 JKPP-väylä Tahkoluodontie-Kirrinsannantie, tiesuunnitelman pohjatutkimukset. [hilma:137106](https://www.hankintailmoitukset.fi/fi/notice/137106)
- **Saw** 2024-04-25: Väylävirasto, Kuulutus suunnittelun aloittamisesta: Vt 4 parantaminen välillä Napapiiri-Apukka, Rovaniemi (3H4V). [source](https://vayliensuunnittelu.fi/s/3h4v/aloituskuulutus)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its design tender (CPV 71) naming the same road number and place within 365 days. Window closes 2025-04-25.  
  **Happened** 2024-12-20, 239 days later: Väylävirasto, Vt 4 parantaminen välillä Apukka-Vikajärvi, tiesuunnitelman laatiminen. [ted:784580-2024](https://ted.europa.eu/en/notice/-/detail/784580-2024)
- **Saw** 2025-03-05: Väylävirasto, Kuulutus suunnittelun aloittamisesta: Vt 4 parantaminen välillä Apukka – Vikajärvi, Rovaniemi (ZZPW). [source](https://vayliensuunnittelu.fi/s/zzpw/aloituskuulutus)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its design tender (CPV 71) naming the same road number and place within 365 days. Window closes 2026-03-05.  
  **Happened** 2025-06-26, 113 days later: Väylävirasto, Vt 4 Apukka-Vikajärvi, pohjatutkimukset. [ted:414525-2025](https://ted.europa.eu/en/notice/-/detail/414525-2025)

Signals with no tender (false alarms): 2020-04-17 Väylävirasto; 2022-10-19 Väylävirasto; 2024-04-24 Väylävirasto (83ZJ).
Tenders with no signal (misses): [ted:805686-2026](https://ted.europa.eu/en/notice/-/detail/805686-2026) 2026-11-19; [ted:792623-2026](https://ted.europa.eu/en/notice/-/detail/792623-2026) 2026-11-13; [ted:781075-2026](https://ted.europa.eu/en/notice/-/detail/781075-2026) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
