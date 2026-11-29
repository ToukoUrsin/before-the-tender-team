# DEAD: Finland: census of schools that are in temporary premises (Yle survey of all municipalities, 6 Aug 2025)

**Idea.** A school that is in temporary premises will get a renovation, demolition or new-build tender.
**Rule.** If a school is listed as being in temporary premises in the August 2025 census, expect a call from the municipality that names the school (temporary premises, design, repair, demolition or rebuilding) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle survey of all mainland municipalities, data embedded in the article's data app (280 municipalities answered, 12 missing)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.70, interval 0.40 to 1.20, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 135 in the file, 135 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 18 of 135 (95% interval 8.6% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 13%; n=135) |
| Baseline 2: matched organisations without the signal | 0% (143 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 0.70 (95% interval 0.40 to 1.20) |
| Lift over matched organisations | 37.00 (95% interval 2.25 to 607.84) |
| Lead time (signal to tender) | median 176.5 days; middle half 71.0 to 212.8; 89% at least 30 days ahead (n=18) |
| Real tenders in scope | 1685; caught 78 (4.6%); missed 1607 |
| Of those in Viran's dataset | 76 in scope, 7 caught |

## What to tune: how long we wait for the school's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 135 | 7.4% (10) | 2.5% (42 of 1685) | 0.72 |
| balanced | 365 | 135 | 13% (18) | 4.6% (78 of 1685) | 0.70 |
| wide | 478 | 135 | 14% (19) | 4.8% (80 of 1685) | 0.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 135 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.6% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.70 (95% interval 0.40 to 1.20) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 37.00 (95% interval 2.25 to 607.84) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 176.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-08-06: before 13% (18 of 135), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-06: before 13% (18 of 135), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 67 organisations in the signals, 67 found as buyers in the corpus (67 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-06: Paraisten kaupunki, Malmin koulu (Parainen): in temporary premises in autumn 2025; reason: Koulua remontoidaan. [source](https://yle.fi/a/74-20173611)  
  **Predicted** If a school is listed as being in temporary premises in the August 2025 census, expect a call from the municipality that names the school (temporary premises, design, repair, demolition or rebuilding) within 365 days. Window closes 2026-08-06.  
  **Happened** 2026-01-27, 174 days later: Pargas stad - Paraisten kaupunki, Tarjouspyyntö: Malmin koulun teknisen työn kone- ja laitehankinta, G-osa. [hilma:2026-039207](https://www.hankintailmoitukset.fi/fi/public/procedure/26115/enotice/39207/)
- **Saw** 2025-08-06: Oriveden kaupunki, Rovastinkankaan koulu (Orivesi): in temporary premises in autumn 2025; reason: Uuden laajennusosan rakentaminen. [source](https://yle.fi/a/74-20173611)  
  **Predicted** If a school is listed as being in temporary premises in the August 2025 census, expect a call from the municipality that names the school (temporary premises, design, repair, demolition or rebuilding) within 365 days. Window closes 2026-08-06.  
  **Happened** 2025-10-10, 65 days later: Oriveden kaupunki, Oriveden kaupungin kiinteistöjen piha-alueiden talvihoitourakat talvikausille 2025-2026 ja 2026 -2027 ja optio kaudelle 2027-2028. [ted:665677-2025](https://ted.europa.eu/en/notice/-/detail/665677-2025)
- **Saw** 2025-08-06: Laitilan kaupunki, Varppeen koulu (Laitila): in temporary premises in autumn 2025; reason: Sisäilmaongelmat, sisätilaremontti, julkisivuremontti. [source](https://yle.fi/a/74-20173611)  
  **Predicted** If a school is listed as being in temporary premises in the August 2025 census, expect a call from the municipality that names the school (temporary premises, design, repair, demolition or rebuilding) within 365 days. Window closes 2026-08-06.  
  **Happened** 2026-03-06, 212 days later: Laitilan kaupunki, Varppeen koulun lähiliikuntapaikan rakentaminen / maanrakennusurakka. [hilma:2026-043019](https://www.hankintailmoitukset.fi/fi/public/procedure/28663/enotice/43019/)
- **Saw** 2025-08-06: Nurmijärven kunta, Urheilupuiston koulu (Nurmijärvi): in temporary premises in autumn 2025; reason: Sisäilmaongelmat. [source](https://yle.fi/a/74-20173611)  
  **Predicted** If a school is listed as being in temporary premises in the August 2025 census, expect a call from the municipality that names the school (temporary premises, design, repair, demolition or rebuilding) within 365 days. Window closes 2026-08-06.  
  **Happened** 2025-09-01, 26 days later: Nurmijärven kunta, Urheilupuiston koulu. [ted:568240-2025](https://ted.europa.eu/en/notice/-/detail/568240-2025)
- **Saw** 2025-08-06: Sastamalan kaupunki, Muistolan koulu (yksittäisiä luokkia vuorotellen) (Sastamala): in temporary premises in autumn 2025; reason: Äetsän koulu: Kuntotutkimukset\nMuistolan koulu: Tiivistysremontti. [source](https://yle.fi/a/74-20173611)  
  **Predicted** If a school is listed as being in temporary premises in the August 2025 census, expect a call from the municipality that names the school (temporary premises, design, repair, demolition or rebuilding) within 365 days. Window closes 2026-08-06.  
  **Happened** 2026-04-14, 251 days later: Sastamalan kaupunki, Muistolan koulun purku. [hilma:2026-046389](https://www.hankintailmoitukset.fi/fi/public/procedure/30932/enotice/46389/)

Signals with no tender (false alarms): 2025-08-06 Auran kunta; 2025-08-06 Joensuun kaupunki; 2025-08-06 Rovaniemen kaupunki.
Tenders with no signal (misses): [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27; [ted:827321-2026](https://ted.europa.eu/en/notice/-/detail/827321-2026) 2026-11-27; [ted:821594-2026](https://ted.europa.eu/en/notice/-/detail/821594-2026) 2026-11-26.

## Earlier claim
- {"where": "wave 4 brief (Nordic registers of indoor-air findings); not measured before", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
