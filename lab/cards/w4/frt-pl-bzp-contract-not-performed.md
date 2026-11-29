# DEAD: Poland: BZP contract performance notice says the contract was not performed or was ended early

**Idea.** Every Polish below-threshold contract ends with a public performance notice; when it says the contract was dissolved, withdrawn from or terminated, the buyer still needs the thing and calls a new tender.
**Rule.** If a BZP contract performance notice says the contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Biuletyn Zamówień Publicznych, ogłoszenie o wykonaniu umowy (open API ezamowienia.gov.pl/mo-board/api/v1/notice, NoticeType=ContractPerformingNotice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.07, interval 0.89 to 1.30, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 323 in the file, 322 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 139 of 322 (95% interval 38% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 44%; n=296) |
| Baseline 2: matched organisations without the signal | 1.9% (667 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.07 (95% interval 0.89 to 1.30) |
| Lift over matched organisations | 20.82 (95% interval 9.74 to 44.51) |
| Lead time (signal to tender) | median 65.0 days; middle half 27.5 to 106.5; 73% at least 30 days ahead (n=139) |
| Real tenders in scope | 21607; caught 361 (1.7%); missed 21246 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 322 | 28% (90) | 0.9% (191 of 21607) | 1.01 |
| balanced | 180 | 322 | 43% (139) | 1.7% (361 of 21607) | 1.07 |
| wide | 365 | 322 | 60% (192) | 3.3% (719 of 21607) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 322 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 38% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.07 (95% interval 0.89 to 1.30) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.82 (95% interval 9.74 to 44.51) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 65.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-23: before 43% (100 of 230), after 42% (39 of 92)

## Leakage
- Signals with any linked tender: 196. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (7.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-23: before 43% (100 of 230), after 42% (39 of 92). Holds.

## Organisations
- 239 organisations in the signals, 238 found as buyers in the corpus (97 exact name, 0 by name inside name, 0 by key words, 141 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-02: Gmina Sosnowiec- miasto posiadające prawa powiatu, not performed: notice: Usługa ochrony przestrzeni miejskiej. (2025/BZP 00002381/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2b24-3362-3984-aa0d-d80001d3b8fe)  
  **Predicted** If a BZP contract performance notice says the contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-01.  
  **Happened** 2025-04-17, 105 days later: Gmina Sosnowiec- miasto posiadające prawa powiatu, Patrolowanie przestrzeni miejskiej w Centrum Sosnowca. [bzp:2025/BZP 00196626/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7da1-feab-edf7-eaaa-350001a378ea)
- **Saw** 2025-01-02: Województwo Dolnosląskie Dolnosląski Osrodek Polityki Społecznej, not performed: Usługa w zakresie przygotowania i przeprowadzenia 14 szkoleń specjalistyczncyh 2-dniowych w 2024 r. w podziale na 6 zadań. (2025/BZP 00000259/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2afe-dc0b-4e14-aa0d-d80001d3af53)  
  **Predicted** If a BZP contract performance notice says the contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-01.  
  **Happened** 2025-01-14, 12 days later: Województwo Dolnośląskie Dolnośląski Ośrodek Polityki Społecznej, Świadczenie usługi trenerskiej podczas szkoleń jednodniowych wraz z przygotowaniem materiałów edukacyjnych w podziale na 16 zadań dla uczestników projektu „Koordynacja działań w zakresie polityki społecznej w województwie dolnośląskim”. [ted:23086-2025](https://ted.europa.eu/en/notice/-/detail/23086-2025)
- **Saw** 2025-01-08: CENTRUM MEDYCZNEGO KSZTAŁCENIA PODYPLOMOWEGO, not performed: CP-24-97/2024/UE Kompleksowa usługa edukacyjna polegająca na organizacji kursów dla lekarzy uczestniczących w procesie kształcenia specjalizacyjnego, realizowana na potrzeby projektu cz. 241 (2025/BZP 00013559/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2fce-8ea6-06c4-aa0d-d80001d3f2de)  
  **Predicted** If a BZP contract performance notice says the contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-07.  
  **Happened** 2025-03-14, 65 days later: Centrum Medycznego Kształcenia Podyplomowego, Kompleksowa usługa edukacyjna polegająca na realizacji kursów specjalizacyjnych dla lekarzy uczestniczących w procesie kształcenia specjalizacyjnego. [ted:166791-2025](https://ted.europa.eu/en/notice/-/detail/166791-2025)
- **Saw** 2025-01-24: Nadleśnictwo Woziwoda, performed in part, ended early: dissolved: Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Woziwoda w roku 2024 (2025/BZP 00062720/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd3c6f-e498-4a19-8f1b-b600017b6414)  
  **Predicted** If a BZP contract performance notice says the contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-23.  
  **Happened** 2025-06-17, 144 days later: Nadleśnictwo Woziwoda, Dostawa samochodu osobowego dla Nadleśnictwa Woziwoda. [bzp:2025/BZP 00282682/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddad8d-21bf-1b11-e710-760001def7e6)
- **Saw** 2025-01-31: KASA ROLNICZEGO UBEZPIECZENIA SPOŁECZNEGO, not performed: dissolved: Usługa kompleksowego utrzymania czystości w jednostkach organizacyjnych Oddziału Regionalnego KRUS w Łodzi (2025/BZP 00080718/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd41cb-37fe-cce9-8f1b-b600017bc0d1)  
  **Predicted** If a BZP contract performance notice says the contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-30.  
  **Happened** 2025-02-27, 27 days later: Kasa Rolniczego Ubezpieczenia Społecznego Oddział Regionalny w Białymstoku, Usługa kompleksowego sprzątania i utrzymania w czystości pomieszczeń, terenów zewnętrznych oraz pielęgnacji terenów zielonych Oddziału Regionalnego KRUS w Białymstoku i 13 placówek terenowych KRUS.. [ted:131745-2025](https://ted.europa.eu/en/notice/-/detail/131745-2025)

Signals with no tender (false alarms): 2025-01-02 GMINA SULMIERZYCE (2025/BZP 00000258/01); 2025-01-13 Gmina Wadowice - Urząd Miejski w Wadowicach (2025/BZP 00027398/01); 2025-01-23 UNIWERSYTECKI SZPITAL KLINICZNY W BIAŁYMSTOKU (2025/BZP 00058683/01).
Tenders with no signal (misses): [ted:137991-2026](https://ted.europa.eu/en/notice/-/detail/137991-2026) 2026-02-27; [ted:138028-2026](https://ted.europa.eu/en/notice/-/detail/138028-2026) 2026-02-27; [ted:138032-2026](https://ted.europa.eu/en/notice/-/detail/138032-2026) 2026-02-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-02-27; plus lab/corpus_extra/w4frt-pl-bzp-contract-notices.jsonl (14953 tenders). Thresholds: lab/bench.py, top of file.
