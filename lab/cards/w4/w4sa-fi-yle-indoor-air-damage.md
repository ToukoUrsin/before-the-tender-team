# PARTIAL: Finland: Yle first reports indoor-air, mould or moisture damage in a named public building

**Idea.** When the public broadcaster first reports indoor-air or moisture damage in a named school, daycare or health building, its owner soon tenders temporary premises, repair, demolition or a new building, naming it.
**Rule.** If Yle first reports indoor-air, mould or moisture damage in a named public building, expect a call from its owner (the municipality or wellbeing county) for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle (Finnish public broadcaster) article search API, all articles 2017 to 28 Nov 2026 matching 35 failure words

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.94 (95% interval 1.08 to 3.48) over a baseline of 10%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 164 in the file, 139 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 28 of 139 (95% interval 14% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 20%; n=139) |
| Baseline 2: matched organisations without the signal | 0% (116 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.94 (95% interval 1.08 to 3.48) |
| Lift over matched organisations | 57.00 (95% interval 3.51 to 924.53) |
| Lead time (signal to tender) | median 165.0 days; middle half 88.2 to 285.0; 96% at least 30 days ahead (n=28) |
| Real tenders in scope | 10277; caught 46 (0.4%); missed 10231 |
| Of those in Viran's dataset | 167 in scope, 0 caught |

## What to tune: how long we wait for the building's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 149 | 9.4% (14) | 0.2% (25 of 10277) | 1.61 |
| balanced | 365 | 139 | 20% (28) | 0.4% (46 of 10277) | 1.94 |
| wide | 730 | 113 | 28% (32) | 0.9% (91 of 10277) | 1.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 139 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 14% to 28% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.94 (95% interval 1.08 to 3.48) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 57.00 (95% interval 3.51 to 924.53) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 165.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-10: before 20% (19 of 97), after 21% (9 of 42)

## Leakage
- Signals with any linked tender: 49. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-10: before 20% (19 of 97), after 21% (9 of 42). Holds.

## Organisations
- 86 organisations in the signals, 86 found as buyers in the corpus (86 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-31: Nakkilan kunta, Tattaran koulu (Nakkila): Tattaran koulu taas lakkautusuhan alla Nakkilassa – kosteusvaurioiden korjaus olisi kallista. [source](https://yle.fi/a/3-11954046)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named public building, expect a call from its owner (the municipality or wellbeing county) for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2022-05-31.  
  **Happened** 2021-10-19, 141 days later: Nakkilan kunta, Tattaran koulun kellarikerroksen korjausurakka. [hilma:2021-084035](https://www.hankintailmoitukset.fi/fi/public/procurement/59513/notice/84035/overview)
- **Saw** 2022-06-07: Mynämäen kunta, Laurin koulut (Mynämäki): Mynämäen Tarvaisten koulu ja päiväkoti aiotaan sulkea jo vuodenvaihteessa . [source](https://yle.fi/a/3-12479944)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named public building, expect a call from its owner (the municipality or wellbeing county) for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2023-06-07.  
  **Happened** 2023-03-16, 282 days later: Mynämäen kunta, Laurin koulu, Vaihe 3 / Urakka 2. [hilma:first-OLD-123183](https://www.hankintailmoitukset.fi/fi/public/procurement/84642/notice/123183/overview)
- **Saw** 2024-06-05: Tornion kaupunki, Tornion Kivirannan koulun (Tornio): Tornion Kivirannan koulun sisäilmaongelmien syitä etsitään edelleen. [source](https://yle.fi/a/74-20092376)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named public building, expect a call from its owner (the municipality or wellbeing county) for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2025-06-05.  
  **Happened** 2025-04-10, 309 days later: Tornion kaupunki, Kivirannan koulun pihan muutostyöt kesällä 2025. [hilma:2025-156254](https://www.hankintailmoitukset.fi/fi/public/procurement/107886/notice/156254/overview)
- **Saw** 2025-03-12: Sastamalan kaupunki, Muistolan koulussa (Sastamala): Muistolan koulussa opettajat ja oppilaat kärsivät sisäilmaongelmista – väistötiloja etsitään pikaisesti. [source](https://yle.fi/a/74-20149227)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named public building, expect a call from its owner (the municipality or wellbeing county) for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-04-17, 36 days later: Sastamalan kaupunki, Muistolan koulun väistötilat. [hilma:first-EF-23504](https://www.hankintailmoitukset.fi/fi/public/procedure/15950/enotice/23504/)
- **Saw** 2025-11-05: Seinäjoen kaupunki, Alakylän koulun (Seinäjoki): Lähes 200 vanhempaa vastustaa alakoulun siirtoa väistötiloihin Seinäjoella – ”Lapseni oireilee jo”. [source](https://yle.fi/a/74-20192154)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named public building, expect a call from its owner (the municipality or wellbeing county) for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2026-11-05.  
  **Happened** 2026-01-15, 71 days later: Seinäjoen kaupunki, Alakylän koulun peruskorjaus ja laajennus, ILMANVAIHTOURAKKA. [hilma:2026-038226](https://www.hankintailmoitukset.fi/fi/public/procedure/25495/enotice/38226/)

Signals with no tender (false alarms): 2021-01-12 Turun kaupunki; 2022-03-08 Turun kaupunki; 2023-09-07 Rovaniemen kaupunki.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27; [ted:827321-2026](https://ted.europa.eu/en/notice/-/detail/827321-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/infra-failures.md; card infra-failures-fi-buildings", "n_signals": 11, "hit_rate": 0.91, "median_lead_days": 189, "baseline": 0.48, "verdict": "PARTIAL", "text": "first pass: 10 of 11 already-matched notices, lift 1.82, n too small, no forward rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
