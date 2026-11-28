# PROVEN: Market consultation notice before the tender

**Idea.** A buyer that asks the market for input (preliminary market consultation) is writing a specification, so the call follows.
**Rule.** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED preliminary market consultation notices (eForms notice type pmc, published since March 2025)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2513 in the file, 753 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 65%: 492 of 753 (95% interval 62% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 65%; n=753) |
| Baseline 2: matched organisations without the signal | 27% (1976 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.62 (95% interval 1.46 to 1.79) |
| Lift over matched organisations | 2.43 (95% interval 2.14 to 2.77) |
| Lead time (signal to tender) | median 86.5 days; middle half 27.8 to 161.2; 74% at least 30 days ahead (n=492) |
| Real tenders in scope | 36229; caught 4447 (12%); missed 31782 |
| Of those in Viran's dataset | 1184 in scope, 339 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1569 | 53% (837) | 9.7% (3528 of 36229) | 1.66 |
| balanced | 365 | 753 | 65% (492) | 12% (4447 of 36229) | 1.62 |
| wide | 540 | 187 | 66% (124) | 13% (4643 of 36229) | 1.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 753 scoreable signals (need 30)
- PASS **hit rate**: 65%, 95% interval 62% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.62 (95% interval 1.46 to 1.79) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.43 (95% interval 2.14 to 2.77) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 86.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-09: before 64% (339 of 529), after 68% (153 of 224)

## Leakage
- Signals with any linked tender: 1360. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 44 (8.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2513.

## Out of time
- cut 2025-10-09: before 64% (339 of 529), after 68% (153 of 224). Holds.

## Organisations
- 874 organisations in the signals, 874 found as buyers in the corpus (874 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-09-16: Gemeente Almere, Market consultation: Reinigen en onderhoud daken. [source](https://ted.europa.eu/en/notice/-/detail/604156-2025)  
  **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-09-16.  
  **Happened** 2025-12-11, 86 days later: Gemeente Almere, Deelscootmobielen voor Buurtmobiel Almere. [ted:822537-2025](https://ted.europa.eu/en/notice/-/detail/822537-2025)
- **Saw** 2025-10-07: Poliisihallitus, Market consultation: Markkinakartoitus: UAS- laitteiden hankinta. [source](https://ted.europa.eu/en/notice/-/detail/654750-2025)  
  **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-10-07.  
  **Happened** 2026-03-17, 161 days later: Poliisihallitus, UAS- laitteet puitejärjestely. [ted:182662-2026](https://ted.europa.eu/en/notice/-/detail/182662-2026)
- **Saw** 2025-10-20: Dienstencentrum voor de Rechtspraak, Market consultation: Duurzame Geschenken. [source](https://ted.europa.eu/en/notice/-/detail/688051-2025)  
  **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-10-20.  
  **Happened** 2026-06-17, 240 days later: Dienstencentrum voor de Rechtspraak, Duurzame Geschenken. [ted:415752-2026](https://ted.europa.eu/en/notice/-/detail/415752-2026)
- **Saw** 2025-11-13: HUS-yhtymä, Market consultation: Tietopyyntö: Sairaalakäyttöön soveltuvat korkean ja erittäin korkean riskin painehaavapatjat. [source](https://ted.europa.eu/en/notice/-/detail/754125-2025)  
  **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-11-13.  
  **Happened** 2025-11-20, 7 days later: HUS-yhtymä, Virusten pika-Ago-Ab-diagnostiikka. [ted:769465-2025](https://ted.europa.eu/en/notice/-/detail/769465-2025)
- **Saw** 2025-11-19: Helsingin kaupunki, kaupunkiympäristön toimiala, Market consultation: TIETOPYYNTÖ JA MARKKINAVUOROPUHELU: Siltojen ja taitorakenteiden korjausrakentamisen asiantuntijapalvelut. [source](https://ted.europa.eu/en/notice/-/detail/766969-2025)  
  **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-11-19.  
  **Happened** 2025-12-16, 27 days later: Helsingin kaupunki, Sopimusmuutos: Geoteknisen suunnittelun puitejärjestely 2022 - 2024 (optio 2024 -2026) (osa-alue 1 ja 2). [v:hilma:FI:36160_20251216](https://www.hankintailmoitukset.fi/fi/public/procedure/24269/enotice/36160/) (in Viran's dataset)

Signals with no tender (false alarms): 2025-03-24 presidenza del consiglio dei ministri; 2025-06-25 Inkoop Uitvoeringscentrum Dienst Justitiële Inrichtingen (IUC DJI); 2025-09-30 Espoon seudun koulutuskuntayhtymä Omnia.
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824601-2026](https://ted.europa.eu/en/notice/-/detail/824601-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
