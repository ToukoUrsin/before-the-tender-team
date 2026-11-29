# PARTIAL: Finland: a public building has to be vacated (indoor air, structure, fire) (tender side: TED plus every Hilma call from 2021)

**Idea.** When a Finnish public building is declared unusable, its owner tenders temporary modular premises and then the repair or replacement.
**Rule.** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Yle news search, one fixed query: 'väistötila' (temporary premises), articles 2021-01-01 to 2025-12-31

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.19 (95% interval 0.83 to 1.69) over a baseline of 37%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.17 (95% interval 0.82 to 1.66) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 89 in the file, 89 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 39 of 89 (95% interval 34% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 44%; n=89) |
| Baseline 2: matched organisations without the signal | 38% (28 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 1.19 (95% interval 0.83 to 1.69) |
| Lift over matched organisations | 1.17 (95% interval 0.82 to 1.66) |
| Lead time (signal to tender) | median 123.0 days; middle half 58.0 to 202.5; 92% at least 30 days ahead (n=39) |
| Real tenders in scope | 194; caught 82 (42%); missed 112 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the premises tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 89 | 29% (26) | 29% (56 of 194) | 1.20 |
| balanced | 365 | 89 | 44% (39) | 42% (82 of 194) | 1.19 |
| wide | 600 | 78 | 56% (44) | 59% (115 of 194) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 89 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 34% to 54% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.19 (95% interval 0.83 to 1.69) over a baseline of 37%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.17 (95% interval 0.82 to 1.66) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-29: before 47% (29 of 62), after 37% (10 of 27)

## Leakage
- Signals with any linked tender: 56. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-29: before 47% (29 of 62), after 37% (10 of 27). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (34 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-05: Turun kaupunki, Tuhansia varsinaissuomalaisia oppilaita väistötiloissa sisäilmaongelmien takia – Kunnat korjaavat ja rakentavat uusia kouluja urakalla [koulu] (3-11719076). [source](https://yle.fi/uutiset/3-11719076)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2022-01-05.  
  **Happened** 2021-02-10, 36 days later: Turun kaupunki, Turun Kaupunki: Luolavuoren yläkoulun siirrettävät väistötilat, Ruiskatu 8 -KVR-urakka . [hilma:2021-064373](https://www.hankintailmoitukset.fi/fi/public/procurement/45060/notice/64373/overview)
- **Saw** 2022-12-05: Porin kaupunki, Taidemuseo jalkautuu remontin ajaksi ympäri Poria [museo] (74-20007060). [source](https://yle.fi/a/74-20007060)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2023-12-05.  
  **Happened** 2023-08-21, 259 days later: Porin kaupunki / tekninen toimiala / tilayksikkö, Pasaasin päiväkoti. [hilma:2023-134842](https://www.hankintailmoitukset.fi/fi/public/procurement/91781/notice/134842/overview)
- **Saw** 2023-04-24: Turun kaupunki, Kireä aikataulu heikensi vanhemmille suunnattua viestintää – sisäilmaongelmat pakottivat Turun toimimaan nopeasti Jäkärlän ja Varissuon koulujen evakkopäätöksissä [varissuon koulu] (74-20028258). [source](https://yle.fi/a/74-20028258)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2024-04-23.  
  **Happened** 2023-11-06, 196 days later: Turun kaupunki, Varissuon koulun väistötilat, Talvitie 10, 20610 Turku. [ted:673721-2023](https://ted.europa.eu/en/notice/-/detail/673721-2023)
- **Saw** 2024-04-09: Ilmajoen kunta, Ilmajoella Herralan ja Palonkylän koulujen oppilaat siirtyvät väistötiloihin syksyllä [palonkylän koulu] (74-20082743). [source](https://yle.fi/a/74-20082743)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2025-04-09.  
  **Happened** 2024-06-03, 55 days later: Ilmajoen kunta, Väistötilat Herralan ja Palonkylän kouluille, Ilmajoki. [hilma:2024-145080](https://www.hankintailmoitukset.fi/fi/public/procurement/99013/notice/145080/overview)
- **Saw** 2025-09-18: Turun kaupunki, Varha aikoo ostaa Varissuon purkukuntoisen terveysaseman Turun kaupungilta – uuden soteaseman rakentaminen alkaa 2027 [terveysasema] (74-20183698). [source](https://yle.fi/a/74-20183698)  
  **Predicted** If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days. Window closes 2026-09-18.  
  **Happened** 2026-01-19, 123 days later: Turun kaupunki, Turun Lyseon ja Rieskalähteen koulujen lisätilat, Paltankatu 2. [ted:35279-2026](https://ted.europa.eu/en/notice/-/detail/35279-2026)

Signals with no tender (false alarms): 2021-02-08 Akaan kaupunki (3-11779282); 2022-12-13 Ylöjärven kaupunki (74-20008566); 2024-04-29 Ruskon kunta (74-20086358).
Tenders with no signal (misses): [hilma:2026-060549](https://www.hankintailmoitukset.fi/fi/public/procedure/38996/enotice/60549/) 2026-10-22; [hilma:2026-053099](https://www.hankintailmoitukset.fi/fi/public/procedure/35074/enotice/53099/) 2026-07-03; [hilma:2026-053569](https://www.hankintailmoitukset.fi/fi/public/procedure/34734/enotice/53569/) 2026-06-25.

## Earlier claim
- {"where": "signals_summary.csv row infra-failures; infra-failures.md", "n_signals": null, "hit_rate": null, "median_lead_days": 189, "baseline": null, "verdict": "PARTIAL", "text": "9 hard pairs, lead 36-578 days, median 189; backward: 10 of 12 failure-caused TED temporary-premises procedures had a prior public signal; forward rate not measured"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-near-miss-fi-hilma-calls-2021-firstpub.jsonl (63110 tenders). Thresholds: lab/bench.py, top of file.
