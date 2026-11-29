# PARTIAL: Poland: KIO annuls the buyer's own cancellation of a procedure (second control)

**Idea.** Second control: the buyer wanted to cancel and the chamber said no, so the old procedure must go on.
**Rule.** Control: if KIO annuls a buyer's cancellation of its procedure, test whether a new competition notice from the same buyer for the same object (a different procedure) still follows within 240 days of the ruling becoming public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Krajowa Izba Odwoławcza rulings, UZP search (orzeczenia.uzp.gov.pl)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.25 (95% interval 0.74 to 2.09) over a baseline of 24%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 104 in the file, 78 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 23 of 78 (95% interval 21% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 29%; n=78) |
| Baseline 2: matched organisations without the signal | 1.0% (338 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.25 (95% interval 0.74 to 2.09) |
| Lift over matched organisations | 18.08 (95% interval 3.18 to 102.80) |
| Lead time (signal to tender) | median 53.0 days; middle half 24.0 to 118.5; 65% at least 30 days ahead (n=23) |
| Real tenders in scope | 30226; caught 171 (0.6%); missed 30055 |
| Of those in Viran's dataset | 125 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 88 | 23% (20) | 0.3% (97 of 30226) | 1.53 |
| balanced | 240 | 78 | 29% (23) | 0.6% (171 of 30226) | 1.25 |
| wide | 365 | 64 | 34% (22) | 0.7% (225 of 30226) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 78 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 21% to 40% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.25 (95% interval 0.74 to 2.09) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.08 (95% interval 3.18 to 102.80) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 104 of 104 dates are estimates; scored 5 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 53.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-05: before 30% (16 of 54), after 29% (7 of 24)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 2.9%.
- Hits inside 7 days: 3 (13%). Signals dated by an archive copy or an estimate: 104. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-05: before 30% (16 of 54), after 29% (7 of 24). Holds.

## Organisations
- 104 organisations in the signals, 104 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 88 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-25: Regionalny Szpital Specjalistyczny im Dr. Władysława Biegańskiego, KIO annuls the buyer's own cancellation | challenged notice 464075-2022: Dostawy asortymentu medycznego jednorazowego użytku na okres 24 miesięcy (KIO 1193/23). [source](https://orzeczenia.uzp.gov.pl/Home/Details/19586)  
  **Predicted** Control: if KIO annuls a buyer's cancellation of its procedure, test whether a new competition notice from the same buyer for the same object (a different procedure) still follows within 240 days of the ruling becoming public. Window closes 2024-02-20.  
  **Happened** 2023-07-19, 24 days later: Regionalny Szpital Specjalistyczny im Dr. Władysława Biegańskiego, Dostawy asortymentu jednorazowego dla Chirurgii Ogólnej i Bariatrycznej na okres 24 miesięcy - Z/59/PN/23. [ted:437169-2023](https://ted.europa.eu/en/notice/-/detail/437169-2023)
- **Saw** 2024-04-13: PKP Polskie Linie Kolejowe S.A., KIO annuls the buyer's own cancellation | challenged notice 356936-2022: Pełnienie nadzoru nad realizacją robót budowlanych oraz nad wykonaniem projektu wykonawczego i realizacją robót budowlanych na zabudowę urządzeń sterowania ruchem kolejowym (...) (KIO 379/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/19820)  
  **Predicted** Control: if KIO annuls a buyer's cancellation of its procedure, test whether a new competition notice from the same buyer for the same object (a different procedure) still follows within 240 days of the ruling becoming public. Window closes 2024-12-09.  
  **Happened** 2024-04-17, 4 days later: PKP Polskie Linie Kolejowe S.A., Zarządzanie i nadzór nad realizacją Zadania 2 pn: „Przeniesienie sterowania stacją Nidzica do LCS Działdowo wraz z zabudową urządzeń komputerowych i dostosowaniem nastawni Nidzica do zdalnego sterowania”. [ted:227988-2024](https://ted.europa.eu/en/notice/-/detail/227988-2024)
- **Saw** 2024-12-20: Miasto Grajewo, KIO annuls the buyer's own cancellation | challenged notice 288460-2024: Odbieranie odpadów komunalnych na terenie miasta Grajewo od właścicieli nieruchomości zamieszkałych i części nieruchomości niezamieszkałych w okresie 12 miesięcy od dnia 08.07.2024 r. (KIO 3776/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/20870)  
  **Predicted** Control: if KIO annuls a buyer's cancellation of its procedure, test whether a new competition notice from the same buyer for the same object (a different procedure) still follows within 240 days of the ruling becoming public. Window closes 2025-08-17.  
  **Happened** 2025-04-07, 108 days later: Miasto Grajewo, Odbieranie odpadów komunalnych na terenie miasta Grajewo od właścicieli nieruchomości zamieszkałych i części nieruchomości niezamieszkałych w okresie 6 miesięcy od dnia podpisania umowy (nie wcześniej niż od 9.07.2025 r.). [ted:222276-2025](https://ted.europa.eu/en/notice/-/detail/222276-2025)
- **Saw** 2025-02-06: Urząd Miasta Stołecznego Warszawy Dzielnica Praga-Południe, KIO annuls the buyer's own cancellation | challenged notice 567840-2024: Montaż instalacji fotowoltaicznej dla :
a)	Centrum Kształcenia Ustawicznego nr 5 przy ul. Mińskiej 1/5 w dzielnicy 
Praga-Południe w Warszawie;
b)	Centrum Kształcenia Zawodowego nr 1 przy ul. Berka Joselewicza 4 w dzielnicy
 Pr (KIO 4493/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/21362)  
  **Predicted** Control: if KIO annuls a buyer's cancellation of its procedure, test whether a new competition notice from the same buyer for the same object (a different procedure) still follows within 240 days of the ruling becoming public. Window closes 2025-10-04.  
  **Happened** 2025-07-28, 172 days later: Urząd Miasta Stołecznego Warszawy Dzielnica Praga-Południe, Montaż instalacji fotowoltaicznej dla :
a)	Centrum Kształcenia Ustawicznego nr 5 przy ul. Mińskiej 1/5 w dzielnicy 
Praga-Południe w Warszawie;
b)	Centrum Kształcenia Zawodowego nr 1 przy ul. Berka Joselewicza 4 w dzielnicy
 Praga-Południe w Warszawie;
