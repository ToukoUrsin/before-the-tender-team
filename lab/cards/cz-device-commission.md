# PARTIAL: Czechia: device commission opinions (permission to buy a named device)

**Idea.** When the Czech Ministry of Health device commission issues an opinion for a named hospital and a named device, that hospital tenders that device within a year.
**Rule.** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Czech Ministry of Health device commission (Přístrojová komise) opinion PDFs, ppo.mzcr.cz

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.27 (95% interval 1.10 to 1.48) over a baseline of 39%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 546 in the file, 456 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 226 of 456 (95% interval 45% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 50%; n=456) |
| Baseline 2: matched organisations without the signal | 5.2% (93 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.27 (95% interval 1.10 to 1.48) |
| Lift over matched organisations | 9.40 (95% interval 6.30 to 14.01) |
| Lead time (signal to tender) | median 132.5 days; middle half 53.0 to 236.8; 86% at least 30 days ahead (n=226) |
| Real tenders in scope | 12541; caught 607 (4.8%); missed 11934 |
| Of those in Viran's dataset | 53 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 473 | 41% (194) | 3.5% (434 of 12541) | 1.28 |
| balanced | 365 | 456 | 50% (226) | 4.8% (607 of 12541) | 1.27 |
| wide | 730 | 319 | 68% (218) | 7.6% (952 of 12541) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 456 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 45% to 54% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 1.10 to 1.48) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.40 (95% interval 6.30 to 14.01) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 132.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-03: before 50% (158 of 319), after 50% (68 of 137)

## Leakage
- Signals with any linked tender: 331. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (3.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-03: before 50% (158 of 319), after 50% (68 of 137). Holds.

## Organisations
- 141 organisations in the signals, 94 found as buyers in the corpus (81 exact name, 11 by name inside name, 2 by key words, 0 by national id); 47 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-30: Nemocnice AGEL Nový Jičín a.s., device class robot; new; file name: nemocnice agel novy jicin a s roboticky operacni system nova kapacita (commission meeting 2022-06-22). [source](https://ppo.mzcr.cz/upload/files/jednani-22-6-2022-nove-kapacity-obnovy-stanovisko-nemocnice-agel-novy-jicin-a-s-roboticky-operacni-system-nova-kapacita-62e4f9ccefb89.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2023-07-30.  
  **Happened** 2022-12-09, 132 days later: Nemocnice AGEL Nový Jičín a.s., Multifunkční robotický systém pro endoskopické operování. [ted:685387-2022](https://ted.europa.eu/en/notice/-/detail/685387-2022)
- **Saw** 2022-07-30: Krajská zdravotní, a.s., device class angio; renewal; file name: krajska zdravotni a s usti nad labem angiograficky rtg komplet pro kardiologii obnova (commission meeting 2022-06-22). [source](https://ppo.mzcr.cz/upload/files/jednani-22-6-2022-nove-kapacity-obnovy-stanovisko-krajska-zdravotni-a-s-usti-nad-labem-angiograficky-rtg-komplet-pro-kardiologii-obnova-62e4f9604ddad.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2023-07-30.  
  **Happened** 2022-09-21, 53 days later: Krajská zdravotní, a.s., Dodávka hybridního systému, multidetektorového počítačového tomografu a magnetické rezonance pro Krajskou zdravotní, a.s.. [ted:514428-2022](https://ted.europa.eu/en/notice/-/detail/514428-2022)
- **Saw** 2023-03-22: Všeobecná fakultní nemocnice v Praze, device class angio; renewal; file name: vseobecna fakultni nemocnice v praze angiograficky system elektrofyziologicky sal obnova (commission meeting 2023-02-22). [source](https://ppo.mzcr.cz/upload/files/jednani-22-2-2023-nove-kapacity-obnovy-stanovisko-vseobecna-fakultni-nemocnice-v-praze-angiograficky-system-elektrofyziologicky-sal-obnova-641ac19410d99.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2024-03-21.  
  **Happened** 2023-04-11, 20 days later: Všeobecná fakultní nemocnice v Praze, REACT EU 98 - Cholangioskop perkutánní s věží – opakovaná 3. [ted:217459-2023](https://ted.europa.eu/en/notice/-/detail/217459-2023)
- **Saw** 2023-12-31: Ústřední vojenská nemocnice - Vojenská fakultní nemocnice Praha, device class laser; renewal; file name: uvn femtosekundovy laser (commission meeting 2023-12-11). [source](https://ppo.mzcr.cz/upload/files/jednani-11-12-2023-obnovy-13-stanovisko-uvn-femtosekundovy-laser-6591c7a923145.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2024-12-30.  
  **Happened** 2024-08-23, 236 days later: Ústřední vojenská nemocnice - Vojenská fakultní nemocnice Praha, Podpora rehabilitační péče v ÚVN-VoFN Praha -Terapeutické přístroje pro RHB. [ted:507435-2024](https://ted.europa.eu/en/notice/-/detail/507435-2024)
- **Saw** 2025-07-02: Fakultní nemocnice Olomouc, device class hyperthermia; new; file name: fakultni nemocnice olomouc pristroj pro hloubkovou hypertermii (commission meeting 2025-06-11). [source](https://ppo.mzcr.cz/upload/files/jednani-11-cervna-2025-nove-kapacity-4-stanovisko-pk-fakultni-nemocnice-olomouc-pristroj-pro-hloubkovou-hypertermii-6864e84f8fd85.pdf)  
  **Predicted** If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. Window closes 2026-07-02.  
  **Happened** 2026-04-23, 295 days later: Fakultní nemocnice Olomouc, Hypertermie. [ted:279474-2026](https://ted.europa.eu/en/notice/-/detail/279474-2026)

Signals with no tender (false alarms): 2023-12-31 nh hospital a s nemocnice horovice; 2023-08-04 Krajská zdravotní, a.s.; 2022-11-28 Krajská nemocnice Liberec, a.s..
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv rows permission-registers / installed-base-press; WRITEUP.md section 2 (Czechia 47% against 26%); AUDIT.md section 3", "n_signals": 355, "hit_rate": 0.47, "median_lead_days": 175, "baseline": 0.26, "verdict": "PROVEN", "text": "cohort uploaded 2023-01-01 to 2025-11-27, public buyers, device class known: 166 of 355 (47%) within 12 months, placebo 93 of 355 (26%), median 175 days; 24 months 169 of 237 (71%); eye check 29 of 35 hits true"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
