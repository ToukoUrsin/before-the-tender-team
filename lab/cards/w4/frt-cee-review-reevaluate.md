# DEAD: Central Europe (PL, SK, HU, SI): the review body orders only a step redone (control group)

**Idea.** Control group: when the review body annuls only the award decision or orders the unlawful step redone, the same procedure continues and no new call is needed.
**Rule.** Control: if the national review body annuls only the award decision or orders the unlawful step redone (Poland, Slovakia, Hungary, Slovenia), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Review-body decisions of four countries: Poland (KIO rulings, orzeczenia.uzp.gov.pl), Slovakia (UVO decisions on objections, uvo.gov.sk), Hungary (Arbitration Board decisions, dontobizottsag.kozbeszerzes.hu), Slovenia (review commission decisions, dkom.si)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.18, interval 0.99 to 1.42, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1111 in the file, 815 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 199 of 815 (95% interval 22% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 24%; n=815) |
| Baseline 2: matched organisations without the signal | 1.0% (1249 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.18 (95% interval 0.99 to 1.42) |
| Lift over matched organisations | 22.93 (95% interval 11.71 to 44.90) |
| Lead time (signal to tender) | median 108.0 days; middle half 37.5 to 184.0; 78% at least 30 days ahead (n=199) |
| Real tenders in scope | 132737; caught 821 (0.6%); missed 131916 |
| Of those in Viran's dataset | 577 in scope, 15 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 959 | 13% (127) | 0.3% (438 of 132737) | 1.06 |
| balanced | 240 | 815 | 24% (199) | 0.6% (821 of 132737) | 1.18 |
| wide | 365 | 690 | 30% (205) | 0.8% (1060 of 132737) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 815 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 22% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 0.99 to 1.42) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 22.93 (95% interval 11.71 to 44.90) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1111 of 1111 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 108.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-08: before 24% (137 of 570), after 25% (62 of 245)

## Leakage
- Signals with any linked tender: 329. Tender on or before the signal (and none after): 0. Same procedure as the signal: 15. Share not ahead: 3.6%.
- Hits inside 7 days: 15 (7.5%). Signals dated by an archive copy or an estimate: 1111. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-08: before 24% (137 of 570), after 25% (62 of 245). Holds.

