# PARTIAL: CONTROL for winners-curse: normal awards (2+ bids, price 0.6-1.1 of estimate)

**Idea.** Control arm: after a normal award the same buyer should NOT publish the same object again within 90 days.
**Rule.** CONTROL: after a normal award, count a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in Viran's dataset sample, lots awarded normally

**Verdict: PARTIAL.** fails: hit rate (4.0%, 95% interval 2.4% to 6.6% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.08 (95% interval 0.52 to 2.22) over a baseline of 3.7%; need 1.5 with the lower end above 1.2); fails: lead time (median 15.5 days (need 30)); fails: holds after the cut date (cut 2026-07-07: before 4.5% (11 of 247), after 2.8% (3 of 106))

| | |
|---|---|
| Signals | 660 in the file, 353 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.0%: 14 of 353 (95% interval 2.4% to 6.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.7% (organisation level; after the signal: 4.0%; n=353) |
| Baseline 2: matched organisations without the signal | 0.1% (1735 control organisations) |
| Same organisations, same length of time just before the signal | 5.9% |
| Lift over random days | 1.08 (95% interval 0.52 to 2.22) |
| Lift over matched organisations | 16.11 (95% interval 1.93 to 134.77) |
| Lead time (signal to tender) | median 15.5 days; middle half 9.0 to 58.2; 43% at least 30 days ahead (n=14) |
| Real tenders in scope | 44277; caught 37 (0.1%); missed 44240 |
| Of those in Viran's dataset | 2102 in scope, 6 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 540 | 2.0% (11) | 0.0% (16 of 44277) | 1.20 |
| balanced | 90 | 353 | 4.0% (14) | 0.1% (37 of 44277) | 1.08 |
| wide | 180 | 189 | 7.9% (15) | 0.1% (56 of 44277) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 353 scoreable signals (need 30)
- FAIL **hit rate**: 4.0%, 95% interval 2.4% to 6.6% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.08 (95% interval 0.52 to 2.22) over a baseline of 3.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.11 (95% interval 1.93 to 134.77) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 15.5 days (need 30)
- FAIL **holds after the cut date**: cut 2026-07-07: before 4.5% (11 of 247), after 2.8% (3 of 106)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (21%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 660.

## Out of time
- cut 2026-07-07: before 4.5% (11 of 247), after 2.8% (3 of 106). Does not hold.

## Organisations
- 492 organisations in the signals, 484 found as buyers in the corpus (189 exact name, 1 by name inside name, 1 by key words, 293 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-25: Region Hovedstaden, Danmark – Lagerenheder – Lagerautomater | lot result codes: selec-w (133463-2026). [source](https://ted.europa.eu/en/notice/-/detail/133463-2026)  
  **Predicted** CONTROL: after a normal award, count a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-05-26.  
  **Happened** 2026-03-06, 9 days later: Region Hovedstaden, Lagerautomater. [ted:157901-2026](https://ted.europa.eu/en/notice/-/detail/157901-2026) (in Viran's dataset)
- **Saw** 2026-03-23: Stadt Coburg - Hochbauamt, Deutschland – Putzarbeiten – Coburg - Amt 65 - Rückert-Mittelschule 2. BA, Teilsanierung Gebäude C - Schrickervilla - Innenputzarbeiten | lot result codes: selec-w (197576-2026). [source](https://ted.europa.eu/en/notice/-/detail/197576-2026)  
  **Predicted** CONTROL: after a normal award, count a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-06-21.  
  **Happened** 2026-05-06, 44 days later: Stadt Coburg, Coburg - Amt 65 - Rückert-Mittelschule 2. BA, Teilsanierung Gebäude C - Schrickervilla - Fliesenarbeiten. [ted:309191-2026](https://ted.europa.eu/en/notice/-/detail/309191-2026)
- **Saw** 2026-05-11: Polskie Wydawnictwo Muzyczne, Polska – Usługi drukowania i dostawy – Usługi druku techniką offsetową, oprawy i dostawy Publikacji książkowych i nutowych (wznowienia) na potrzeby PWM | lot result codes: selec-w (322224-2026). [source](https://ted.europa.eu/en/notice/-/detail/322224-2026)  
  **Predicted** CONTROL: after a normal award, count a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-08-09.  
  **Happened** 2026-05-22, 11 days later: Polskie Wydawnictwo Muzyczne, ZZP.261.14.2026 Usługi druku techniką offsetową, oprawy i dostawy  Publikacji książkowych i nutowych (wznowienia i nowość) na potrzeby PWM. [ted:353660-2026](https://ted.europa.eu/en/notice/-/detail/353660-2026)
- **Saw** 2026-08-14: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Polska – Urządzenia chłodzące i wentylacyjne – Dostawa wyposażenia niemedycznego | lot result codes: selec-w (564540-2026). [source](https://ted.europa.eu/en/notice/-/detail/564540-2026)  
  **Predicted** CONTROL: after a normal award, count a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-11-12.  
  **Happened** 2026-10-21, 68 days later: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Dostawa wyposażenia niemedycznego. [ted:728442-2026](https://ted.europa.eu/en/notice/-/detail/728442-2026)
- **Saw** 2026-08-18: DRŽAVNA GEODETSKA UPRAVA, Hrvatska – Geodetske usluge – Katastarska izmjera i izrada elaborata katastarske izmjere za više katastarskih općina temeljem Godišnjeg programa katastarskih izmjera građevinskih područja | lot result codes: selec-w (572117-2026). [source](https://ted.europa.eu/en/notice/-/detail/572117-2026)  
  **Predicted** CONTROL: after a normal award, count a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-11-16.  
  **Happened** 2026-08-19, 1 days later: DRŽAVNA GEODETSKA UPRAVA, Katastarska izmjera i izrada elaborata katastarske izmjere za više katastarskih općina temeljem Godišnjeg programa katastarskih izmjera građevinskih područja u 2026. godini. [ted:574353-2026](https://ted.europa.eu/en/notice/-/detail/574353-2026)

Signals with no tender (false alarms): 2025-06-26 Fjársýsla ríkisins (412935-2025); 2026-04-09 Øvre Romerike Innkjøpssamarbeid (242086-2026); 2026-07-03 Statens vegvesen (457878-2026).
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27; [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27.

## Earlier claim
- {"where": "winners-curse.md headline table, row normal (baseline)", "n_signals": 362, "hit_rate": 0.047, "median_lead_days": 20, "baseline": null, "verdict": "PARTIAL", "text": "17/362 (4.7%) strict within 90 days; loose 30.4%"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
