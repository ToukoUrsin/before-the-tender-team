# PROVEN: Finland: Yle reports a named public building damaged, closing or moving to temporary premises

**Idea.** When the public broadcaster first reports that a named public building has indoor-air or moisture damage, is closing or is moving to temporary premises, its owner soon tenders temporary premises, repair, demolition or a new building, naming it.
**Rule.** If Yle first reports that a named public building has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle (Finnish public broadcaster) article search API, all articles 2017 to 28 Nov 2026 matching 35 failure words

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 284 in the file, 249 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 62 of 249 (95% interval 20% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 25%; n=249) |
| Baseline 2: matched organisations without the signal | 0.2% (124 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.08 (95% interval 1.40 to 3.10) |
| Lift over matched organisations | 69.44 (95% interval 8.73 to 552.23) |
| Lead time (signal to tender) | median 128.0 days; middle half 79.5 to 243.8; 95% at least 30 days ahead (n=62) |
| Real tenders in scope | 10997; caught 118 (1.1%); missed 10879 |
| Of those in Viran's dataset | 179 in scope, 3 caught |

## What to tune: how long we wait for the building's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 267 | 15% (40) | 0.7% (71 of 10997) | 2.14 |
| balanced | 365 | 249 | 25% (62) | 1.1% (118 of 10997) | 2.08 |
| wide | 730 | 206 | 34% (70) | 2.0% (221 of 10997) | 1.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 249 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 20% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.08 (95% interval 1.40 to 3.10) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 69.44 (95% interval 8.73 to 552.23) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 128.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-24: before 27% (47 of 174), after 20% (15 of 75)

## Leakage
- Signals with any linked tender: 92. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-24: before 27% (47 of 174), after 20% (15 of 75). Holds.

## Organisations
- 106 organisations in the signals, 106 found as buyers in the corpus (106 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-23: Oulun kaupunki, Tuiran koulussa (Oulu): Tuiran koulussa siirrytään pian väistötiloihin monitoimitalon rakentamisen tieltä – uudessa yhtenäiskoulussa on tarkoitus aloittaa vuonna 2025. [source](https://yle.fi/a/3-12635544)  
  **Predicted** If Yle first reports that a named public building has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2023-09-23.  
  **Happened** 2022-11-09, 47 days later: Oulun kaupunki, Tuiran koulun purku-urakka 2023. [hilma:2022-112823](https://www.hankintailmoitukset.fi/fi/public/procurement/78063/notice/112823/overview)
- **Saw** 2023-05-22: Turun kaupunki, Wäinö Aaltosen museo (Turku): Wäinö Aaltosen museo väistötiloihin syksyllä 2024 – museo sulkeutuu peruskorjauksen ajaksi. [source](https://yle.fi/a/74-20032810)  
  **Predicted** If Yle first reports that a named public building has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2024-05-21.  
  **Happened** 2024-01-11, 234 days later: Turun kaupunki, Wäinö Aaltosen museon peruskorjaus ja laajennus, sähköurakka. [hilma:2024-140865](https://www.hankintailmoitukset.fi/fi/public/procurement/95702/notice/140865/overview)
- **Saw** 2024-06-05: Tornion kaupunki, Tornion Kivirannan koulun (Tornio): Tornion Kivirannan koulun sisäilmaongelmien syitä etsitään edelleen. [source](https://yle.fi/a/74-20092376)  
  **Predicted** If Yle first reports that a named public building has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2025-06-05.  
  **Happened** 2025-04-10, 309 days later: Tornion kaupunki, Kivirannan koulun pihan muutostyöt kesällä 2025. [hilma:2025-156254](https://www.hankintailmoitukset.fi/fi/public/procurement/107886/notice/156254/overview)
- **Saw** 2024-11-08: Kotkan kaupunki, Karhulan koulukeskuksen (Kotka): Esitys: Karhulan lukio siirtyisi entiseen ammattikorkeakouluun Metsolaan, yläkoululaiset jäisivät Karhulaan. [source](https://yle.fi/a/74-20123243)  
  **Predicted** If Yle first reports that a named public building has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2025-11-08.  
  **Happened** 2025-01-22, 75 days later: Kotkan kaupunki, Karhulan Koulukeskus, sähköurakka. [ted:43988-2025](https://ted.europa.eu/en/notice/-/detail/43988-2025)
- **Saw** 2025-10-06: Luumäen kunta, Luumäen Taavetin koulukeskuksessa (Luumäki): Luumäen Taavetin koulukeskuksessa sisäilmaongelmia – tekninen johtaja: ”Koulutiloja pitää katsoa uusiksi”. [source](https://yle.fi/a/74-20186892)  
  **Predicted** If Yle first reports that a named public building has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2026-10-06.  
  **Happened** 2026-02-09, 126 days later: Luumäen kunta, Taavetin koulukeskus, tilaelementit, väistötilat. [hilma:2026-040463](https://www.hankintailmoitukset.fi/fi/public/procedure/26992/enotice/40463/)

Signals with no tender (false alarms): 2021-01-12 Turun kaupunki; 2022-04-26 Vimpelin kunta; 2024-01-23 Kaarinan kaupunki.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27; [ted:827321-2026](https://ted.europa.eu/en/notice/-/detail/827321-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/infra-failures.md; card infra-failures-fi-buildings", "n_signals": 11, "hit_rate": 0.91, "median_lead_days": 189, "baseline": 0.48, "verdict": "PARTIAL", "text": "first pass: 10 of 11 already-matched notices, lift 1.82, n too small, no forward rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
