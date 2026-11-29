# DEAD: A direct award is justified by a terminated contract

**Idea.** A buyer that hands the work to someone without a tender because the old contract was terminated has only bought time: the real call follows.
**Rule.** If a direct-award notice gives a terminated contract as its reason, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.14, interval 0.90 to 1.44, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 690 in the file, 493 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 117 of 493 (95% interval 20% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 24%; n=493) |
| Baseline 2: matched organisations without the signal | 3.0% (1987 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.14 (95% interval 0.90 to 1.44) |
| Lift over matched organisations | 7.78 (95% interval 4.62 to 13.10) |
| Lead time (signal to tender) | median 93.0 days; middle half 35.0 to 195.0; 80% at least 30 days ahead (n=117) |
| Real tenders in scope | 104896; caught 733 (0.7%); missed 104163 |
| Of those in Viran's dataset | 695 in scope, 6 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 590 | 18% (106) | 0.4% (409 of 104896) | 1.24 |
| balanced | 365 | 493 | 24% (117) | 0.7% (733 of 104896) | 1.14 |
| wide | 730 | 327 | 32% (105) | 1.1% (1102 of 104896) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 493 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 20% to 28% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 0.90 to 1.44) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.78 (95% interval 4.62 to 13.10) over a baseline of 3.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-20: before 25% (87 of 346), after 20% (30 of 147)

## Leakage
- Signals with any linked tender: 183. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (6.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 690.

## Out of time
- cut 2024-12-20: before 25% (87 of 346), after 20% (30 of 147). Holds.

## Organisations
- 561 organisations in the signals, 561 found as buyers in the corpus (224 exact name, 0 by name inside name, 0 by key words, 337 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-06: GMINA ANDRESPOL, Direct award justified by a terminated contract ("rozwiązaniu umowy"): Dostawa energii elektrycznej do obiektów Zamawiającego oraz jednostek organizacyjnych Gminy Andrespol (9595-2023). [source](https://ted.europa.eu/en/notice/-/detail/9595-2023)  
  **Predicted** If a direct-award notice gives a terminated contract as its reason, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-01-06.  
  **Happened** 2023-10-16, 283 days later: Gmina Andrespol, Dostawa energii elektrycznej do obiektów Zamawiającego oraz jednostek organizacyjnych Gminy Andrespol. [ted:625619-2023](https://ted.europa.eu/en/notice/-/detail/625619-2023)
- **Saw** 2023-05-26: Landkreis Augsburg, Direct award justified by a terminated contract ("gekündigt"): Generalsanierung des Justus-von-Liebig-Gymnasiums Neusäß mit Neubau Dreifachturnhalle und Mensa - Abbruch- und Rückbauarbeiten Stahlbeton Fassade (312662-2023). [source](https://ted.europa.eu/en/notice/-/detail/312662-2023)  
  **Predicted** If a direct-award notice gives a terminated contract as its reason, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-05-25.  
  **Happened** 2023-06-06, 11 days later: Landkreis Augsburg, Generalsanierung des Justus-von-Liebig-Gymnasiums Neusäß mit Neubau Dreifachturnhalle und Mensa - Dachabdichtungsarbeiten. [ted:336086-2023](https://ted.europa.eu/en/notice/-/detail/336086-2023)
- **Saw** 2025-02-24: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Katowicach im. sierżanta Grzegorza Załogi, Direct award justified by a terminated contract ("odstąpienie od umowy"): Dostawa odczynników wraz z dzierżawą analizatora do badań ogólnych moczu (123135-2025). [source](https://ted.europa.eu/en/notice/-/detail/123135-2025)  
  **Predicted** If a direct-award notice gives a terminated contract as its reason, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-02-24.  
  **Happened** 2025-05-28, 93 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji, „Dostawa odczynników wraz z dzierżawą analizatorów dla  SP ZOZ MSWiA w Szczecinie.”. [ted:345114-2025](https://ted.europa.eu/en/notice/-/detail/345114-2025)
- **Saw** 2025-02-27: Gmina Dobra, Direct award justified by a terminated contract ("wypowiedzenia umowy"): Odbiór i zagospodarowanie odpadów komunalnych ze stacjonarnego PSZOK-u usytuowanego na terenie gminy Dobra. (132381-2025). [source](https://ted.europa.eu/en/notice/-/detail/132381-2025)  
  **Predicted** If a direct-award notice gives a terminated contract as its reason, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-02-27.  
  **Happened** 2025-09-10, 195 days later: Gmina Dobra, Odbiór i zagospodarowanie odpadów komunalnych ze stacjonarnego PSZOK-u usytuowanego na terenie gminy Dobra. [ted:589895-2025](https://ted.europa.eu/en/notice/-/detail/589895-2025)
- **Saw** 2025-08-11: Landratsamt Main-Spessart - Vergabestelle, Direct award justified by a terminated contract ("außerordentliches kündigung"): Neubau Dreifachsporthalle Marktheidenfeld (523643-2025). [source](https://ted.europa.eu/en/notice/-/detail/523643-2025)  
  **Predicted** If a direct-award notice gives a terminated contract as its reason, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-08-11.  
  **Happened** 2025-09-15, 35 days later: Landratsamt Main-Spessart - Vergabestelle, Neubau Dreifachsporthalle Marktheidenfeld: Metallbauarbeiten. [ted:601902-2025](https://ted.europa.eu/en/notice/-/detail/601902-2025)

Signals with no tender (false alarms): 2023-01-02 Szpital Uniwersytecki nr 1 im. A. Jurasza (207-2023); 2023-10-13 ОБЩИНА ЛЯСКОВЕЦ (619660-2023); 2024-12-06 Stadt Freiburg i. Br. - Vergabemanagement (748465-2024).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27; [ted:824643-2026](https://ted.europa.eu/en/notice/-/detail/824643-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
