# PROVEN: Finland: a call for temporary premises for a named school or public building, then the main works call

**Idea.** A municipality that tenders temporary premises (modular units, pavilions) for a named building is about to renovate, demolish or replace that building: the main works or design call follows.
**Rule.** If a Finnish municipality publishes a call for temporary premises for a named building, expect a call from the same owner for the design, renovation, demolition or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Hilma (Finnish national notice portal), every call 2021 to 27 Nov 2026 whose title has a temporary-premises word and a named building

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 97 in the file, 76 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 27 of 76 (95% interval 26% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 32%; n=65) |
| Baseline 2: matched organisations without the signal | 0% (97 control organisations) |
| Same organisations, same length of time just before the signal | 2.3% |
| Lift over random days | 5.68 (95% interval 2.01 to 16.03) |
| Lift over matched organisations | 55.00 (95% interval 3.42 to 885.70) |
| Lead time (signal to tender) | median 170.0 days; middle half 50.0 to 428.5; 78% at least 30 days ahead (n=27) |
| Real tenders in scope | 4395; caught 103 (2.3%); missed 4292 |
| Of those in Viran's dataset | 69 in scope, 2 caught |

## What to tune: how long we wait for the main works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 88 | 25% (22) | 1.1% (50 of 4395) | 2.25 |
| balanced | 730 | 76 | 36% (27) | 2.3% (103 of 4395) | 5.68 |
| wide | 1095 | 58 | 43% (25) | 2.7% (119 of 4395) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 76 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 26% to 47% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.68 (95% interval 2.01 to 16.03) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 55.00 (95% interval 3.42 to 885.70) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 170.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-04: before 38% (20 of 53), after 30% (7 of 23)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-04: before 38% (20 of 53), after 30% (7 of 23). Holds.

## Organisations
- 53 organisations in the signals, 53 found as buyers in the corpus (52 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-19: Pargas stad - Paraisten kaupunki, Träski koulu: Träskin koulun laajennus vuokrattavilla tilaelementeillä. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/49990/notice/68173/overview)  
  **Predicted** If a Finnish municipality publishes a call for temporary premises for a named building, expect a call from the same owner for the design, renovation, demolition or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2023-03-19.  
  **Happened** 2021-05-03, 45 days later: Pargas stad - Paraisten kaupunki, Träskin koulun osittainen purkaminen . [hilma:first-OLD-72452](https://www.hankintailmoitukset.fi/fi/public/procurement/52830/notice/72452/overview)
- **Saw** 2021-08-18: Äänekosken kaupunki, Koivisto päiväko: Koiviston päiväkodin väistötilat, Äänekoski. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/57079/notice/80152/overview)  
  **Predicted** If a Finnish municipality publishes a call for temporary premises for a named building, expect a call from the same owner for the design, renovation, demolition or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2023-08-18.  
  **Happened** 2023-03-29, 588 days later: Äänekosken kaupunki, Koiviston päiväkodin rakennusurakka. [hilma:2023-124421](https://www.hankintailmoitukset.fi/fi/public/procurement/85415/notice/124421/overview)
- **Saw** 2021-10-05: Hämeenlinnan kaupunki, Ruununmylly koulu: KVR-urakka, Ruununmyllyn koulun väistötilat. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/59048/notice/83291/overview)  
  **Predicted** If a Finnish municipality publishes a call for temporary premises for a named building, expect a call from the same owner for the design, renovation, demolition or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2023-10-05.  
  **Happened** 2022-03-24, 170 days later: Hämeenlinnan kaupunki, Kokonaisurakka, peruskorjaus, Ruununmyllyn koulu. [hilma:2022-096868](https://www.hankintailmoitukset.fi/fi/public/procurement/67894/notice/96868/overview)
- **Saw** 2021-12-24: Lahden kaupunki, Mukkula koulu: Mukkulan koulun väistötilat, Lahti. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/62514/notice/88542/overview)  
  **Predicted** If a Finnish municipality publishes a call for temporary premises for a named building, expect a call from the same owner for the design, renovation, demolition or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2023-12-24.  
  **Happened** 2021-12-27, 3 days later: Lahden kaupunki, Mukkulan koulun väistötilat, Lahti. [ted:665580-2021](https://ted.europa.eu/en/notice/-/detail/665580-2021)
- **Saw** 2023-03-10: Paimion kaupunki, Kriivari koulu: Kriivarin koulun väistötila, Paimio. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/84320/notice/122706/overview)  
  **Predicted** If a Finnish municipality publishes a call for temporary premises for a named building, expect a call from the same owner for the design, renovation, demolition or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2025-03-09.  
  **Happened** 2024-04-20, 407 days later: Paimion kaupunki, Kriivarin koulun laajennus- ja peruskorjausurakka (jaettu urakka), Paimio. [hilma:first-EF-8562](https://www.hankintailmoitukset.fi/fi/public/procedure/6590/enotice/8562/)

Signals with no tender (false alarms): 2021-02-09 Turun kaupunki; 2022-02-16 Liedon kunta; 2023-10-04 Helsingin kaupunki, kaupunkiympäristön toimiala.
Tenders with no signal (misses): [hilma:2026-063271](https://www.hankintailmoitukset.fi/fi/public/procedure/40927/enotice/63271/) 2026-11-26; [hilma:2026-063104](https://www.hankintailmoitukset.fi/fi/public/procedure/40835/enotice/63104/) 2026-11-25; [ted:816215-2026](https://ted.europa.eu/en/notice/-/detail/816215-2026) 2026-11-24.

## Earlier claim
- {"where": "wave 4 brief (indoor-air: temporary premises tender, then renovation or new build); not measured before", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4sa-fi-hilma-calls-2021-firstpub-no-temp.jsonl (69637 tenders). Thresholds: lab/bench.py, top of file.
