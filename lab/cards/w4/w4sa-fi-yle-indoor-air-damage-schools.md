# PROVEN: Finland: Yle first reports indoor-air, mould or moisture damage in a named school or daycare

**Idea.** When the public broadcaster first reports indoor-air or moisture damage in a named school or daycare, the municipality soon tenders temporary premises, repair, demolition or a new building, naming it.
**Rule.** If Yle first reports indoor-air, mould or moisture damage in a named school or daycare, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle (Finnish public broadcaster) article search API, all articles 2017 to 28 Nov 2026 matching 35 failure words

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 97 in the file, 82 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 27 of 82 (95% interval 24% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 33%; n=82) |
| Baseline 2: matched organisations without the signal | 0% (119 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 2.52 (95% interval 1.34 to 4.73) |
| Lift over matched organisations | 55.00 (95% interval 3.41 to 886.85) |
| Lead time (signal to tender) | median 189.0 days; middle half 82.5 to 288.0; 96% at least 30 days ahead (n=27) |
| Real tenders in scope | 7174; caught 45 (0.6%); missed 7129 |
| Of those in Viran's dataset | 114 in scope, 0 caught |

## What to tune: how long we wait for the building's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 88 | 15% (13) | 0.3% (24 of 7174) | 1.80 |
| balanced | 365 | 82 | 33% (27) | 0.6% (45 of 7174) | 2.52 |
| wide | 730 | 64 | 39% (25) | 1.1% (82 of 7174) | 2.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 82 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 24% to 44% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.52 (95% interval 1.34 to 4.73) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 55.00 (95% interval 3.41 to 886.85) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 189.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-08: before 33% (19 of 57), after 32% (8 of 25)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-08: before 33% (19 of 57), after 32% (8 of 25). Holds.

## Organisations
- 58 organisations in the signals, 58 found as buyers in the corpus (58 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-07: Mynämäen kunta, Laurin koulut (Mynämäki): Mynämäen Tarvaisten koulu ja päiväkoti aiotaan sulkea jo vuodenvaihteessa . [source](https://yle.fi/a/3-12479944)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named school or daycare, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2023-06-07.  
  **Happened** 2023-03-16, 282 days later: Mynämäen kunta, Laurin koulu, Vaihe 3 / Urakka 2. [hilma:first-OLD-123183](https://www.hankintailmoitukset.fi/fi/public/procurement/84642/notice/123183/overview)
- **Saw** 2023-02-27: Oulun kaupunki, Osa Oulun ammattikorkeakoulun (Oulu): Osa Oulun ammattikorkeakoulun opiskelijoista siirretään väistötiloihin Kontinkankaan sisäilmaongelmien takia. [source](https://yle.fi/a/74-20020010)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named school or daycare, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2024-02-27.  
  **Happened** 2023-09-04, 189 days later: Oulun kaupunki, Oppilaskuljetuspalveluiden hankinta - väistökuljetukset lv. 2023-2025. [hilma:2023-135784](https://www.hankintailmoitukset.fi/fi/public/procurement/92296/notice/135784/overview)
- **Saw** 2024-06-05: Tornion kaupunki, Tornion Kivirannan koulun (Tornio): Tornion Kivirannan koulun sisäilmaongelmien syitä etsitään edelleen. [source](https://yle.fi/a/74-20092376)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named school or daycare, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2025-06-05.  
  **Happened** 2025-04-10, 309 days later: Tornion kaupunki, Kivirannan koulun pihan muutostyöt kesällä 2025. [hilma:2025-156254](https://www.hankintailmoitukset.fi/fi/public/procurement/107886/notice/156254/overview)
- **Saw** 2025-03-12: Sastamalan kaupunki, Muistolan koulussa (Sastamala): Muistolan koulussa opettajat ja oppilaat kärsivät sisäilmaongelmista – väistötiloja etsitään pikaisesti. [source](https://yle.fi/a/74-20149227)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named school or daycare, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-04-17, 36 days later: Sastamalan kaupunki, Muistolan koulun väistötilat. [hilma:first-EF-23504](https://www.hankintailmoitukset.fi/fi/public/procedure/15950/enotice/23504/)
- **Saw** 2025-11-05: Seinäjoen kaupunki, Alakylän koulun (Seinäjoki): Lähes 200 vanhempaa vastustaa alakoulun siirtoa väistötiloihin Seinäjoella – ”Lapseni oireilee jo”. [source](https://yle.fi/a/74-20192154)  
  **Predicted** If Yle first reports indoor-air, mould or moisture damage in a named school or daycare, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2026-11-05.  
  **Happened** 2026-01-15, 71 days later: Seinäjoen kaupunki, Alakylän koulun peruskorjaus ja laajennus, PUTKIURAKKA. [hilma:2026-038227](https://www.hankintailmoitukset.fi/fi/public/procedure/25496/enotice/38227/)

Signals with no tender (false alarms): 2021-01-13 Kokkolan kaupunki; 2022-04-08 Lahden kaupunki; 2023-08-22 Muuramen kunta.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:821594-2026](https://ted.europa.eu/en/notice/-/detail/821594-2026) 2026-11-26; [hilma:2026-063243](https://www.hankintailmoitukset.fi/fi/public/procedure/40910/enotice/63243/) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/infra-failures.md; card infra-failures-fi-buildings", "n_signals": 11, "hit_rate": 0.91, "median_lead_days": 189, "baseline": 0.48, "verdict": "PARTIAL", "text": "first pass: 10 of 11 already-matched notices, lift 1.82, n too small, no forward rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
