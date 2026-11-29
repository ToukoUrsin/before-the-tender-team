# PARTIAL: Finland, Helsinki: the education division's indoor-air working group first lists a named school or daycare

**Idea.** A city's own indoor-air working group publishes after each meeting which buildings it follows; the first time a school or daycare is on that list is an early, primary-source sign of repairs, temporary premises or a renovation tender.
**Rule.** If the indoor-air working group of the City of Helsinki's education division first lists a named school or daycare among the sites it follows, expect a call from the city for temporary premises, design, repair, renovation, demolition or rebuilding that names the building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** City of Helsinki, education division (Kasko) indoor-air working group: meeting bulletins, all 41 published Aug 2018 to Sep 2026

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 2.31 (95% interval 0.76 to 7.03) over a baseline of 17%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 19.00 (95% interval 1.18 to 305.89) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-06-13: before 56% (9 of 16), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 26 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 9 of 20 (95% interval 26% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 44%; n=16) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 2.31 (95% interval 0.76 to 7.03) |
| Lift over matched organisations | 19.00 (95% interval 1.18 to 305.89) |
| Lead time (signal to tender) | median 534.0 days; middle half 335.0 to 626.0; 100% at least 30 days ahead (n=9) |
| Real tenders in scope | 1151; caught 17 (1.5%); missed 1134 |
| Of those in Viran's dataset | 30 in scope, 0 caught |

