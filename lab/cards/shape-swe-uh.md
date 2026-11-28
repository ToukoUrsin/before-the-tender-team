# DEAD: SWE: codes of prefix UH- (shape AA-9999-999) seen in a non-call notice, then quoted in a call

**Idea.** A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.
**Rule.** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of SWE, prefix UH- (shape AA-9999-999)

**Verdict: DEAD.** not ahead of the tender: 75% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 748 in the file, 736 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 147 of 736 (95% interval 17% to 23%) |
| Baseline 1: same organisations, random days | 93% (organisation level; after the signal: 96%; n=736) |
| Baseline 2: matched organisations without the signal | 93% (300 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.03 (95% interval 1.01 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.01 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 585 of 633 codes ever seen in a notice |
| Lead time (signal to tender) | median 61.0 days; middle half 22.5 to 107.0; 69% at least 30 days ahead (n=147) |
| Real tenders in scope | 9327; caught 155 (1.7%); missed 9172 |
| Of those in Viran's dataset | 262 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 742 | 18% (131) | 1.4% (132 of 9327) | 1.06 |
| balanced | 365 | 736 | 20% (147) | 1.7% (155 of 9327) | 1.03 |
| wide | 730 | 733 | 20% (149) | 1.8% (163 of 9327) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 736 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 17% to 23% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 577 of 608 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.01 to 1.06) over a baseline of 93%; need 1.5 with the lower end above 1.2
- FAIL **signal really ahead of the tender**: 75% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-07: before 23% (117 of 515), after 14% (30 of 221)

## Leakage
- Signals with any linked tender: 608. Tender on or before the signal (and none after): 457. Same procedure as the signal: 0. Share not ahead: 75%.
- Hits inside 7 days: 13 (8.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 748.
- Codes seen in any notice: 633; already in a notice on or before the signal date: 585; only ever in awards, direct awards or prior notices (no call): 25.

## Out of time
- cut 2023-03-07: before 23% (117 of 515), after 14% (30 of 221). Holds.

## Organisations
- 128 organisations in the signals, 128 found as buyers in the corpus (128 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-25: Försvarets materielverk, GSE och AEA för Gripen RTAF (UH-2020-188). [source](https://ted.europa.eu/en/notice/-/detail/36026-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-01-25.  
  **Happened** 2021-02-16, 22 days later: Norrköping Norrevo Fastigheter AB, Fastighetsjour. [ted:79839-2021](https://ted.europa.eu/en/notice/-/detail/79839-2021)
- **Saw** 2021-11-15: SOLLEFTEÅ KOMMUN, Transport av avfall (UH-2021-47). [source](https://ted.europa.eu/en/notice/-/detail/583240-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-11-15.  
  **Happened** 2022-03-02, 107 days later: NÄSSJÖ KOMMUN, Tekniska konsulttjänster arkitekter. [ted:111554-2022](https://ted.europa.eu/en/notice/-/detail/111554-2022)
- **Saw** 2022-06-13: SUNDSVALLS KOMMUN, Renovering utomhusbad i Sundsvall (UH-2022-119). [source](https://ted.europa.eu/en/notice/-/detail/314296-2022)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2023-06-13.  
  **Happened** 2022-12-12, 182 days later: Ellevio AB, FasskiftareTandö. [ted:690376-2022](https://ted.europa.eu/en/notice/-/detail/690376-2022)
- **Saw** 2022-07-29: Vattenfall Eldistribution AB, RT75 Sigtuna (UH-2022-91). [source](https://ted.europa.eu/en/notice/-/detail/415980-2022)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2023-07-29.  
  **Happened** 2022-09-28, 61 days later: MOTALA KOMMUN, Parkeringsövervakning. [ted:529727-2022](https://ted.europa.eu/en/notice/-/detail/529727-2022)
- **Saw** 2022-12-02: SOLLEFTEÅ KOMMUN, Reklambyråtjänster (UH-2022-115). [source](https://ted.europa.eu/en/notice/-/detail/669105-2022)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2023-12-02.  
  **Happened** 2022-12-09, 7 days later: MOTALA KOMMUN, Oberett kött och sous vide produkter, Motala, Mjölby. [ted:682539-2022](https://ted.europa.eu/en/notice/-/detail/682539-2022)

Signals with no tender (false alarms): 2021-01-04 Arvidsjaurs kommun (UH-2020-126); 2021-12-10 MOTALA KOMMUN (UH-2021-122); 2023-02-27 SKELLEFTEÅ KOMMUN (UH-2022-112).
Tenders with no signal (misses): [ted:825286-2026](https://ted.europa.eu/en/notice/-/detail/825286-2026) 2026-11-27; [ted:826349-2026](https://ted.europa.eu/en/notice/-/detail/826349-2026) 2026-11-27; [ted:826417-2026](https://ted.europa.eu/en/notice/-/detail/826417-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
