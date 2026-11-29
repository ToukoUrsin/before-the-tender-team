# PARTIAL: Czechia: EIA screening conclusion published (závěr zjišťovacího řízení) by a public buyer, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech body that buys through TED has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: hit rate (8.8%, 95% interval 6.6% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.24 (95% interval 0.77 to 2.01) over a baseline of 6.9%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 706 in the file, 464 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.8%: 41 of 464 (95% interval 6.6% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.9% (organisation level; after the signal: 8.6%; n=393) |
| Baseline 2: matched organisations without the signal | 0% (196 control organisations) |
| Same organisations, same length of time just before the signal | 3.6% |
| Lift over random days | 1.24 (95% interval 0.77 to 2.01) |
| Lift over matched organisations | 83.00 (95% interval 5.12 to 1345.31) |
| Lead time (signal to tender) | median 346.0 days; middle half 155.0 to 514.0; 93% at least 30 days ahead (n=41) |
| Real tenders in scope | 10500; caught 185 (1.8%); missed 10315 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 595 | 4.7% (28) | 0.9% (90 of 10500) | 0.93 |
| balanced | 730 | 464 | 8.8% (41) | 1.8% (185 of 10500) | 1.24 |
| wide | 1095 | 353 | 13% (47) | 2.9% (306 of 10500) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 464 scoreable signals (need 30)
- FAIL **hit rate**: 8.8%, 95% interval 6.6% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.24 (95% interval 0.77 to 2.01) over a baseline of 6.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 83.00 (95% interval 5.12 to 1345.31) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 346.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-01: before 9.2% (30 of 325), after 7.9% (11 of 139)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-01: before 9.2% (30 of 325), after 7.9% (11 of 139). Holds.

## Organisations
- 319 organisations in the signals, 319 found as buyers in the corpus (26 exact name, 0 by name inside name, 0 by key words, 293 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-12: ORLEN Unipetrol RPA s.r.o., Teplárna T600 (OV4209). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV4209?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-01-12.  
  **Happened** 2022-06-10, 514 days later: ORLEN Unipetrol RPA s.r.o., Heat and Power Plant T600 / Teplárna T600. [ted:309870-2022](https://ted.europa.eu/en/notice/-/detail/309870-2022)
- **Saw** 2022-11-10: LASSELSBERGER, s.r.o., Linka B2 LB Borovany (JHC1040). [source](https://portal.cenia.cz/eiasea/detail/EIA_JHC1040?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-11-09.  
  **Happened** 2023-04-14, 155 days later: LASSELSBERGER, s.r.o., Borovany nová výrobní linka – Stavební práce a ocelové konstrukce pro přípravnu hmot a rozprachové sušení, LB BOROVANY. [ted:223779-2023](https://ted.europa.eu/en/notice/-/detail/223779-2023)
- **Saw** 2022-12-16: Jihočeský kraj, Severní obchvat Dačic, silnice II/151 (JHC1044). [source](https://portal.cenia.cz/eiasea/detail/EIA_JHC1044?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-12-15.  
  **Happened** 2024-09-20, 644 days later: Jihočeský kraj, „Severní obchvat Dačic, silnice II/151, 1. část“ – vypracování projektové dokumentace včetně inženýrské činnosti, výkonu funkce „Koordinátora bezpečnosti práce“ ve fázi přípravy stavby a dozoru projektanta při realizaci stavby. [ted:567296-2024](https://ted.europa.eu/en/notice/-/detail/567296-2024)
- **Saw** 2024-03-25: Povodí Vltavy, státní podnik, Příprava opatření na DI pro přepravu NTK pro NJZ ETE – Povodí Vltavy – Slapy, horní a dolní voda (STC2667). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2667?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-03-25.  
  **Happened** 2025-03-06, 346 days later: Povodí Vltavy, státní podnik, Příprava opatření na DI pro přepravu NTK pro NJZ ETE – Povodí Vltavy – Slapy, objezd hráze: DSP+IČSP+DPS+AD. [ted:148022-2025](https://ted.europa.eu/en/notice/-/detail/148022-2025)
- **Saw** 2024-08-20: Jihočeský kraj, Severní obchvat Dačic, silnice II/151 (JHC1142). [source](https://portal.cenia.cz/eiasea/detail/EIA_JHC1142?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-08-20.  
  **Happened** 2024-09-20, 31 days later: Jihočeský kraj, „Severní obchvat Dačic, silnice II/151, 1. část“ – vypracování projektové dokumentace včetně inženýrské činnosti, výkonu funkce „Koordinátora bezpečnosti práce“ ve fázi přípravy stavby a dozoru projektanta při realizaci stavby. [ted:567296-2024](https://ted.europa.eu/en/notice/-/detail/567296-2024)

Signals with no tender (false alarms): 2021-02-15 GEMEC - UNION a.s. (HKK1001); 2024-10-23 Ridera Bohemia a.s. (MSK2390); 2024-02-01 COLAS CZ, a.s. (PLK2046).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
