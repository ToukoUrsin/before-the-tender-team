# DEAD: Control for the round-3 ceiling list: plain modification notices of the same buyers (loose join)

**Idea.** Control group, not a signal: modification notices of the buyers in the round-3 ceiling list that match no ceiling phrase.
**Rule.** CONTROL (loose join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.69, interval 0.58 to 0.82, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 750 in the file, 637 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 150 of 637 (95% interval 20% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 24%; n=637) |
| Baseline 2: matched organisations without the signal | 6.5% (438 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 0.69 (95% interval 0.58 to 0.82) |
| Lift over matched organisations | 3.59 (95% interval 2.60 to 4.97) |
| Lead time (signal to tender) | median 76.0 days; middle half 28.0 to 173.8; 73% at least 30 days ahead (n=150) |
| Real tenders in scope | 37130; caught 883 (2.4%); missed 36247 |
| Of those in Viran's dataset | 239 in scope, 5 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 690 | 18% (121) | 1.4% (515 of 37130) | 0.83 |
| balanced | 365 | 637 | 24% (150) | 2.4% (883 of 37130) | 0.69 |
| wide | 540 | 577 | 26% (151) | 3.1% (1149 of 37130) | 0.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 637 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 20% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.69 (95% interval 0.58 to 0.82) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.59 (95% interval 2.60 to 4.97) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 76.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-03: before 23% (101 of 446), after 26% (49 of 191)

## Leakage
- Signals with any linked tender: 206. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (4.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 750.

## Out of time
- cut 2024-09-03: before 23% (101 of 446), after 26% (49 of 191). Does not hold.

## Organisations
- 162 organisations in the signals, 162 found as buyers in the corpus (70 exact name, 0 by name inside name, 0 by key words, 92 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-13: DB Netz AG (Bukr 16), modification notice without ceiling phrase: Bauüberwachungsleistungen und SiGeKo: BÜ Ersatzmaßnahme Frankfurter Landstraße in Hanau. [source](https://ted.europa.eu/en/notice/-/detail/619699-2023)  
  **Predicted** CONTROL (loose join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2024-10-12.  
  **Happened** 2023-11-10, 28 days later: DB Netz AG (Bukr 16), Bauüberwachungsleistungen; EBR Plathnerstraße. [ted:685529-2023](https://ted.europa.eu/en/notice/-/detail/685529-2023)
- **Saw** 2024-01-30: DB Netz AG (Bukr 16), modification notice without ceiling phrase: Bauüberwachung für den OLA - Neubau  Abstellanlage Gbf Schwerin. [source](https://ted.europa.eu/en/notice/-/detail/60331-2024)  
  **Predicted** CONTROL (loose join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2025-01-29.  
  **Happened** 2024-11-04, 279 days later: DB Projekt Stuttgart-Ulm GmbH (Bukr 5S), S21=OE8=PE-17-BUE-308=1.7; Bauüberwachung bahntechnische Ausrüstung TK (Los 1; Los 2). [ted:668059-2024](https://ted.europa.eu/en/notice/-/detail/668059-2024)
- **Saw** 2024-02-23: Semmelweis Egyetem, modification notice without ceiling phrase: Fülimplantátum rendszerek 4 részben. [source](https://ted.europa.eu/en/notice/-/detail/112933-2024)  
  **Predicted** CONTROL (loose join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2025-02-22.  
  **Happened** 2024-03-05, 11 days later: Semmelweis Egyetem, Fülimplantátum rendszerek beszerzése. [ted:133587-2024](https://ted.europa.eu/en/notice/-/detail/133587-2024)
- **Saw** 2024-08-13: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., modification notice without ceiling phrase: „Acord-cadru de servicii de întreținere, reparare și furnizare piese de schimb pentru autogreder Caterpillar 120M, pe o perioadă de 2 ani”. [source](https://ted.europa.eu/en/notice/-/detail/487587-2024)  
  **Predicted** CONTROL (loose join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2025-08-13.  
  **Happened** 2024-10-28, 76 days later: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., „Acord cadru pe 2 ani pentru servicii de întreținere și reparare a parcului auto cu înlocuire piese de schimb – MERCEDES  UNIMOG 423”   – DRDP Brasov. [ted:654104-2024](https://ted.europa.eu/en/notice/-/detail/654104-2024)
- **Saw** 2025-01-29: ОБЩИНА ЯМБОЛ, modification notice without ceiling phrase: Основен ремонт на участък от ул. "Преслав", на север от ул. "Димитър Благоев", от кръстовище с ул. "Тимок" до кръстовище с околовръстен път изток, включително площта на кръстовищата.. [source](https://ted.europa.eu/en/notice/-/detail/61634-2025)  
  **Predicted** CONTROL (loose join): a plain modification notice of the same buyers, then the same buyer's new call for the same object within 365 days. Window closes 2026-01-29.  
  **Happened** 2025-07-21, 173 days later: ОБЩИНА ЯМБОЛ, „РАМКОВО СПОРАЗУМЕНИЕ ЗА ИЗГРАЖДАНЕ, РЕМОНТ, РЕКОНСТРУКЦИЯ БЛАГОУСТРОЯВАНЕ И РЕХАБИЛИТАЦИЯ НА ВЪТРЕШНОКВАРТАЛНИ УЛИЦИ И ПРИЛЕЖАЩИ ПЛОЩИ КЪМ ТЯХ, АЛЕИ, ПАРКОМЕСТА И ВЕЛОСИПЕДНИ ЗОНИ ПО ТРИ ОБОСОБЕНИ ПОЗИЦИИ“. [ted:473885-2025](https://ted.europa.eu/en/notice/-/detail/473885-2025)

Signals with no tender (false alarms): 2023-01-04 DB Netz AG (Bukr 16); 2023-10-13 Helsingin kaupunki; 2024-07-17 Technická správa komunikací hl. m. Prahy, a.s..
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
