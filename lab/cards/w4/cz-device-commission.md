# PARTIAL: Czechia: device commission opinions (permission to buy a named device)

**Idea.** When the Czech Ministry of Health device commission issues an opinion for a named hospital and a named device, that hospital tenders that device within a year.
**Rule.** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Czech Ministry of Health device commission (Přístrojová komise) opinion PDFs, ppo.mzcr.cz

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.22 (95% interval 1.09 to 1.36) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1212 in the file, 872 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 399 of 872 (95% interval 42% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 46%; n=872) |
| Baseline 2: matched organisations without the signal | 5.3% (109 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.22 (95% interval 1.09 to 1.36) |
| Lift over matched organisations | 8.52 (95% interval 6.39 to 11.36) |
| Lead time (signal to tender) | median 149.0 days; middle half 58.0 to 247.0; 88% at least 30 days ahead (n=399) |
| Real tenders in scope | 15498; caught 912 (5.9%); missed 14586 |
| Of those in Viran's dataset | 54 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 889 | 36% (321) | 4.0% (623 of 15498) | 1.12 |
| balanced | 365 | 872 | 46% (399) | 5.9% (912 of 15498) | 1.22 |
| wide | 730 | 735 | 71% (523) | 11% (1742 of 15498) | 1.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 872 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 42% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.22 (95% interval 1.09 to 1.36) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.52 (95% interval 6.39 to 11.36) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 149.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-17: before 44% (272 of 617), after 50% (127 of 255)

## Leakage
- Signals with any linked tender: 728. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-17: before 44% (272 of 617), after 50% (127 of 255). Holds.

## Organisations
- 288 organisations in the signals, 149 found as buyers in the corpus (124 exact name, 15 by name inside name, 10 by key words, 0 by national id); 139 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-24: Fakultní nemocnice Ostrava, device class ep; new; file name: fn ostrava elektrofyziologicky modul 2 ks (commission meeting 2021-03-05). [source](https://ppo.mzcr.cz/upload/files/jednani-videokonference-5-3-2021-nove-kapacity-stanovisko-fn-ostrava-elektrofyziologicky-modul-2-ks-605b66770e5bd.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2022-03-24.  
  **Happened** 2021-11-26, 247 days later: Fakultní nemocnice Ostrava, „Intraoperační elektrofyziologický monitoring“. [ted:602984-2021](https://ted.europa.eu/en/notice/-/detail/602984-2021)
- **Saw** 2021-04-12: Fakultní nemocnice v Motole, device class spect; renewal; file name: fn v motole spect ct (commission meeting 2021-03-14). [source](https://ppo.mzcr.cz/upload/files/jednani-per-rollam-12-14-3-2021-obnovy-stanovisko-fn-v-motole-spect-ct-6074a8b8d09e3.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2022-04-12.  
  **Happened** 2021-09-08, 149 days later: Fakultní nemocnice v Motole, FN Motol - Sety k separátoru krevních elementů Spectra Optia. [ted:453317-2021](https://ted.europa.eu/en/notice/-/detail/453317-2021)
- **Saw** 2021-04-12: Fakultní nemocnice v Motole, device class xray; renewal; file name: fn v motole skiagrafie detska i (commission meeting 2021-03-14). [source](https://ppo.mzcr.cz/upload/files/jednani-per-rollam-12-14-3-2021-obnovy-stanovisko-fn-v-motole-skiagrafie-detska-i-6074a87e4aa3a.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2022-04-12.  
  **Happened** 2021-06-09, 58 days later: Fakultní nemocnice v Motole, FN Motol - Skiaskopicko-skiagrafický systém pro gastroenterologické výkony. [ted:288614-2021](https://ted.europa.eu/en/notice/-/detail/288614-2021)
- **Saw** 2023-09-17: Krajská nemocnice T. Bati, a. s., device class stem:exosko,neuroc; renewal; file name: krajska nemocnice t bati a s exoskop pro neurochrurgii obnova (commission meeting 2023-09-06). [source](https://ppo.mzcr.cz/upload/files/jednani-6-9-2023-obnovy-13-stanovisko-krajska-nemocnice-t-bati-a-s-exoskop-pro-neurochrurgii-obnova-6506d1e9bcdd0.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2024-09-16.  
  **Happened** 2024-08-08, 326 days later: Krajská nemocnice T. Bati, a. s., Exoskop – digitální operační mikroskop. [ted:478785-2024](https://ted.europa.eu/en/notice/-/detail/478785-2024)
- **Saw** 2025-07-02: Masarykův onkologický ústav, device class lab-line; renewal; file name: masarykuv onkologicky ustav geneticky analyzator s ivdr certifikaci (commission meeting 2025-06-11). [source](https://ppo.mzcr.cz/upload/files/jednani-11-cervna-2025-obnovy-36-stanovisko-pk-masarykuv-onkologicky-ustav-geneticky-analyzator-s-ivdr-certifikaci-6864e997d51c8.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2026-07-02.  
  **Happened** 2025-07-23, 21 days later: Masarykův onkologický ústav, Dodávky spotřebního materiálu pro kvantitativní stanovení hemoglobinu ve stolici [2025–2029]. [ted:479884-2025](https://ted.europa.eu/en/notice/-/detail/479884-2025)

Signals with no tender (false alarms): 2021-01-18 AGEL Středomoravská nemocniční a.s.; 2021-04-12 Městská nemocnice Ostrava, příspěvková organizace; 2023-08-04 Krajská nemocnice T. Bati, a. s..
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv rows permission-registers / installed-base-press; WRITEUP.md section 2 (Czechia 47% against 26%); AUDIT.md section 3", "n_signals": 355, "hit_rate": 0.47, "median_lead_days": 175, "baseline": 0.26, "verdict": "PROVEN", "text": "cohort uploaded 2023-01-01 to 2025-11-27, public buyers, device class known: 166 of 355 (47%) within 12 months, placebo 93 of 355 (26%), median 175 days; 24 months 169 of 237 (71%); eye check 29 of 35 hits true"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
