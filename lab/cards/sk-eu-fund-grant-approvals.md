# PARTIAL: Slovakia: approved EU-fund grant applications (ITMS21+ register)

**Idea.** When a Slovak body's EU-fund grant is approved, the register shows the project code; the body's later tender quotes the same code in its EU-funds field.
**Rule.** If a grant application is approved, expect a TED contract notice from Slovakia quoting the same project code within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ITMS21+ open data API, grant applications (ZoNFP) 2021-2027

**Verdict: PARTIAL.** fails: hit rate (7.5%, 95% interval 6.3% to 8.9% (lower end must reach 10%))

| | |
|---|---|
| Signals | 5379 in the file, 1666 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.5%: 125 of 1666 (95% interval 6.3% to 8.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 73% (organisation level; after the signal: 74%; n=1177) |
| Baseline 2: matched organisations without the signal | 65% (214 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.01 (95% interval 0.96 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 1.08 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 15 of 325 codes ever seen in a notice |
| Lead time (signal to tender) | median 199.0 days; middle half 139.0 to 328.0; 99% at least 30 days ahead (n=125) |
| Real tenders in scope | 10130; caught 774 (7.6%); missed 9356 |
| Of those in Viran's dataset | 160 in scope, 41 caught |

## What to tune: smallest approved grant (EUR) that counts
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1000000 | 477 | 10% (50) | 4.6% (463 of 10130) | 1.06 |
| balanced | 200000 | 1666 | 7.5% (125) | 7.6% (774 of 10130) | 1.01 |
| wide | 0 | 2232 | 5.7% (126) | 7.7% (782 of 10130) | 0.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1666 scoreable signals (need 30)
- FAIL **hit rate**: 7.5%, 95% interval 6.3% to 8.9% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 12 of 255 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.96 to 1.06) over a baseline of 73%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5379 of 5379 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 199.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-29: before 6.0% (71 of 1179), after 11% (54 of 487)

## Leakage
- Signals with any linked tender: 255. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 2.0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 5379. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 325; already in a notice on or before the signal date: 15; only ever in awards, direct awards or prior notices (no call): 70.

## Out of time
- cut 2025-01-29: before 6.0% (71 of 1179), after 11% (54 of 487). Holds.

## Organisations
- 2411 organisations in the signals, 1046 found as buyers in the corpus (408 exact name, 69 by name inside name, 62 by key words, 507 by national id); 1365 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-28: Banskobystrický samosprávny kraj, SOŠ drevárska vo Zvolene - podpora infraštruktúry a rozvoja zvyšovania kvality odborného vzdelávania a prípravy | status Zmluva uzavretá (401801FFB3). [source](https://api.itms21.sk/public/v1/zonfp/NFP401801FFB3)  
  **Predicted** If a grant application is approved, expect a TED contract notice from Slovakia quoting the same project code within 540 days. Window closes 2025-12-20.  
  **Happened** 2025-05-22, 328 days later: Banskobystrický samosprávny kraj, SOŠ drevárska ZV – Stroje a zariadenia stavebno-stolárskej a nábytkárskej výroby.. [ted:329626-2025](https://ted.europa.eu/en/notice/-/detail/329626-2025)
- **Saw** 2024-07-26: Dopravný podnik mesta Žiliny s.r.o., Výstavba a modernizácia údržbovej základne trolejbusov v Žiline – realizácia – druhá fáza | status Zmluva uzavretá (401203FLA3). [source](https://api.itms21.sk/public/v1/zonfp/NFP401203FLA3)  
  **Predicted** If a grant application is approved, expect a TED contract notice from Slovakia quoting the same project code within 540 days. Window closes 2026-01-17.  
  **Happened** 2024-12-12, 139 days later: Dopravný podnik mesta Žiliny s.r.o., Manipulačná technika. [ted:761353-2024](https://ted.europa.eu/en/notice/-/detail/761353-2024)
- **Saw** 2024-08-16: Město Valašské Meziříčí, Revitalizace kulturních památek na Valašsku a v Kysucích | status Zmluva uzavretá (403402DNU8). [source](https://api.itms21.sk/public/v1/zonfp/NFP403402DNU8)  
  **Predicted** If a grant application is approved, expect a TED contract notice from Slovakia quoting the same project code within 540 days. Window closes 2026-02-07.  
  **Happened** 2024-11-29, 105 days later: Město Valašské Meziříčí, UMĚLECKÉ DÍLO PRO ZÁMECKÉ TERASY VE VALAŠSKÉM MEZIŘÍČÍ S TÉMATEM KOMUNIKACE A PROPOJENÍ. [ted:730966-2024](https://ted.europa.eu/en/notice/-/detail/730966-2024)
- **Saw** 2025-01-11: Obec Sučany, Triedený zber odpadov v obci Sučany | status Zmluva uzavretá (401202FMD8). [source](https://api.itms21.sk/public/v1/zonfp/NFP401202FMD8)  
  **Predicted** If a grant application is approved, expect a TED contract notice from Slovakia quoting the same project code within 540 days. Window closes 2026-07-05.  
  **Happened** 2025-07-29, 199 days later: Obec Sučany, Technické a strojné vybavenie v obci Sučany. [ted:493963-2025](https://ted.europa.eu/en/notice/-/detail/493963-2025)
- **Saw** 2025-01-12: Ministerstvo životného prostredia Slovenskej republiky, Sanácia vybraných environmentálnych záťaží Slovenskej republiky (8) - TV (004) / Čeľovce - sklad pesticídov (SK/EZ/TV/989) | status Zmluva uzavretá (401202B228). [source](https://api.itms21.sk/public/v1/zonfp/NFP401202B228)  
  **Predicted** If a grant application is approved, expect a TED contract notice from Slovakia quoting the same project code within 540 days. Window closes 2026-07-06.  
  **Happened** 2026-03-04, 416 days later: Ministerstvo životného prostredia Slovenskej republiky, Sanácia environmentálnej záťaže TV (004) / Čeľovce – sklad pesticídov (SK/EZ/TV/989). [ted:150118-2026](https://ted.europa.eu/en/notice/-/detail/150118-2026)

Signals with no tender (false alarms): 2023-09-30 Národný inštitút vzdelávania a mládeže (401402DLC8); 2024-08-02 Diecézna charita Žilina (401405FDD6); 2025-01-12 Janúšovja, z.s. (403201DXT9).
Tenders with no signal (misses): [ted:824679-2026](https://ted.europa.eu/en/notice/-/detail/824679-2026) 2026-11-27; [ted:824719-2026](https://ted.europa.eu/en/notice/-/detail/824719-2026) 2026-11-27; [ted:825603-2026](https://ted.europa.eu/en/notice/-/detail/825603-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/kohesio-eu.md; signals_summary.csv row kohesio-eu", "n_signals": 203, "hit_rate": 0.1, "median_lead_days": 211, "baseline": null, "verdict": "PARTIAL", "text": "203 projects with an exact shared code, median 211 days from approval to the first TED tender (IQR 153 to 324), 11 tendered before approval; conversion is low: 5 to 6% of approved applications, 10% for EUR 1m+, 30% for health or research applicants of EUR 1m+"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/sk-ted-notices-eu-funds-id.jsonl (2558 tenders). Thresholds: lab/bench.py, top of file.
