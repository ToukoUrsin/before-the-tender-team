# PARTIAL: Finland: supervisor orders a county to cut care queues (matched pairs)

**Idea.** A county fined for breaching the care guarantee buys care from outside soon after.
**Rule.** If the supervisor orders a wellbeing county to bring care within the legal limit, expect its purchased-care competition within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Valvira / Lupa- ja valvontavirasto and AVI orders on the care guarantee

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (3 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.11 (95% interval 0.59 to 2.09) over a baseline of 88%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.59 to 1.69) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: lead time (median 7.0 days (need 30)); fails: holds after the cut date (cut 2025-10-09: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 3 in the file, 3 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 3 of 3 (95% interval 44% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 100%; n=3) |
| Baseline 2: matched organisations without the signal | 100% (10 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.11 (95% interval 0.59 to 2.09) |
| Lift over matched organisations | 1.00 (95% interval 0.59 to 1.69) |
| Lead time (signal to tender) | median 7.0 days; middle half 5.5 to 14.0; 0% at least 30 days ahead (n=3) |
| Real tenders in scope | 83; caught 70 (84%); missed 13 |
| Of those in Viran's dataset | 4 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 3 | 100% (3) | 49% (41 of 83) | 1.25 |
| balanced | 365 | 3 | 100% (3) | 84% (70 of 83) | 1.11 |
| wide | 730 | 0 | n/a (0) | 100% (83 of 83) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 0.59 to 2.09) over a baseline of 88%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.59 to 1.69) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-10-09: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (33%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-09: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-10-08: Keski-Suomen hyvinvointialue, 2025-10-08 Valvira decision Dnro V/14936/2025 on Keski-Suomi: 1,392 patients over 6 months, "myös silmätaudeissa" (eye diseases too), fine EUR 2m | object: Erikoislääkäripalveluiden ostopalveluhankinta / Toimittajarekisteri. [source](https://hyvaks-d10julk.oncloudos.com/kokous/2025262-8-73056.PDF)  
  **Predicted** If the supervisor orders a wellbeing county to bring care within the legal limit, expect its purchased-care competition within 365 days. Window closes 2026-10-08.  
  **Happened** 2025-10-15, 7 days later: Keski-Suomen hyvinvointialue, Tapaamisten valvonnan palvelut. [ted:676324-2025](https://ted.europa.eu/en/notice/-/detail/676324-2025)
- **Saw** 2025-10-09: Pirkanmaan hyvinvointialue, 2025-10-09 Valvira fine on Kanta-Häme; Kanta-Häme later says it used vouchers and purchased services | object: JÄLKI-ILMOITUS: Terveydenhuollon kuvantamis- ja tutkimuspalvelut DPS/ Sisäinen kilpailutus: Magneettitutkimuspalvelu. [source](https://www.sttinfo.fi/tiedote/72175545)  
  **Predicted** If the supervisor orders a wellbeing county to bring care within the legal limit, expect its purchased-care competition within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-10-13, 4 days later: Pirkanmaan hyvinvointialue, Ikäihmisten palveluiden puhelinpäivystys. [ted:668583-2025](https://ted.europa.eu/en/notice/-/detail/668583-2025)
- **Saw** 2025-10-09: Pohjois-Pohjanmaan hyvinvointialue, 2025-10-09 (press date; decision date not checked) Valvira fine EUR 3m on Pohjois-Pohjanmaa (Pohde), deadline 30.4.2026; 2025-11-04 board proposes EUR 10m to clear queues | object: Somaattisen erikoissairaanhoidon hankinta. [source](https://www.kaleva.fi/valvira-asetti-kolmen-miljoonan-uhkasakon-pohteell/11804334)  
  **Predicted** If the supervisor orders a wellbeing county to bring care within the legal limit, expect its purchased-care competition within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-10-30, 21 days later: Pohjois-Pohjanmaan hyvinvointialue, Seulontamammografian, vartalon alueen tietokonetomografian ja natiiviröntgentutkimuksien lausuntopalvelujen hankinta. [ted:716558-2025](https://ted.europa.eu/en/notice/-/detail/716558-2025)
Tenders with no signal (misses): [ted:823347-2026](https://ted.europa.eu/en/notice/-/detail/823347-2026) 2026-11-26; [ted:813653-2026](https://ted.europa.eu/en/notice/-/detail/813653-2026) 2026-11-23; [ted:795902-2026](https://ted.europa.eu/en/notice/-/detail/795902-2026) 2026-11-16.

## Earlier claim
- {"where": "signals/proof/care-queues.md", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "orders are public and exactly dated, best case 36 days to a purchased-care procedure; but fined counties tendered no more after the fines than before, nor more than counties not fined"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
