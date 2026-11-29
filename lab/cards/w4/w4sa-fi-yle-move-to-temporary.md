# PROVEN: Finland: Yle reports a named public building closing or moving to temporary premises (no damage word)

**Idea.** When a named public building is reported as closing, moving out or to be demolished, its owner tenders the works or the temporary premises, naming it.
**Rule.** If Yle reports that a named public building closes, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, design, repair, demolition or rebuilding that names the building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle (Finnish public broadcaster) article search API, all articles 2017 to 28 Nov 2026 matching 35 failure words

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 120 in the file, 110 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 34 of 110 (95% interval 23% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 31%; n=110) |
| Baseline 2: matched organisations without the signal | 0% (74 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 2.27 (95% interval 1.32 to 3.91) |
| Lift over matched organisations | 69.00 (95% interval 4.28 to 1111.60) |
| Lead time (signal to tender) | median 121.5 days; middle half 79.5 to 207.2; 94% at least 30 days ahead (n=34) |
| Real tenders in scope | 7393; caught 73 (1.0%); missed 7320 |
| Of those in Viran's dataset | 110 in scope, 3 caught |

## What to tune: how long we wait for the building's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 118 | 22% (26) | 0.6% (46 of 7393) | 2.80 |
| balanced | 365 | 110 | 31% (34) | 1.0% (73 of 7393) | 2.27 |
| wide | 730 | 93 | 41% (38) | 1.8% (131 of 7393) | 1.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 110 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 23% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.27 (95% interval 1.32 to 3.91) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 69.00 (95% interval 4.28 to 1111.60) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-02: before 36% (28 of 77), after 18% (6 of 33)

## Leakage
- Signals with any linked tender: 43. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-02: before 36% (28 of 77), after 18% (6 of 33). Holds.

## Organisations
- 48 organisations in the signals, 48 found as buyers in the corpus (48 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-31: Liperin kunta, Viinijärven koulu (Liperi): Viinijärven koulu siirtyy syksyllä parakkeihin. [source](https://yle.fi/a/3-12468739)  
  **Predicted** If Yle reports that a named public building closes, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2023-05-31.  
  **Happened** 2023-03-07, 280 days later: Pohjois-Karjalan hankintatoimi, Viinijärven koulu, peruskorjaus ja uudisrakennus arkkitehti- ja pääsuunnittelu sekä tietomallikoordinaattori. [ted:137106-2023](https://ted.europa.eu/en/notice/-/detail/137106-2023)
- **Saw** 2022-09-23: Oulun kaupunki, Tuiran koulussa (Oulu): Tuiran koulussa siirrytään pian väistötiloihin monitoimitalon rakentamisen tieltä – uudessa yhtenäiskoulussa on tarkoitus aloittaa vuonna 2025. [source](https://yle.fi/a/3-12635544)  
  **Predicted** If Yle reports that a named public building closes, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2023-09-23.  
  **Happened** 2022-11-09, 47 days later: Oulun kaupunki, Tuiran koulun purku-urakka 2023. [hilma:2022-112823](https://www.hankintailmoitukset.fi/fi/public/procurement/78063/notice/112823/overview)
- **Saw** 2023-08-28: Kokkolan kaupunki, Keski-Pohjanmaan keskussairaalan (Kokkola): Keski-Pohjanmaan keskussairaalan yhteispäivystys siirtyy väistötiloihin – sisäänkäynti löytyy nurkan takaa. [source](https://yle.fi/a/74-20046974)  
  **Predicted** If Yle reports that a named public building closes, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2024-08-27.  
  **Happened** 2024-02-19, 175 days later: Keski-Pohjanmaan hyvinvointialue, Keski-Pohjanmaan keskussairaalan A-B-siipien parvekekorjaukset. [hilma:2024-142485](https://www.hankintailmoitukset.fi/fi/public/procurement/97007/notice/142485/overview)
- **Saw** 2024-09-30: Vaasan kaupunki, Merikaarron päiväkodin (Vaasa): Vaasan kaupunginhallitus hyväksyi Merikaarron päiväkodin rakentamisen tilaelementeistä. [source](https://yle.fi/a/74-20114895)  
  **Predicted** If Yle reports that a named public building closes, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2025-09-30.  
  **Happened** 2025-01-29, 121 days later: Vaasan kaupunki / Vaasan Talotoimi -liikelaitos, Merikaarron päiväkodin tilaelementit. [hilma:2025-153011](https://www.hankintailmoitukset.fi/fi/public/procurement/105320/notice/153011/overview)
- **Saw** 2024-11-08: Kotkan kaupunki, Karhulan koulukeskuksen (Kotka): Esitys: Karhulan lukio siirtyisi entiseen ammattikorkeakouluun Metsolaan, yläkoululaiset jäisivät Karhulaan. [source](https://yle.fi/a/74-20123243)  
  **Predicted** If Yle reports that a named public building closes, is to be demolished or moves to temporary premises, expect a call from its owner for temporary premises, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2025-11-08.  
  **Happened** 2025-01-22, 75 days later: Kotkan kaupunki, Karhulan Koulukeskus, pääurakka. [ted:45351-2025](https://ted.europa.eu/en/notice/-/detail/45351-2025)

Signals with no tender (false alarms): 2021-01-14 Jämsän kaupunki; 2022-09-23 Oulun kaupunki; 2024-04-30 Turun kaupunki.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27; [ted:827321-2026](https://ted.europa.eu/en/notice/-/detail/827321-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/infra-failures.md; card infra-failures-fi-buildings", "n_signals": 11, "hit_rate": 0.91, "median_lead_days": 189, "baseline": 0.48, "verdict": "PARTIAL", "text": "first pass: 10 of 11 already-matched notices, lift 1.82, n too small, no forward rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
