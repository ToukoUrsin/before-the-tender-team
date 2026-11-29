# PARTIAL: Czechia: EIA screening conclusion published (závěr zjišťovacího řízení) by a state, regional or municipal body, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech state, regional or municipal body has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.05 (95% interval 0.63 to 1.74) over a baseline of 13%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 351 in the file, 228 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 32 of 228 (95% interval 10% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 14%; n=185) |
| Baseline 2: matched organisations without the signal | 0.1% (175 control organisations) |
| Same organisations, same length of time just before the signal | 5.2% |
| Lift over random days | 1.05 (95% interval 0.63 to 1.74) |
| Lift over matched organisations | 46.43 (95% interval 4.38 to 492.04) |
| Lead time (signal to tender) | median 361.0 days; middle half 158.5 to 479.2; 91% at least 30 days ahead (n=32) |
| Real tenders in scope | 9620; caught 154 (1.6%); missed 9466 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 288 | 7.6% (22) | 0.8% (72 of 9620) | 0.74 |
| balanced | 730 | 228 | 14% (32) | 1.6% (154 of 9620) | 1.05 |
| wide | 1095 | 184 | 22% (40) | 2.8% (270 of 9620) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 228 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 10% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.05 (95% interval 0.63 to 1.74) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 46.43 (95% interval 4.38 to 492.04) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 361.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-31: before 14% (22 of 160), after 15% (10 of 68)

## Leakage
- Signals with any linked tender: 70. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-31: before 14% (22 of 160), after 15% (10 of 68). Holds.

## Organisations
- 136 organisations in the signals, 136 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 119 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-31: Správa železnic, státní organizace, Rekonstrukce traťového úseku Kutná Hora (mimo) - Kolín (mimo) (OV1244). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV1244?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-08-31.  
  **Happened** 2022-12-09, 465 days later: Správa železnic, státní organizace, Rekonstrukce traťového úseku Kutná Hora (mimo) - Kolín (mimo). [ted:682134-2022](https://ted.europa.eu/en/notice/-/detail/682134-2022)
- **Saw** 2022-12-16: Jihočeský kraj, Severní obchvat Dačic, silnice II/151 (JHC1044). [source](https://portal.cenia.cz/eiasea/detail/EIA_JHC1044?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-12-15.  
  **Happened** 2024-09-20, 644 days later: Jihočeský kraj, „Severní obchvat Dačic, silnice II/151, 1. část“ – vypracování projektové dokumentace včetně inženýrské činnosti, výkonu funkce „Koordinátora bezpečnosti práce“ ve fázi přípravy stavby a dozoru projektanta při realizaci stavby. [ted:567296-2024](https://ted.europa.eu/en/notice/-/detail/567296-2024)
- **Saw** 2024-03-25: Povodí Vltavy, státní podnik, Příprava opatření na DI pro přepravu NTK pro NJZ ETE – Povodí Vltavy – Slapy, horní a dolní voda (STC2667). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2667?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-03-25.  
  **Happened** 2025-03-06, 346 days later: Povodí Vltavy, státní podnik, Příprava opatření na DI pro přepravu NTK pro NJZ ETE – Povodí Vltavy – Slapy, objezd hráze: DSP+IČSP+DPS+AD. [ted:148022-2025](https://ted.europa.eu/en/notice/-/detail/148022-2025)
- **Saw** 2024-07-25: Pražská developerská společnost, příspěvková organizace, Dolní Počernice - Projekt 1 (PHA1215). [source](https://portal.cenia.cz/eiasea/detail/EIA_PHA1215?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-07-25.  
  **Happened** 2024-11-11, 109 days later: Pražská developerská společnost, příspěvková organizace, VÝBĚR ZPRACOVATELE PROJEKTOVÉ DOKUMENTACE K PROJEKTU
DOLNÍ POČERNICE – PROJEKT 2; INVESTIČNÍ AKCE PDS Č. 0045900. [ted:683822-2024](https://ted.europa.eu/en/notice/-/detail/683822-2024)
- **Saw** 2024-08-20: Jihočeský kraj, Severní obchvat Dačic, silnice II/151 (JHC1142). [source](https://portal.cenia.cz/eiasea/detail/EIA_JHC1142?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-08-20.  
  **Happened** 2024-09-20, 31 days later: Jihočeský kraj, „Severní obchvat Dačic, silnice II/151, 1. část“ – vypracování projektové dokumentace včetně inženýrské činnosti, výkonu funkce „Koordinátora bezpečnosti práce“ ve fázi přípravy stavby a dozoru projektanta při realizaci stavby. [ted:567296-2024](https://ted.europa.eu/en/notice/-/detail/567296-2024)

Signals with no tender (false alarms): 2021-05-06 Ředitelství silnic a dálnic s. p. (HKK1014); 2021-05-25 Ředitelství silnic a dálnic s. p. (MZP505); 2024-04-24 Ředitelství silnic a dálnic s. p. (PLK2051).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
