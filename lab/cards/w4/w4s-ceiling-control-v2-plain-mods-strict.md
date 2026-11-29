# DEAD: Control for the round-3 ceiling list: plain modification notices of the same buyers (strict join)

**Idea.** Control group, not a signal: modification notices of the buyers in the round-3 ceiling list that match no ceiling phrase.
**Rule.** CONTROL (strict join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.50, interval 0.38 to 0.67, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 750 in the file, 637 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 65 of 637 (95% interval 8.1% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 10%; n=637) |
| Baseline 2: matched organisations without the signal | 1.4% (438 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 0.50 (95% interval 0.38 to 0.67) |
| Lift over matched organisations | 6.89 (95% interval 3.52 to 13.49) |
| Lead time (signal to tender) | median 106.0 days; middle half 52.0 to 211.0; 86% at least 30 days ahead (n=65) |
| Real tenders in scope | 37130; caught 153 (0.4%); missed 36977 |
| Of those in Viran's dataset | 239 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 690 | 7.1% (49) | 0.3% (99 of 37130) | 0.69 |
| balanced | 365 | 637 | 10% (65) | 0.4% (153 of 37130) | 0.50 |
| wide | 540 | 577 | 13% (74) | 0.6% (211 of 37130) | 0.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 637 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 8.1% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.50 (95% interval 0.38 to 0.67) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.89 (95% interval 3.52 to 13.49) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 106.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-03: before 8.7% (39 of 446), after 14% (26 of 191)

## Leakage
- Signals with any linked tender: 99. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 750.

## Out of time
- cut 2024-09-03: before 8.7% (39 of 446), after 14% (26 of 191). Does not hold.

## Organisations
- 162 organisations in the signals, 162 found as buyers in the corpus (70 exact name, 0 by name inside name, 0 by key words, 92 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-08: DB Netz AG (Bukr 16), modification notice without ceiling phrase: Projektsteuerungsleistung für das ESTW Elm.. [source](https://ted.europa.eu/en/notice/-/detail/80293-2023)  
  **Predicted** CONTROL (strict join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2024-02-08.  
  **Happened** 2023-02-21, 13 days later: DB Netz AG (Bukr 16), Projektsteuerung NBS Frankfurt-Mannheim in 5 Losen. [ted:108308-2023](https://ted.europa.eu/en/notice/-/detail/108308-2023)
- **Saw** 2023-07-25: DB Netz AG (Bukr 16), modification notice without ceiling phrase: SPGK Elektrische Energieanlagen Tunnel Rastatt. [source](https://ted.europa.eu/en/notice/-/detail/450225-2023)  
  **Predicted** CONTROL (strict join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2024-07-24.  
  **Happened** 2023-09-15, 52 days later: DB Netz AG (Bukr 16), WKSP_ESTW Rüsselsheim, Neubau elektrische Energieanlagen. [ted:554383-2023](https://ted.europa.eu/en/notice/-/detail/554383-2023)
- **Saw** 2023-08-25: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТА АННА" СОФИЯ АД, modification notice without ceiling phrase: Доставка на специфични медицински изделия и консумативи за отделение по инвазивна кардиология към Клиника по кардиология при УМБАЛ „Света Анна” – София АД – Част първа. [source](https://ted.europa.eu/en/notice/-/detail/515439-2023)  
  **Predicted** CONTROL (strict join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2024-08-24.  
  **Happened** 2024-06-07, 287 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТА АННА" СОФИЯ АД, Доставка на специфични медицински изделия и консумативи за отделение по инвазивна кардиология към Клиника по кардиология при УМБАЛ „Света Анна” – София АД – Част Трета. [ted:337302-2024](https://ted.europa.eu/en/notice/-/detail/337302-2024)
- **Saw** 2024-03-27: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, modification notice without ceiling phrase: Contratación del servicio de mantenimiento preventivo, correctivo y de conservación de las puertas automáticas de los centros de FRATERNIDAD-MUPRESPA.. [source](https://ted.europa.eu/en/notice/-/detail/184927-2024)  
  **Predicted** CONTROL (strict join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2025-03-27.  
  **Happened** 2024-10-24, 211 days later: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, Contratación del servicio de mantenimiento preventivo, correctivo y de conservación de las puertas automáticas de los centros de FRATERNIDAD-MUPRESPA. [ted:646974-2024](https://ted.europa.eu/en/notice/-/detail/646974-2024)
- **Saw** 2025-03-20: Generalna Dyrekcja Dróg Krajowych i Autostrad, modification notice without ceiling phrase: Projekt i budowa drogi S19 na odcinku węzeł Boćki (bez węzła) - Malewice. [source](https://ted.europa.eu/en/notice/-/detail/180561-2025)  
  **Predicted** CONTROL (strict join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2026-03-20.  
  **Happened** 2025-07-04, 106 days later: Generalna Dyrekcja Dróg Krajowych i Autostrad, Projekt i budowa drogi S19 odc. węzeł Dobrzyniewo Północ. [ted:436400-2025](https://ted.europa.eu/en/notice/-/detail/436400-2025)

Signals with no tender (false alarms): 2023-01-04 DB Netz AG (Bukr 16); 2023-10-06 Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság; 2024-07-10 DB Netz AG (Bukr 16).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
