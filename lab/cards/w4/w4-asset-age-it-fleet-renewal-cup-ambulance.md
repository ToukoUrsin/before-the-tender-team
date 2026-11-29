# DEAD: Italy: project code to buy ambulances -> vehicle tender lot under a non-direct procedure quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 85% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 45 in the file, 45 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.4%: 2 of 45 (95% interval 1.2% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 46% (organisation level; after the signal: 91%; n=43) |
| Baseline 2: matched organisations without the signal | 79% (113 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.95 (95% interval 1.39 to 2.72) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 0.95 to 1.38) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 19 of 23 codes ever seen in a notice |
| Lead time (signal to tender) | median 71.0 days; middle half 71.0 to 71.0; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 2205; caught 0 (0%); missed 2205 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 45 | 4.4% (2) | 0% (0 of 2205) | 1.84 |
| balanced | 540 | 45 | 4.4% (2) | 0% (0 of 2205) | 1.95 |
| wide | 1095 | 2 | 0% (0) | 0% (0 of 2205) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45 scoreable signals (need 30)
- FAIL **hit rate**: 4.4%, 95% interval 1.2% to 15% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 13 of 13 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.95 (95% interval 1.39 to 2.72) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 85% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-14: before 4.4% (2 of 45), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 11. Same procedure as the signal: 0. Share not ahead: 85%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 45. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 23; already in a notice on or before the signal date: 19; only ever in awards, direct awards or prior notices (no call): 10.

## Out of time
- cut 2024-02-14: before 4.4% (2 of 45), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 28 organisations in the signals, 27 found as buyers in the corpus (4 exact name, 1 by name inside name, 1 by key words, 21 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-14: AZIENDA REGIONALE EMERGENZA SANITARIA- ARES 118, ACQUISTO DI MEZZI DI SOCCORSO PER TRASPORTO SANITARIO*VIA PORTUENSE 240*AMBULANZE E AUTOMEDICHE [ambulance] (J89I19000190002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J89I19000190002)  
  **Predicted** If a public body or transport company registers a project code to buy ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-04-25, 71 days later: AZIENDA REGIONALE PER L EMERGENZA SANITARIA ARES 118, AUTOMEDICHE. [anac:B16B18E3DF:J89I19000190002](https://dettaglio-cig.anticorruzione.it/cig/B16B18E3DF)
- **Saw** 2024-02-14: AZIENDA REGIONALE EMERGENZA SANITARIA- ARES 118, REINTERNALIZZAZIONE DEL SERVIZIO DI SOCCORSO DI EMERGENZA/URGENZA IN AREA EXTRAOSPEDALIERA - ANNUALITÀ 2022*VIA PORTUENSE 240*AMBULANZE E AUTOMEDICHE [ambulance] (J89I19000250002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J89I19000250002)  
  **Predicted** If a public body or transport company registers a project code to buy ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-04-25, 71 days later: AZIENDA REGIONALE PER L EMERGENZA SANITARIA ARES 118, AUTOMEDICHE. [anac:B16B18F4B2:J89I19000250002](https://dettaglio-cig.anticorruzione.it/cig/B16B18F4B2)

Signals with no tender (false alarms): 2024-02-14 AZIENDA SANITARIA PROVINCIALE DI COSENZA (B59I23001790002); 2024-02-14 AZIENDA SANITARIA PROVINCIALE DI CROTONE (E79I23000700006); 2024-02-14 ASL NAPOLI 2 NORD (G79J20003680002).
Tenders with no signal (misses): [ted:746666-2026](https://ted.europa.eu/en/notice/-/detail/746666-2026) 2026-10-28; [ted:748407-2026](https://ted.europa.eu/en/notice/-/detail/748407-2026) 2026-10-28; [ted:743485-2026](https://ted.europa.eu/en/notice/-/detail/743485-2026) 2026-10-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.
