# PARTIAL: TED next-notice field (day, month or quarter stated), sector it (same 5-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.24 (95% interval 0.96 to 1.60) over a baseline of 21%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 665 in the file, 389 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 101 of 389 (95% interval 22% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 26%; n=389) |
| Baseline 2: matched organisations without the signal | 6.1% (1265 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.24 (95% interval 0.96 to 1.60) |
| Lift over matched organisations | 4.18 (95% interval 2.74 to 6.36) |
| Lead time (signal to tender) | median 1120.0 days; middle half 726.0 to 1422.0; 99% at least 30 days ahead (n=101) |
| Real tenders in scope | 64781; caught 223 (0.3%); missed 64558 |
| Of those in Viran's dataset | 213 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 414 | 18% (76) | 0.2% (160 of 64781) | 1.07 |
| balanced | 90 | 389 | 26% (101) | 0.3% (223 of 64781) | 1.24 |
| wide | 270 | 290 | 34% (98) | 0.5% (354 of 64781) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 389 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 22% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.24 (95% interval 0.96 to 1.60) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.18 (95% interval 2.74 to 6.36) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1120.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-15: before 21% (58 of 273), after 37% (43 of 116)

## Leakage
- Signals with any linked tender: 153. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 665.

## Out of time
- cut 2022-07-15: before 21% (58 of 273), after 37% (43 of 116). Holds.

## Organisations
- 420 organisations in the signals, 420 found as buyers in the corpus (301 exact name, 0 by name inside name, 0 by key words, 119 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-23: Sąd Apelacyjny w Szczecinie, Dostawa serwerów i urządzeń sieciowych na rzecz sądów powszechnych apelacji szczecińskiej | Estimated timing for further notices: sierpień 2022 | parsed window 2022-08-01..2022-08-31 (month) (426378-2021). [source](https://ted.europa.eu/en/notice/-/detail/426378-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2022-11-14.  
  **Happened** 2022-08-08, 350 days later: SĄD APELACYJNY W SZCZECINIE, Dostawa serwerów i urządzeń sieciowych na rzecz sądów powszechnych apelacji szczecińskiej. [ted:431660-2022](https://ted.europa.eu/en/notice/-/detail/431660-2022)
- **Saw** 2022-03-07: Vergabe und Beschaffungszentrum Dortmund, Handelspartnerermittlung RV über den Bezug von Adobe Produkten | Estimated timing for further notices: 03/2026 | parsed window 2026-03-01..2026-03-31 (month) (118889-2022). [source](https://ted.europa.eu/en/notice/-/detail/118889-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-04-10, 1495 days later: Vergabe und Beschaffungszentrum Dortmund, Bewerbermanagementsoftware. [ted:245904-2026](https://ted.europa.eu/en/notice/-/detail/245904-2026)
- **Saw** 2022-04-27: RADIO FRANCE, Prestations intellectuelles techniques sur les environnements et produits numériques de Radio France | Estimated timing for further notices: Juin 2026 | parsed window 2026-06-01..2026-06-30 (month) (221270-2022). [source](https://ted.europa.eu/en/notice/-/detail/221270-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-09-13.  
  **Happened** 2026-03-19, 1422 days later: RADIO FRANCE, PI techniques environnement et produits numériques. [ted:191934-2026](https://ted.europa.eu/en/notice/-/detail/191934-2026)
- **Saw** 2023-03-31: Berliner Feuerwehr, Zero Trust Network Access | Estimated timing for further notices: 1. Quartal 2026 | parsed window 2026-01-01..2026-03-31 (quarter) (193466-2023). [source](https://ted.europa.eu/en/notice/-/detail/193466-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-05-15.  
  **Happened** 2026-04-24, 1120 days later: Berliner Feuerwehr, Zero Trust Network Access Lizenzen. [ted:280625-2026](https://ted.europa.eu/en/notice/-/detail/280625-2026)
- **Saw** 2023-11-15: БЪЛГАРСКИ СПОРТЕН ТОТАЛИЗАТОР ДП, „Поддръжка на софтуерни системи“, по обособени позиции | Estimated timing for further notices: октомври 2025 г. | parsed window 2025-10-01..2025-10-31 (month) (693028-2023). [source](https://ted.europa.eu/en/notice/-/detail/693028-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-11-10, 726 days later: БЪЛГАРСКИ СПОРТЕН ТОТАЛИЗАТОР ДП, „Поддръжка на софтуерни системи“, по обособени позиции. [ted:744937-2025](https://ted.europa.eu/en/notice/-/detail/744937-2025)

Signals with no tender (false alarms): 2023-01-09 crpnpac (13010-2023); 2021-06-25 Rijksuniversiteit Groningen (318482-2021); 2022-02-28 afld (106728-2022).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
