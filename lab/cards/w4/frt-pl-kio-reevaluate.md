# DEAD: Poland: KIO orders the award annulled and the bids re-evaluated (control group)

**Idea.** Control group: when the chamber only orders a new evaluation, the same procedure continues and no new call is needed.
**Rule.** Control: if KIO upholds an appeal and orders the selection annulled and the bids evaluated again, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Krajowa Izba Odwoławcza rulings, UZP search (orzeczenia.uzp.gov.pl)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.15, interval 0.92 to 1.43, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 750 in the file, 512 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 131 of 512 (95% interval 22% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 26%; n=512) |
| Baseline 2: matched organisations without the signal | 0.8% (794 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.15 (95% interval 0.92 to 1.43) |
| Lift over matched organisations | 29.22 (95% interval 11.51 to 74.18) |
| Lead time (signal to tender) | median 116.0 days; middle half 34.0 to 186.5; 76% at least 30 days ahead (n=131) |
| Real tenders in scope | 86661; caught 667 (0.8%); missed 85994 |
| Of those in Viran's dataset | 317 in scope, 13 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 633 | 14% (86) | 0.4% (356 of 86661) | 0.99 |
| balanced | 240 | 512 | 26% (131) | 0.8% (667 of 86661) | 1.15 |
| wide | 365 | 412 | 32% (131) | 1.0% (860 of 86661) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 512 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 22% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.92 to 1.43) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.22 (95% interval 11.51 to 74.18) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 750 of 750 dates are estimates; scored 5 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 116.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-31: before 25% (89 of 358), after 27% (42 of 154)

## Leakage
- Signals with any linked tender: 227. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 0.4%.
- Hits inside 7 days: 8 (6.1%). Signals dated by an archive copy or an estimate: 750. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-31: before 25% (89 of 358), after 27% (42 of 154). Holds.

## Organisations
- 668 organisations in the signals, 668 found as buyers in the corpus (148 exact name, 1 by name inside name, 0 by key words, 519 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-02: Województwo Warmińsko Mazurskie - Zarząd Dróg Wojewódzkich w Olsztynie., KIO orders the selection annulled and the bids re-evaluated | challenged notice 152297-2022: Pełnienie funkcji Inżyniera Kontraktu przy kontrakcie pn.:  „Rozbudowa dw nr 527 na odcinku Morąg – Łukta z podziałem nana etapy: etap I odcinek Morąg – Bramka, etap III odcinek Florczaki – Łukta”. (KIO 913/23). [source](https://orzeczenia.uzp.gov.pl/Home/Details/19428)  
  **Predicted** Control: if KIO upholds an appeal and orders the selection annulled and the bids evaluated again, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2024-01-28.  
  **Happened** 2024-01-08, 220 days later: Województwo  Warmińsko – Mazurskie – Zarząd Dróg Wojewódzkich, Wykonanie robót budowlanych dla zadania pn.„Rozbudowa drogi wojewódzkiej nr 527 na odcinku Morąg – Łukta: etap II odcinek Bramka - Florczaki”. [ted:10837-2024](https://ted.europa.eu/en/notice/-/detail/10837-2024)
- **Saw** 2024-11-23: 2. Regionalna Baza Logistyczna, KIO orders the selection annulled and the bids re-evaluated | challenged notice 311724-2024: DOSTAWA OGUMIENIA DO POJAZDÓW KOŁOWYCH (KIO 3255/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/20526)  
  **Predicted** Control: if KIO upholds an appeal and orders the selection annulled and the bids evaluated again, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2025-07-21.  
  **Happened** 2024-12-23, 30 days later: 2. Regionalna Baza Logistyczna, Dostawa ogumienia do pojazdów kołowych. [ted:790371-2024](https://ted.europa.eu/en/notice/-/detail/790371-2024)
- **Saw** 2025-05-16: PKP Polskie Linie Kolejowe S.A., KIO orders the selection annulled and the bids re-evaluated | challenged notice 592784-2024: Wykonanie robót budowlanych w ramach zadania pn. „Rozbudowa infrastruktury kolejowej linii kolejowej nr 406 oraz budowa węzła/bocznicy kolejowego  „Port Police” wraz z niezbędną infrastrukturą techniczną w r (KIO 746/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/25768)  
  **Predicted** Control: if KIO upholds an appeal and orders the selection annulled and the bids evaluated again, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2026-01-11.  
  **Happened** 2025-05-28, 12 days later: PKP POLSKIE LINIE KOLEJOWE S. A., Zarządzanie i sprawowanie nadzoru nad realizacją zadania pn.: „Wykonanie robót bud. w ramach zadania pn. „Rozbudowa infrastruktury kolejowej linii kol. nr 406 oraz budowa węzła/bocznicy kolejowej „Port Police” wraz z niezbędną infrastr. techn. w ramach budowy linii kol. nr 437 do Portu Morskiego Police realizowanego w ramach proj. pn. „Utworzenie kolejowego dostępu do Portu Morskiego w Policach"".. [ted:343362-2025](https://ted.europa.eu/en/notice/-/detail/343362-2025)
- **Saw** 2026-02-19: Komenda Stołeczna Policji, KIO orders the selection annulled and the bids re-evaluated | challenged notice 447203-2025: Dostawy przełączników sieciowych (KIO 4548/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/32266)  
  **Predicted** Control: if KIO upholds an appeal and orders the selection annulled and the bids evaluated again, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2026-10-17.  
  **Happened** 2026-08-24, 186 days later: Komenda Stołeczna Policji, Dostawy przełączników sieciowych. [ted:581648-2026](https://ted.europa.eu/en/notice/-/detail/581648-2026)
- **Saw** 2026-03-16: Miejskie Biuro Finansów Oświaty m. st. Warszawy, KIO orders the selection annulled and the bids re-evaluated | challenged notice 506033-2025: Dostawa komputerów wraz z oprogramowaniem w podziale na części dla placówek obsługiwanych przez Miejskie Biuro Finansów Oświaty m. st. Warszawy (KIO 5622/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/32741)  
  **Predicted** Control: if KIO upholds an appeal and orders the selection annulled and the bids evaluated again, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2026-11-11.  
  **Happened** 2026-07-10, 116 days later: Miejskie Biuro Finansów Oświaty m.st. Warszawy, Dostawa sprzętu komputerowego wraz z oprogramowaniem dla Miejskiego Biura Finansów Oświaty m.st. Warszawy, z podziałem na dwie części. [ted:479157-2026](https://ted.europa.eu/en/notice/-/detail/479157-2026)

Signals with no tender (false alarms): 2023-03-16 Miejski Zarząd Dróg i Komunikacji (KIO 92/23); 2025-01-25 Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP (KIO 4291/24); 2025-07-27 Generalna Dyrekcja Dróg Krajowych i Autostrad (KIO 1877/25).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
