# PARTIAL: Czech device commission opinions and installation press (matched pairs)

**Idea.** A dated public opinion on a hospital's request to renew or add a big device comes before the tender.
**Rule.** If the Czech device commission publishes an opinion on a hospital's CT, MR, angiograph, linac or PET-CT request, expect the hospital's competition notice within 730 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Czech Ministry of Health device commission (Přístrojová komise) opinions; hospital press releases

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (6 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 61% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.75 to 1.34) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.03 (95% interval 0.75 to 1.42) over a baseline of 97%; need 1.5 with the lower end above 1.2); fails: lead time (median 27.0 days (need 30)); fails: holds after the cut date (cut 2024-04-05: before 100% (4 of 4), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 20 in the file, 6 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 6 of 6 (95% interval 61% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=6) |
| Baseline 2: matched organisations without the signal | 97% (38 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.75 to 1.34) |
| Lift over matched organisations | 1.03 (95% interval 0.75 to 1.42) |
| Lead time (signal to tender) | median 27.0 days; middle half 10.2 to 54.2; 50% at least 30 days ahead (n=6) |
| Real tenders in scope | 3526; caught 1813 (51%); missed 1713 |
| Of those in Viran's dataset | 11 in scope, 10 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 16 | 100% (16) | 35% (1235 of 3526) | 1.18 |
| balanced | 730 | 6 | 100% (6) | 51% (1813 of 3526) | 1.00 |
| wide | 1460 | 0 | n/a (0) | 58% (2062 of 3526) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 6 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 61% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.75 to 1.34) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.03 (95% interval 0.75 to 1.42) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 27.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-05: before 100% (4 of 4), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-05: before 100% (4 of 4), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 15 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-22: Masarykův onkologický ústav, Masarykův onkologický ústav | object: Ozařovač pro radioterapii (lineární urychlovač). [source](https://ppo.mzcr.cz/upload/files/jednani-22-2-2023-nove-kapacity-obnovy-stanovisko-masarykuv-onkologicky-ustav-linearni-urychlovac-lu-nova-kapacita-641abef610d23.pdf)  
  **Predicted** If the Czech device commission publishes an opinion on a hospital's CT, MR, angiograph, linac or PET-CT request, expect the hospital's competition notice within 730 days. Window closes 2025-03-21.  
  **Happened** 2023-04-28, 37 days later: Masarykův onkologický ústav, Hybridní SPECT/CT kamera. [ted:252342-2023](https://ted.europa.eu/en/notice/-/detail/252342-2023)
- **Saw** 2023-08-04: Krajská zdravotní, a.s., Krajská zdravotní (Ústí nad Labem) | object: https://zakazky.kzcr.eu/contract_display_4424.html. [source](https://ppo.mzcr.cz/upload/files/jednani-15-6-2023-obnovy-18-stanovisko-krajska-zdravotni-a-s-linearni-urychlovac-i-usti-nad-labem-obnova-64cd15e53611e.pdf)  
  **Predicted** If the Czech device commission publishes an opinion on a hospital's CT, MR, angiograph, linac or PET-CT request, expect the hospital's competition notice within 730 days. Window closes 2025-08-03.  
  **Happened** 2023-08-09, 5 days later: Krajská zdravotní, a.s., REACT – EU 98 – Soubor endoskopického vybavení pro vyšetření krku Nemocnice Most, o.z. II.. [ted:486302-2023](https://ted.europa.eu/en/notice/-/detail/486302-2023)
- **Saw** 2024-04-05: Fakultní nemocnice Plzeň, FN Plzeň | object: FN Plzeň - dodávka multidetektorových CT Z2024 -. [source](https://ppo.mzcr.cz/upload/files/jednani-6-brezna-2024-obnovy-4-stanovisko-pk-fakultni-nemocnice-plzen-multidetektorove-ct-660fd6b007bde.pdf)  
  **Predicted** If the Czech device commission publishes an opinion on a hospital's CT, MR, angiograph, linac or PET-CT request, expect the hospital's competition notice within 730 days. Window closes 2026-04-05.  
  **Happened** 2024-04-22, 17 days later: Fakultní nemocnice Plzeň, Dodávka operačního laseru – OČNÍ – 2024. [ted:236201-2024](https://ted.europa.eu/en/notice/-/detail/236201-2024)
- **Saw** 2024-04-05: Nemocnice Vyškov, příspěvková organizace, Nemocnice Vyškov | object: Nemocnice Vyškov - Dodávka multidetektorového počítačového tomografu (CT). [source](https://ppo.mzcr.cz/upload/files/jednani-6-brezna-2024-obnovy-12-stanovisko-pk-nemocnice-vyskov-p-o-ct-660fd7020a0b0.pdf)  
  **Predicted** If the Czech device commission publishes an opinion on a hospital's CT, MR, angiograph, linac or PET-CT request, expect the hospital's competition notice within 730 days. Window closes 2026-04-05.  
  **Happened** 2024-06-04, 60 days later: Nemocnice Vyškov, příspěvková organizace, Nemocnice Vyškov - Dodávka multidetektorového počítačového tomografu (CT). [ted:328089-2024](https://ted.europa.eu/en/notice/-/detail/328089-2024)
- **Saw** 2024-07-04: Masarykův onkologický ústav, Masarykův onkologický ústav | object: CT simulátor [2025]. [source](https://ppo.mzcr.cz/upload/files/jednani-14-cervna-2024-obnovy-39-stanovisko-pk-masarykuv-onkologicky-ustav-ct-simulator-6686a6f564298.pdf)  
  **Predicted** If the Czech device commission publishes an opinion on a hospital's CT, MR, angiograph, linac or PET-CT request, expect the hospital's competition notice within 730 days. Window closes 2026-07-04.  
  **Happened** 2024-07-12, 8 days later: Masarykův onkologický ústav, Bevacizumab [2024–2026]. [ted:420253-2024](https://ted.europa.eu/en/notice/-/detail/420253-2024)
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:827005-2026](https://ted.europa.eu/en/notice/-/detail/827005-2026) 2026-11-27; [ted:827077-2026](https://ted.europa.eu/en/notice/-/detail/827077-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/installed-base-press.md", "n_signals": null, "hit_rate": null, "median_lead_days": 294, "baseline": null, "verdict": "PARTIAL", "text": "20 dated pairs with TED tenders; median 294 days from upload to first TED notice; installation press releases as a replacement clock: weak (no press release found for a unit later replaced)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
