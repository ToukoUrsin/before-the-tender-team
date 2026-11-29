# PROVEN: Finland: Yle reports a named school or daycare damaged, closing or moving to temporary premises

**Idea.** When the public broadcaster first reports that a named school or daycare has indoor-air or moisture damage, is closing or is moving to temporary premises, the municipality soon tenders temporary premises, repair, demolition or a new building, naming it.
**Rule.** If Yle first reports that a named school or daycare has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle (Finnish public broadcaster) article search API, all articles 2017 to 28 Nov 2026 matching 35 failure words

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 166 in the file, 147 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 50 of 147 (95% interval 27% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 34%; n=147) |
| Baseline 2: matched organisations without the signal | 0% (130 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 2.55 (95% interval 1.60 to 4.07) |
| Lift over matched organisations | 101.00 (95% interval 6.29 to 1621.87) |
| Lead time (signal to tender) | median 125.5 days; middle half 69.5 to 229.8; 94% at least 30 days ahead (n=50) |
| Real tenders in scope | 7827; caught 88 (1.1%); missed 7739 |
| Of those in Viran's dataset | 119 in scope, 0 caught |

## What to tune: how long we wait for the building's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 156 | 21% (32) | 0.7% (56 of 7827) | 2.66 |
| balanced | 365 | 147 | 34% (50) | 1.1% (88 of 7827) | 2.55 |
| wide | 730 | 120 | 42% (50) | 1.9% (150 of 7827) | 1.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 147 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 27% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.55 (95% interval 1.60 to 4.07) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 101.00 (95% interval 6.29 to 1621.87) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 125.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-27: before 35% (36 of 103), after 32% (14 of 44)

## Leakage
- Signals with any linked tender: 66. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-27: before 35% (36 of 103), after 32% (14 of 44). Holds.

## Organisations
- 71 organisations in the signals, 71 found as buyers in the corpus (71 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-26: Siilinjärven kunta, Siilinjärven Suininlahden koululle (Siilinjärvi): Siilinjärven Suininlahden koululle kaavaillaan lisätilaa viipalerakennuksilla. [source](https://yle.fi/a/74-20002416)  
  **Predicted** If Yle first reports that a named school or daycare has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2023-10-26.  
  **Happened** 2023-01-03, 69 days later: Siilinjärven kunta, Suininlahden koulun väistötilat. [hilma:2023-116665](https://www.hankintailmoitukset.fi/fi/public/procurement/80431/notice/116665/overview)
- **Saw** 2023-01-19: Kiuruveden kaupunki, Nivan alakoulun (Kiuruvesi): Kiuruveden yläkoulun ja Nivan alakoulun sisäilmatutkimuksissa paljastui laajoja ja kiireellisiä korjaustarpeita. [source](https://yle.fi/a/74-20013723)  
  **Predicted** If Yle first reports that a named school or daycare has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2024-01-19.  
  **Happened** 2023-05-24, 125 days later: Kiuruveden kaupunki, Kiuruveden kaupunki - Ilmanvaihtojärjestelmien puhdistus, ilmamäärien säädöt ja mittaukset, Nivan koulu, alakoulu . [hilma:2023-129306](https://www.hankintailmoitukset.fi/fi/public/procurement/88623/notice/129306/overview)
- **Saw** 2023-04-12: Tampereen kaupunki, Lamminpään koulun (Tampere): Koulujen väistötilaksi kunnostettavan Pyynikintie 2 -kiinteistön perusparannus viivästyy  – isot vaikutukset kouluihin ja oppilaisiin. [source](https://yle.fi/a/74-20026770)  
  **Predicted** If Yle first reports that a named school or daycare has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2024-04-11.  
  **Happened** 2023-11-27, 229 days later: Tampereen Tilapalvelut Oy, Lamminpään koulu 2.rakennus, (uudisrakennus), Tampere. [ted:719189-2023](https://ted.europa.eu/en/notice/-/detail/719189-2023)
- **Saw** 2023-04-12: Tampereen kaupunki, Lyseon lukion (Tampere): Koulujen väistötilaksi kunnostettavan Pyynikintie 2 -kiinteistön perusparannus viivästyy  – isot vaikutukset kouluihin ja oppilaisiin. [source](https://yle.fi/a/74-20026770)  
  **Predicted** If Yle first reports that a named school or daycare has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2024-04-11.  
  **Happened** 2023-05-17, 35 days later: Tampereen Tilapalvelut Oy, Tampereen Lyseon lukio perusparannus rakennus- ja talotekniikkaurakat. [ted:293954-2023](https://ted.europa.eu/en/notice/-/detail/293954-2023)
- **Saw** 2024-05-13: Tornion kaupunki, Isopalon päiväkoti (Tornio): Isopalon päiväkoti Torniossa suljetaan sisäilmaongelmien vuoksi. [source](https://yle.fi/a/74-20088433)  
  **Predicted** If Yle first reports that a named school or daycare has indoor-air, mould or moisture damage, is closing, is to be demolished or moves to temporary premises, expect a call from the municipality for temporary premises, survey, design, repair, demolition or rebuilding that names the building within 365 days. Window closes 2025-05-13.  
  **Happened** 2025-03-05, 296 days later: Tornion kaupunki, Isopalon päiväkodin rakenne-, geotekniikka-, LVIA-, akustiikka- ja sähkösuunnittelu. [hilma:first-OLD-154592](https://www.hankintailmoitukset.fi/fi/public/procurement/106586/notice/154592/overview)

Signals with no tender (false alarms): 2021-01-13 Kokkolan kaupunki; 2022-04-26 Ylöjärven kaupunki; 2024-01-10 Nokian kaupunki.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:821594-2026](https://ted.europa.eu/en/notice/-/detail/821594-2026) 2026-11-26; [hilma:2026-063243](https://www.hankintailmoitukset.fi/fi/public/procedure/40910/enotice/63243/) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/infra-failures.md; card infra-failures-fi-buildings", "n_signals": 11, "hit_rate": 0.91, "median_lead_days": 189, "baseline": 0.48, "verdict": "PARTIAL", "text": "first pass: 10 of 11 already-matched notices, lift 1.82, n too small, no forward rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