## What to tune: how long we wait for the building's tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 23 | 13% (3) | 0.4% (5 of 1151) | 1.08 |
| balanced | 730 | 20 | 45% (9) | 1.5% (17 of 1151) | 2.31 |
| wide | 1095 | 16 | 56% (9) | 1.7% (19 of 1151) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 26% to 66% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.31 (95% interval 0.76 to 7.03) over a baseline of 17%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 19.00 (95% interval 1.18 to 305.89) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 26 of 26 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 534.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-13: before 56% (9 of 16), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 26. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-13: before 56% (9 of 16), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-15: Helsingin kaupunki, kaupunkiympäristön toimiala, Malmin peruskoulu (school): first listed among the followed indoor-air sites in the bulletin of the meeting of 2021-05-11. [source](https://www.hel.fi/static/liitteet/kaupunkiymparisto/asuminen-ja-ymparisto/sisailma/sisailmaryhma-kasko/kasko-sisailmatyoryhma-kokoustiedote-2021-05-11.pdf)  
  **Predicted** If the indoor-air working group of the City of Helsinki's education division first lists a named school or daycare among the sites it follows, expect a call from the city for temporary premises, design, repair, renovation, demolition or rebuilding that names the building within 730 days. Window closes 2023-06-15.  
  **Happened** 2022-12-01, 534 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Kotinummenpuiston paviljonki, Tilaelementtirakennuksen kokonaistoimitus, Malmin peruskoulun väistötila. [hilma:first-OLD-114602](https://www.hankintailmoitukset.fi/fi/public/procurement/79156/notice/114602/overview)
- **Saw** 2022-12-15: Helsingin kaupunki, kaupunkiympäristön toimiala, Päiväkoti Lammikko (daycare): first listed among the followed indoor-air sites in the bulletin of the meeting of 2022-11-15. [source](https://www.hel.fi/static/liitteet/kaupunkiymparisto/asuminen-ja-ymparisto/sisailma/sisailmaryhma-kasko/kasko-sisailmatyoryhma-kokoustiedote-2022-11-15.pdf)  
  **Predicted** If the indoor-air working group of the City of Helsinki's education division first lists a named school or daycare among the sites it follows, expect a call from the city for temporary premises, design, repair, renovation, demolition or rebuilding that names the building within 730 days. Window closes 2024-12-14.  
  **Happened** 2023-11-15, 335 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Lpk Lammikon ja lp Lammen väistötilojen tilaelementtirakennuksen kokonaistoimitus. [hilma:2023-139553](https://www.hankintailmoitukset.fi/fi/public/procurement/94616/notice/139553/overview)
- **Saw** 2023-03-20: Helsingin kaupunki, kaupunkiympäristön toimiala, Latokartanon peruskoulu (school): first listed among the followed indoor-air sites in the bulletin of the meeting of 2023-02-16. [source](https://www.hel.fi/static/liitteet/kaupunkiymparisto/asuminen-ja-ymparisto/sisailma/sisailmaryhma-kasko/kasko-sisailmatyoryhma-kokoustiedote-2023-02-16.pdf)  
  **Predicted** If the indoor-air working group of the City of Helsinki's education division first lists a named school or daycare among the sites it follows, expect a call from the city for temporary premises, design, repair, renovation, demolition or rebuilding that names the building within 730 days. Window closes 2025-03-19.  
  **Happened** 2024-12-05, 626 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Latokartanon peruskoulun lisätila, tilaelementtirakennuksen kokonaistoimitus. [hilma:2024-151594](https://www.hankintailmoitukset.fi/fi/public/procurement/104212/notice/151594/overview)
- **Saw** 2023-06-13: Helsingin kaupunki, kaupunkiympäristön toimiala, Aurinkolahden peruskoulu (school): first listed among the followed indoor-air sites in the bulletin of the meeting of 2023-05-09. [source](https://www.hel.fi/static/liitteet/kaupunkiymparisto/asuminen-ja-ymparisto/sisailma/sisailmaryhma-kasko/kasko-sisailmatyoryhma-kokoustiedote-2023-05-09.pdf)  
  **Predicted** If the indoor-air working group of the City of Helsinki's education division first lists a named school or daycare among the sites it follows, expect a call from the city for temporary premises, design, repair, renovation, demolition or rebuilding that names the building within 730 days. Window closes 2025-06-12.  
  **Happened** 2023-09-05, 84 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Aurinkolahden peruskoulu ja päiväkoti Auringonpilkku, rakennustekninen korjaus, kokonaisurakka. [hilma:2023-135950](https://www.hankintailmoitukset.fi/fi/public/procurement/92405/notice/135950/overview)
- **Saw** 2023-06-13: Helsingin kaupunki, kaupunkiympäristön toimiala, Puistolan peruskoulu (school): first listed among the followed indoor-air sites in the bulletin of the meeting of 2023-05-09. [source](https://www.hel.fi/static/liitteet/kaupunkiymparisto/asuminen-ja-ymparisto/sisailma/sisailmaryhma-kasko/kasko-sisailmatyoryhma-kokoustiedote-2023-05-09.pdf)  
  **Predicted** If the indoor-air working group of the City of Helsinki's education division first lists a named school or daycare among the sites it follows, expect a call from the city for temporary premises, design, repair, renovation, demolition or rebuilding that names the building within 730 days. Window closes 2025-06-12.  
  **Happened** 2025-04-13, 670 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Puistolan peruskoulu, päiväkoti, leikkipuisto ja liikuntahalli, korvaava uudisrakennus, projektinjohtourakka. [hilma:first-EF-23236](https://www.hankintailmoitukset.fi/fi/public/procedure/15761/enotice/23236/)

Signals with no tender (false alarms): 2021-06-15 Helsingin kaupunki, kaupunkiympäristön toimiala; 2022-01-27 Helsingin kaupunki, kaupunkiympäristön toimiala; 2023-06-13 Helsingin kaupunki, kaupunkiympäristön toimiala.
Tenders with no signal (misses): [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27; [ted:827321-2026](https://ted.europa.eu/en/notice/-/detail/827321-2026) 2026-11-27; [ted:822899-2026](https://ted.europa.eu/en/notice/-/detail/822899-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/w4-shocks-audits.md section I", "n_signals": 20, "hit_rate": 0.25, "median_lead_days": 349, "baseline": null, "verdict": "PARTIAL", "text": "own count, title match, read by hand: 5 of 20 within 730 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub.jsonl (69893 tenders). Thresholds: lab/bench.py, top of file.
