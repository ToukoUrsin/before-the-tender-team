# PROVEN: Finland: invitation to comment on a draft road or rail plan

**Idea.** The first public meeting on a draft plan; the works tender follows later.
**Rule.** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and place within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 459 in the file, 331 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 61 of 331 (95% interval 15% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.7% (organisation level; after the signal: 18%; n=331) |
| Baseline 2: matched organisations without the signal | 0.4% (5 control organisations) |
| Same organisations, same length of time just before the signal | 9.2% |
| Lift over random days | 1.88 (95% interval 1.26 to 2.79) |
| Lift over matched organisations | 36.18 (95% interval 7.94 to 164.79) |
| Lead time (signal to tender) | median 380.0 days; middle half 169.0 to 519.0; 95% at least 30 days ahead (n=61) |
| Real tenders in scope | 1083; caught 107 (9.9%); missed 976 |
| Of those in Viran's dataset | 14 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 378 | 9.0% (34) | 4.7% (51 of 1083) | 1.47 |
| balanced | 730 | 331 | 18% (61) | 9.9% (107 of 1083) | 1.88 |
| wide | 1095 | 256 | 25% (63) | 11% (122 of 1083) | 1.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 331 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 15% to 23% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.88 (95% interval 1.26 to 2.79) over a baseline of 9.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 36.18 (95% interval 7.94 to 164.79) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 380.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-15: before 20% (47 of 231), after 14% (14 of 100)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-15: before 20% (47 of 231), after 14% (14 of 100). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-11-03: Väylävirasto, Ilmoitus tiesuunnitelmaluonnoksen esittelystä tietoverkossa: Mt 14821 kevyen liikenteen järjestelyt välillä Talpionmäentie - Latutie, Lappeenranta, tiesuunnitelma. [source](https://vayla.fi/-/ilmoitus-tiesuunnitelmaluonnoksen-esittelysta-tietoverkossa-mt-14821-kevyen-liikenteen-jarjestelyt-valilla-talpionmaentie-latutie-lappeenranta-tiesuunnitelma)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2022-11-03.  
  **Happened** 2022-04-06, 519 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt 14821 jkpp-tie, Mt 14780 parantaminen, Nuijamaa RYP lähtevä EU-kaista ja Vt 6 LITU-kohteet, Etelä-Karjala, KU. [hilma:97913](https://www.hankintailmoitukset.fi/fi/notice/97913)
- **Saw** 2022-12-05: Väylävirasto, Kutsu yleisötilaisuuteen: Mt 16275 Kumpusentien jalankulku- ja pyöräilyväylä välillä Köörtintie - kt 77, Siilinjärvi. Tiesuunnitelma. [source](https://vayla.fi/-/kutsu-yleisotilaisuuteen-mt-16275-kumpusentien-jalankulku-ja-pyorailyvayla-valilla-koortintie-kt-77-siilinjarvi.-tiesuunnitelma)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2024-12-04.  
  **Happened** 2023-12-20, 380 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt 16275 jalankulku- ja pyöräilyväylä välillä Kt 77- Köörtintie, Siilinjärvi. [hilma:140452](https://www.hankintailmoitukset.fi/fi/notice/140452)
- **Saw** 2023-10-16: Väylävirasto, Kutsu vuorovaikutukseen: Mt 5821 Heinäahontien jalankulku- ja pyöräilyväylä välillä Kukkurantie-Lahdenperäntie, Lapinlahti, tiesuunnitelma (GTUB). [source](https://vayliensuunnittelu.fi/s/gtub/suunnittelu)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2025-10-15.  
  **Happened** 2024-04-02, 169 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt 5821 jalankulku-ja pyöräilyväylä välillä Kukkuratie-Lahdenperntie,Lapinlahti. [hilma:144438](https://www.hankintailmoitukset.fi/fi/notice/144438)
- **Saw** 2023-11-14: Väylävirasto, Kutsu vuorovaikutukseen: Tasoristeysturvallisuuden parantaminen välillä Akola-Suppilo-Makkarakankaan metsätie, ratasuunnitelma; Ii (9XZT). [source](https://vayliensuunnittelu.fi/s/9xzt/suunnittelu)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2025-11-13.  
  **Happened** 2024-01-05, 52 days later: Väylävirasto, Kontiomäki-Pesiökylä -radan parantaminen, Tasoristeys- ja tiejärjestelyt -urakka, ST. [ted:7717-2024](https://ted.europa.eu/en/notice/-/detail/7717-2024)
- **Saw** 2024-08-14: Väylävirasto, Kutsu vuorovaikutukseen: Vt 4 parantaminen välillä Hirvas-Alakorkalo, Rovaniemi (PWK6). [source](https://vayliensuunnittelu.fi/s/pwk6/suunnittelu)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority invites the public to comment on a draft road or rail plan, expect its works tender (CPV 45) naming the same road number and place within 730 days. Window closes 2026-08-14.  
  **Happened** 2026-05-19, 643 days later: Väylävirasto, Vt 4 Hirvas-Alakorkalo, pohjatutkimukset. [ted:340985-2026](https://ted.europa.eu/en/notice/-/detail/340985-2026)

Signals with no tender (false alarms): 2020-02-24 Väylävirasto; 2022-03-16 Väylävirasto; 2023-09-06 Väylävirasto (R7XC).
Tenders with no signal (misses): [ted:810530-2026](https://ted.europa.eu/en/notice/-/detail/810530-2026) 2026-11-20; [ted:790196-2026](https://ted.europa.eu/en/notice/-/detail/790196-2026) 2026-11-13; [hilma:62049](https://www.hankintailmoitukset.fi/fi/notice/62049) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