## Organisations
- 910 organisations in the signals, 910 found as buyers in the corpus (199 exact name, 1 by name inside name, 0 by key words, 710 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-08: Miejskie Zakłady Autobusowe sp. z o.o., KIO orders the selection annulled and the bids re-evaluated | challenged notice 535165-2024: Zakup i dostawa 30 szt. autobusów elektrycznych klasy maxi (12m) i 50 szt. autobusów przegubowych (18m) (POL KIO 4491/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/21361)  
  **Predicted** Control: if the national review body annuls only the award decision or orders the unlawful step redone (Poland, Slovakia, Hungary, Slovenia), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being public. Window closes 2025-10-06.  
  **Happened** 2025-02-19, 11 days later: Miejskie Zakłady Autobusowe sp. z o.o., Zakup i dostawa 90 szt. autobusów elektrycznych, wraz z prawem opcji. [ted:111032-2025](https://ted.europa.eu/en/notice/-/detail/111032-2025)
- **Saw** 2025-03-17: Správa Národného parku Veľká Fatra so sídlom v Martine, UVO orders the buyer to remove the unlawful state; the procedure continues | challenged notice 486300-2024: Pestovateľské činnosti na roky 2024 - 2027 (SVK 4886-6000/2025-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/14869?cHash=cba7c07adb2bc17b7578d7c512d03eb4)  
  **Predicted** Control: if the national review body annuls only the award decision or orders the unlawful step redone (Poland, Slovakia, Hungary, Slovenia), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being public. Window closes 2025-11-12.  
  **Happened** 2025-09-17, 184 days later: Správa Národného parku Veľká Fatra so sídlom v Martine, Lesnícke práce pestovateľská činnosť v NP Veľká Fatra. [ted:607889-2025](https://ted.europa.eu/en/notice/-/detail/607889-2025)
- **Saw** 2025-05-25: Generalna Dyrekcja Dróg Krajowych i Autostrad, KIO orders the selection annulled and the bids re-evaluated | challenged notice 500470-2024: Wykonanie archeologicznych ratowniczych badań wykopaliskowych wraz z opracowaniem wyników badań w pasie drogi ekspresowej S8 Wrocław (Magnice) – Kłodzko, odcinek III: Wrocław (Magnice) – Łagiewniki z podział (POL KIO 1064/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/25880)  
  **Predicted** Control: if the national review body annuls only the award decision or orders the unlawful step redone (Poland, Slovakia, Hungary, Slovenia), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being public. Window closes 2026-01-20.  
  **Happened** 2026-01-02, 222 days later: Generalna Dyrekcja Dróg Krajowych i Autostrad Oddział we Wrocławiu, Wykonanie archeologicznych ratowniczych badań wykopaliskowych w pasie drogi ekspresowej S8 Wrocław (Magnice) – Kłodzko, odcinek II Ząbkowice Śląskie – Łagiewniki, zadanie 5 – od węzła Niemcza (bez węzła) do węzła Ząbkowice Śląskie Północ wraz z opracowaniami wyników badań. [ted:24-2026](https://ted.europa.eu/en/notice/-/detail/24-2026)
- **Saw** 2025-10-31: Ministerstvo vnútra Slovenskej republiky, UVO orders the buyer to remove the unlawful state; the procedure continues | challenged notice 639396-2025: Zabezpečenie nákupu, dodávky a distribúcie elektriny a plynu DNS (SVK 12293-6000/2025-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/15448?cHash=3aa89eb8790697720f5b94fc5b670ee0)  
  **Predicted** Control: if the national review body annuls only the award decision or orders the unlawful step redone (Poland, Slovakia, Hungary, Slovenia), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being public. Window closes 2026-06-28.  
  **Happened** 2026-02-16, 108 days later: Ministerstvo vnútra Slovenskej republiky, Zabezpečenie nákupu, dodávky a distribúcie plynu DNS. [ted:109890-2026](https://ted.europa.eu/en/notice/-/detail/109890-2026)
- **Saw** 2026-01-20: Generalna Dyrekcja Dróg Krajowych i Autostrad, KIO orders the selection annulled and the bids re-evaluated | challenged notice 381128-2025: Bieżące utrzymanie w zakresie naprawy i konserwacji oświetlenia drogowego dróg krajowych administrowanych przez GDDKiA Oddział w Szczecinie –  z podziałem na 4 części (POL KIO 4564/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/31846)  
  **Predicted** Control: if the national review body annuls only the award decision or orders the unlawful step redone (Poland, Slovakia, Hungary, Slovenia), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being public. Window closes 2026-09-17.  
  **Happened** 2026-02-26, 37 days later: Generalna Dyrekcja Dróg Krajowych i Autostrad, Wykonanie prac związanych z utrzymaniem, konserwacją i remontami sygnalizacji świetlnych oraz wykonanie prac interwencyjnych związanych z remontami i konserwacją oświetlenia w ciągu dróg krajowych administrowanych przez GDDKiA Oddział w Bydgoszczy w latach 2026-2029 z podziałem na części: Część 1 – Rejon w Toruniu, Część 2 – Rejon we Włocławku. [ted:137239-2026](https://ted.europa.eu/en/notice/-/detail/137239-2026)

Signals with no tender (false alarms): 2021-09-07 Slovensko narodno gledališče Maribor (SVN 018-129/2021); 2024-09-06 OBČINA ORMOŽ (SVN 018-095/2024); 2025-06-04 Muzeum Historyczne Miasta Krakowa (POL KIO 1171/25).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824615-2026](https://ted.europa.eu/en/notice/-/detail/824615-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
