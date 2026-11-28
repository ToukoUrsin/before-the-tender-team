# DEAD: FIN: codes of prefix VD/ (shape AA/9999/99.99.99.99/9999) seen in a non-call notice, then quoted in a call

**Idea.** A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.
**Rule.** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of FIN, prefix VD/ (shape AA/9999/99.99.99.99/9999)

**Verdict: DEAD.** not ahead of the tender: 84% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 140 in the file, 138 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 16 of 138 (95% interval 7.3% to 18%) |
| Baseline 1: same organisations, random days | 100% (organisation level; after the signal: 100%; n=138) |
| Baseline 2: matched organisations without the signal | 100% (10 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 88 of 104 codes ever seen in a notice |
| Lead time (signal to tender) | median 121.5 days; middle half 50.0 to 151.0; 88% at least 30 days ahead (n=16) |
| Real tenders in scope | 847; caught 17 (2.0%); missed 830 |
| Of those in Viran's dataset | 22 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 138 | 11% (15) | 1.9% (16 of 847) | 1.00 |
| balanced | 365 | 138 | 12% (16) | 2.0% (17 of 847) | 1.00 |
| wide | 730 | 132 | 12% (16) | 2.0% (17 of 847) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 138 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 7.3% to 18% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 86 of 101 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.02) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 84% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.5 days (need 30)
- FAIL **holds after the cut date**: cut 2022-09-02: before 17% (16 of 96), after 0% (0 of 42)

## Leakage
- Signals with any linked tender: 101. Tender on or before the signal (and none after): 85. Same procedure as the signal: 0. Share not ahead: 84%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 140.
- Codes seen in any notice: 104; already in a notice on or before the signal date: 88; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2022-09-02: before 17% (16 of 96), after 0% (0 of 42). Does not hold.

## Organisations
- 13 organisations in the signals, 13 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-21: Vantaan kaupunki, Lapsiperheiden kotipalvelun hankinta (VD/3414/02.08.00.00/2021). [source](https://ted.europa.eu/en/notice/-/detail/258971-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-05-21.  
  **Happened** 2021-10-19, 151 days later: Vantaan kaupunki, LAPSIPERHEIDEN KOTIPALVELUN HANKINTA. [ted:531380-2021](https://ted.europa.eu/en/notice/-/detail/531380-2021)
- **Saw** 2021-05-26: Vantaan kaupunki, DigiOne Opetuksen suunnittelun ja arvioinnin dokumentoinnin (OSAD) hankinta (VD/3409/02.08.00.00/2021). [source](https://ted.europa.eu/en/notice/-/detail/263983-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-05-26.  
  **Happened** 2021-07-09, 44 days later: Vantaan kaupunki, DigiOne Opetuksen suunnittelun ja arvioinnin dokumentointipalvelun (OSAD) hankinta. [ted:346892-2021](https://ted.europa.eu/en/notice/-/detail/346892-2021)
- **Saw** 2021-10-29: Vantaan kaupunki, KESKEYTYSILMOITUS: Kiviainesten ja vaahtolasimurskeen hankinta (VD/5539/02.08.00.00/2021). [source](https://ted.europa.eu/en/notice/-/detail/552411-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-10-29.  
  **Happened** 2021-11-15, 17 days later: Vantaan kaupunki, Kiviainesten ja vaahtolasimurskeen hankinta. [ted:581685-2021](https://ted.europa.eu/en/notice/-/detail/581685-2021)
- **Saw** 2022-05-04: Vantaan kaupunki, TIETOPYYNTÖ / MARKKINAVUOROPUHELU: Kotihoidon palvelujen hankinta (VD/1537/02.08.00.00/2022). [source](https://ted.europa.eu/en/notice/-/detail/237749-2022)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2023-05-04.  
  **Happened** 2022-08-31, 119 days later: Vantaan kaupunki, Kotihoidon palvelujen hankinta. [ted:474794-2022](https://ted.europa.eu/en/notice/-/detail/474794-2022)
- **Saw** 2022-05-18: Vantaan kaupunki, Työikäisten työ- ja päivätoiminnan hankinta sosiaalisena kuntoutuksena (VD/4338/02.08.00.00/2022). [source](https://ted.europa.eu/en/notice/-/detail/266524-2022)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2023-05-18.  
  **Happened** 2022-11-02, 168 days later: Vantaan kaupunki, TYÖIKÄISTEN TYÖ- JA PÄIVÄTOIMINNAN HANKINTA SOSIAALISENA KUNTOUTUKSENA. [ted:608841-2022](https://ted.europa.eu/en/notice/-/detail/608841-2022)

Signals with no tender (false alarms): 2021-01-12 Vantaan kaupunki (VD/10170/2020); 2021-11-05 Vantaan kaupunki (VD/9863/02.08.00.00/2020); 2022-09-16 Vantaan kaupunki (VD/2152/02.08.00.00/2022).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:822984-2026](https://ted.europa.eu/en/notice/-/detail/822984-2026) 2026-11-26; [ted:823331-2026](https://ted.europa.eu/en/notice/-/detail/823331-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