c)	Dzielnicowym Biurze Finansów Oświaty przy ul. Grochowskiej 262 w dzielnicy 
Praga-Południe w Warszawie.. [ted:492084-2025](https://ted.europa.eu/en/notice/-/detail/492084-2025)
- **Saw** 2025-09-28: Powiat Sokólski – Zarząd Powiatu Sokólskiego, KIO annuls the buyer's own cancellation | challenged notice 250332-2025: Dostawa wyposażenia na potrzeby Branżowego Centrum Umiejętności w dziedzinie drogownictwa przy Zespole Szkół Rolniczych im. mjr Henryka Dobrzańskiego - Hubala w Sokółce (KIO 2808/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/30117)  
  **Predicted** Control: if KIO annuls a buyer's cancellation of its procedure, test whether a new competition notice from the same buyer for the same object (a different procedure) still follows within 240 days of the ruling becoming public. Window closes 2026-05-26.  
  **Happened** 2025-11-20, 53 days later: Powiat Sokólski – Zarząd Powiatu Sokólskiego, Dostawa wyposażenia na potrzeby Branżowego Centrum Umiejętności w dziedzinie drogownictwa przy Zespole Szkół Rolniczych im. mjr Henryka Dobrzańskiego Hubala w Sokółce - Ładowarka kołowa. [ted:768985-2025](https://ted.europa.eu/en/notice/-/detail/768985-2025)

Signals with no tender (false alarms): 2023-03-20 Państwowe Gospodarstwo Wodne Wody Polskie, ul. Żelazna 59A, 00-848 Warszawa – Regionalny Zarząd Gospodarki Wodnej w Bydgoszczy (KIO 170/23); 2025-01-20 Gmina Liszki (KIO 4269/24); 2025-08-24 ZARZĄD DRÓG WOJEWÓDZKICH W KATOWICACH (KIO 2395/25).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824691-2026](https://ted.europa.eu/en/notice/-/detail/824691-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
