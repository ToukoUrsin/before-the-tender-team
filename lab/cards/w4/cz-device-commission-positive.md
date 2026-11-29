# PARTIAL: Czechia: device commission opinions, positive opinions only (PDF text says "doporučeno")

**Idea.** When the Czech Ministry of Health device commission recommends a named device for a named hospital, that hospital tenders that device within a year.
**Rule.** If the device commission publishes a positive opinion ("doporučeno") for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Czech Ministry of Health device commission (Přístrojová komise) opinion PDFs, ppo.mzcr.cz

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (51%, 95% interval 43% to 59% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.15 (95% interval 0.90 to 1.46) over a baseline of 45%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 191 in the file, 144 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 51%: 74 of 144 (95% interval 43% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 51%; n=144) |
| Baseline 2: matched organisations without the signal | 11% (90 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.15 (95% interval 0.90 to 1.46) |
| Lift over matched organisations | 4.75 (95% interval 2.90 to 7.77) |
| Lead time (signal to tender) | median 115.5 days; middle half 44.8 to 230.2; 88% at least 30 days ahead (n=74) |
| Real tenders in scope | 13385; caught 296 (2.2%); missed 13089 |
| Of those in Viran's dataset | 39 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 157 | 41% (65) | 1.6% (213 of 13385) | 1.13 |
| balanced | 365 | 144 | 51% (74) | 2.2% (296 of 13385) | 1.15 |
| wide | 730 | 106 | 75% (79) | 3.6% (476 of 13385) | 1.24 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 144 scoreable signals (need 30)
- FAIL **hit rate**: 51%, 95% interval 43% to 59% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.90 to 1.46) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.75 (95% interval 2.90 to 7.77) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-04: before 54% (57 of 106), after 45% (17 of 38)

## Leakage
- Signals with any linked tender: 118. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (4.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-04: before 54% (57 of 106), after 45% (17 of 38). Holds.

## Organisations
- 79 organisations in the signals, 60 found as buyers in the corpus (51 exact name, 7 by name inside name, 2 by key words, 0 by national id); 19 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-30: Nemocnice Na Homolce, device class xray; renewal; file name: nemocnice na homolce skiagraficko skiaskopicka sklopna stena obnova (commission meeting 2022-06-22); opinion as printed in the PDF: doporučeno (recommended). [source](https://ppo.mzcr.cz/upload/files/jednani-22-6-2022-nove-kapacity-obnovy-stanovisko-nemocnice-na-homolce-skiagraficko-skiaskopicka-sklopna-stena-obnova-62e4fa2d235b3.pdf)  
  **Predicted** If the device commission publishes a positive opinion ("doporučeno") for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2023-07-30.  
  **Happened** 2022-11-11, 104 days later: Nemocnice Na Homolce, Mobilní intraoperační RTG systém pro 2D fluoroskopii a 3D zobrazování - 2 ks. [ted:628465-2022](https://ted.europa.eu/en/notice/-/detail/628465-2022)
- **Saw** 2023-09-17: Fakultní nemocnice v Motole, device class perfusion; renewal; file name: fakultni nemocnice v motole pristroj pro mimotelni obeh obnova (commission meeting 2023-09-06); opinion as printed in the PDF: doporučeno (recommended). [source](https://ppo.mzcr.cz/upload/files/jednani-6-9-2023-obnovy-8-stanovisko-fakultni-nemocnice-v-motole-pristroj-pro-mimotelni-obeh-obnova-6506d100c4633.pdf)  
  **Predicted** If the device commission publishes a positive opinion ("doporučeno") for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2024-09-16.  
  **Happened** 2023-10-13, 26 days later: Fakultní nemocnice v Motole, FN Motol - Dodávky ECMO setů pro dospělé pacienty II. [ted:621292-2023](https://ted.europa.eu/en/notice/-/detail/621292-2023)
- **Saw** 2023-12-31: Krajská nemocnice Liberec, a.s., device class ct; renewal; file name: krajska nemocnice liberec a s mobilni perioperacni ct (commission meeting 2023-12-11); opinion as printed in the PDF: doporučeno (recommended). [source](https://ppo.mzcr.cz/upload/files/jednani-11-12-2023-obnovy-3-stanovisko-krajska-nemocnice-liberec-a-s-mobilni-perioperacni-ct-6591c25e4312f.pdf)  
  **Predicted** If the device commission publishes a positive opinion ("doporučeno") for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2024-12-30.  
  **Happened** 2024-11-05, 310 days later: Krajská nemocnice Liberec, a.s., Mobilní intraoperační CT. [ted:673332-2024](https://ted.europa.eu/en/notice/-/detail/673332-2024)
- **Saw** 2024-04-05: Fakultní nemocnice Ostrava, device class xray; renewal; file name: fakultni nemocnice ostrava rtg system pro gastro aplikace s prislusenstvim (commission meeting 2024-03-06); opinion as printed in the PDF: doporučeno (recommended). [source](https://ppo.mzcr.cz/upload/files/jednani-6-brezna-2024-obnovy-14-stanovisko-pk-fakultni-nemocnice-ostrava-rtg-system-pro-gastro-aplikace-s-prislusenstvim-660fd7190466b.pdf)  
  **Predicted** If the device commission publishes a positive opinion ("doporučeno") for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2025-04-05.  
  **Happened** 2024-11-19, 228 days later: Fakultní nemocnice Ostrava, „Pojízdný RTG skiagrafický přístroj“. [ted:705728-2024](https://ted.europa.eu/en/notice/-/detail/705728-2024)
- **Saw** 2025-04-28: Vojenská nemocnice Olomouc, device class ct; renewal; file name: vojenska nemocnice olomouc multidetektorove objemove ct (commission meeting 2025-04-02); opinion as printed in the PDF: doporučeno (recommended). [source](https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-52-stanovisko-pk-vojenska-nemocnice-olomouc-multidetektorove-objemove-ct-680f17edf2e34.pdf)  
  **Predicted** If the device commission publishes a positive opinion ("doporučeno") for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2026-04-28.  
  **Happened** 2025-06-11, 44 days later: Vojenská nemocnice Olomouc, VN Olomouc – zdravotnická technika – vyšetřovací metody – 2. etapa - CT. [ted:377690-2025](https://ted.europa.eu/en/notice/-/detail/377690-2025)

Signals with no tender (false alarms): 2022-07-30 Nemocnice TGM Hodonín, příspěvková organizace; 2023-09-17 Nemocnice České Budějovice, a.s.; 2024-07-04 Masarykova nemocnice Rakovník s.r.o..
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
