# PARTIAL: Finland: invitation to comment on a draft road or rail plan (strict name join)

**Idea.** The first public meeting on a draft plan; the works tender follows later.
**Rule.** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-09-15: before 19% (43 of 231), after 7.0% (7 of 100))

| | |
|---|---|
| Signals | 459 in the file, 331 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 50 of 331 (95% interval 12% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.9% (organisation level; after the signal: 15%; n=331) |
| Baseline 2: matched organisations without the signal | 0.1% (5 control organisations) |
| Same organisations, same length of time just before the signal | 6.5% |
| Lift over random days | 1.90 (95% interval 1.22 to 2.97) |
| Lift over matched organisations | 56.11 (95% interval 7.02 to 448.60) |
| Lead time (signal to tender) | median 410.0 days; middle half 262.0 to 513.8; 98% at least 30 days ahead (n=50) |
| Real tenders in scope | 1083; caught 78 (7.2%); missed 1005 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 378 | 7.1% (27) | 3.4% (37 of 1083) | 1.41 |
| balanced | 730 | 331 | 15% (50) | 7.2% (78 of 1083) | 1.90 |
| wide | 1095 | 256 | 21% (54) | 8.9% (96 of 1083) | 1.69 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 331 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 12% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.90 (95% interval 1.22 to 2.97) over a baseline of 7.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 56.11 (95% interval 7.02 to 448.60) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 410.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-15: before 19% (43 of 231), after 7.0% (7 of 100)

## Leakage
- Signals with any linked tender: 74. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-15: before 19% (43 of 231), after 7.0% (7 of 100). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-11-05: Väylävirasto, Kutsu tiesuunnitelman esittelytilaisuuteen (verkko-osoitteessa) : Mt 8460 parantaminen Jokikylän kohdalla, Oulu. [source](https://vayla.fi/-/kutsu-tiesuunnitelman-esittelytilaisuuteen-verkko-osoitteessa-mt-8460-parantaminen-jokikylan-kohdalla-oulu)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2022-11-05.  
  **Happened** 2022-03-18, 498 days later: Lapin elinkeino-, liikenne- ja ympäristökeskus, POPELY Mt 8460 parantaminen Jokikylän sillan kohdalla, Oulu KU. [hilma:96232](https://www.hankintailmoitukset.fi/fi/notice/96232)
- **Saw** 2020-11-20: Väylävirasto, Ilmoitus tiesuunnitelmaluonnosten esittelystä: Mt 16165 ja mt 16173 kevyen liikenteen järjestelyt välillä vt 27 – Punahovintie, Iisalmi, tiesuunnitelma. [source](https://vayla.fi/-/ilmoitus-tiesuunnitelmaluonnosten-esittelysta-mt-16165-ja-mt-16173-kevyen-liikenteen-jarjestelyt-valilla-vt-27-punahovintie-iisalmi-tiesuunnitelma)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2022-11-20.  
  **Happened** 2021-04-12, 143 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt 16165 ja Mt16173 kevyen liikenteen järjestelyt välillä valtatie 27 - Punahovintie, Iisalmi, KU. [hilma:70123](https://www.hankintailmoitukset.fi/fi/notice/70123)
- **Saw** 2022-03-07: Väylävirasto, Kutsu yleisötilaisuuteen: Mt 8950 Joukokyläntien parantaminen välillä Pesiönrannantie–valtatie 5, tiesuunnitelma; Suomussalmi. [source](https://vayla.fi/-/kutsu-yleisotilaisuuteen-mt-8950-joukokylantien-parantaminen-valilla-pesionrannantie-valtatie-5-tiesuunnitelma-suomussalmi)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2024-03-06.  
  **Happened** 2022-11-21, 259 days later: Väylävirasto, Joukokyläntien parantaminen välillä Vt5 - Pesiönrannantie. [ted:645882-2022](https://ted.europa.eu/en/notice/-/detail/645882-2022)
- **Saw** 2022-05-11: Väylävirasto, Kutsu tiesuunnitelmaluonnosten esittelyyn: Mt 12823 Pyölän silta, Huittinen, tiesuunnitelma. [source](https://vayla.fi/-/kutsu-tiesuunnitelmaluonnosten-esittelyyn-mt-12823-pyolan-silta-huittinen-tiesuunnitelma)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2024-05-10.  
  **Happened** 2024-01-29, 628 days later: Elinkeino-, liikenne- ja ympäristökeskus, VARELY Sillankorjausurakka 2/2024. [hilma:141576](https://www.hankintailmoitukset.fi/fi/notice/141576)
- **Saw** 2024-05-16: Väylävirasto, Kutsu vuorovaikutukseen: Vt 4 parantaminen välillä Napapiiri-Apukka, Rovaniemi (3H4V). [source](https://vayliensuunnittelu.fi/s/3h4v/suunnittelu)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2026-05-16.  
  **Happened** 2025-06-26, 406 days later: Väylävirasto, Vt 4 Apukka-Vikajärvi, pohjatutkimukset. [ted:414525-2025](https://ted.europa.eu/en/notice/-/detail/414525-2025)

Signals with no tender (false alarms): 2020-02-24 Väylävirasto; 2022-03-16 Väylävirasto; 2023-09-12 Väylävirasto (D2CG).
Tenders with no signal (misses): [ted:810530-2026](https://ted.europa.eu/en/notice/-/detail/810530-2026) 2026-11-20; [ted:790196-2026](https://ted.europa.eu/en/notice/-/detail/790196-2026) 2026-11-13; [hilma:62049](https://www.hankintailmoitukset.fi/fi/notice/62049) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
