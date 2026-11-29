# DEAD: Poland: BZP contract performance notice says in section 5.1 that the contract was NOT performed

**Idea.** The narrow reading of the Polish performance notice: only notices whose section 5.1 says the contract was not performed at all (not the ones performed in part and then ended).
**Rule.** If a BZP contract performance notice says in section 5.1 that the contract was not performed, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Biuletyn Zamówień Publicznych, ogłoszenie o wykonaniu umowy (open API ezamowienia.gov.pl/mo-board/api/v1/notice, NoticeType=ContractPerformingNotice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.11, interval 0.90 to 1.38, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 264 in the file, 263 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 117 of 263 (95% interval 39% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 43%; n=240) |
| Baseline 2: matched organisations without the signal | 2.4% (606 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.11 (95% interval 0.90 to 1.38) |
| Lift over matched organisations | 17.03 (95% interval 8.06 to 36.00) |
| Lead time (signal to tender) | median 65.0 days; middle half 27.0 to 105.0; 71% at least 30 days ahead (n=117) |
| Real tenders in scope | 18429; caught 319 (1.7%); missed 18110 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 263 | 29% (75) | 0.9% (168 of 18429) | 0.96 |
| balanced | 180 | 263 | 44% (117) | 1.7% (319 of 18429) | 1.11 |
| wide | 365 | 263 | 62% (162) | 3.5% (638 of 18429) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 263 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 39% to 51% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 0.90 to 1.38) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.03 (95% interval 8.06 to 36.00) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 65.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-23: before 43% (85 of 196), after 48% (32 of 67)

## Leakage
- Signals with any linked tender: 166. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (6.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-23: before 43% (85 of 196), after 48% (32 of 67). Holds.

## Organisations
- 197 organisations in the signals, 196 found as buyers in the corpus (76 exact name, 0 by name inside name, 0 by key words, 120 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-02: Gmina Sosnowiec- miasto posiadające prawa powiatu, not performed: notice: Usługa ochrony przestrzeni miejskiej. (2025/BZP 00002381/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2b24-3362-3984-aa0d-d80001d3b8fe)  
  **Predicted** If a BZP contract performance notice says in section 5.1 that the contract was not performed, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-01.  
  **Happened** 2025-04-17, 105 days later: Gmina Sosnowiec- miasto posiadające prawa powiatu, Patrolowanie przestrzeni miejskiej w Centrum Sosnowca. [bzp:2025/BZP 00196626/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7da1-feab-edf7-eaaa-350001a378ea)
- **Saw** 2025-01-02: Województwo Dolnosląskie Dolnosląski Osrodek Polityki Społecznej, not performed: Usługa w zakresie przygotowania i przeprowadzenia 14 szkoleń specjalistyczncyh 2-dniowych w 2024 r. w podziale na 6 zadań. (2025/BZP 00000259/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2afe-dc0b-4e14-aa0d-d80001d3af53)  
  **Predicted** If a BZP contract performance notice says in section 5.1 that the contract was not performed, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-01.  
  **Happened** 2025-01-14, 12 days later: Województwo Dolnośląskie Dolnośląski Ośrodek Polityki Społecznej, Świadczenie usługi trenerskiej podczas szkoleń jednodniowych wraz z przygotowaniem materiałów edukacyjnych w podziale na 16 zadań dla uczestników projektu „Koordynacja działań w zakresie polityki społecznej w województwie dolnośląskim”. [ted:23086-2025](https://ted.europa.eu/en/notice/-/detail/23086-2025)
- **Saw** 2025-01-08: CENTRUM MEDYCZNEGO KSZTAŁCENIA PODYPLOMOWEGO, not performed: CP-24-97/2024/UE Kompleksowa usługa edukacyjna polegająca na organizacji kursów dla lekarzy uczestniczących w procesie kształcenia specjalizacyjnego, realizowana na potrzeby projektu cz. 241 (2025/BZP 00013559/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2fce-8ea6-06c4-aa0d-d80001d3f2de)  
  **Predicted** If a BZP contract performance notice says in section 5.1 that the contract was not performed, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-07.  
  **Happened** 2025-03-14, 65 days later: Centrum Medycznego Kształcenia Podyplomowego, Kompleksowa usługa edukacyjna polegająca na realizacji kursów specjalizacyjnych dla lekarzy uczestniczących w procesie kształcenia specjalizacyjnego. [ted:166791-2025](https://ted.europa.eu/en/notice/-/detail/166791-2025)
- **Saw** 2025-01-13: Miejski Żłobek Nr 1 "Króla Maciusia" w Pruszczu Gdańskim, not performed: Sukcesywna dostawa artykułów spożywczych na potrzeby wyżywienia dzieci Miejskiego Żłobka Nr 1 „Króla Maciusia” w Pruszczu Gdańskim (2025/BZP 00028263/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd33d6-3e93-1d1c-aa0d-d80001d43c96)  
  **Predicted** If a BZP contract performance notice says in section 5.1 that the contract was not performed, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-12.  
  **Happened** 2025-05-28, 135 days later: Miejski Żłobek Nr 1 "Króla Maciusia" w Pruszczu Gdańskim, Sukcesywna dostawa artykułów spożywczych na potrzeby wyżywienia dzieci Miejskiego Żłobka Nr 1 „Króla Maciusia” w Pruszczu Gdańskim. [bzp:2025/BZP 00251728/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd9dcd-086b-9960-eaaa-350001a4d1d5)
- **Saw** 2025-01-17: Komenda Wojewódzka Policji w Katowicach, not performed: notice: „Zakup i dostawa  odzieży roboczej dla pracowników garnizonu śląskiej  Policji ” (2025/BZP 00044627/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd36f0-e6ca-3afa-8f1b-b600017b057f)  
  **Predicted** If a BZP contract performance notice says in section 5.1 that the contract was not performed, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-16.  
  **Happened** 2025-02-13, 27 days later: Komenda Wojewódzka Policji w Katowicach, Zakup wraz z dostawą dodatkowych elementów wyposażenia oraz umundurowania dla funkcjonariuszy garnizonu śląskiej Policji. [bzp:2025/BZP 00102345/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4c08-992b-29f1-8f1b-b600017c3e3f)

Signals with no tender (false alarms): 2025-01-02 GMINA SULMIERZYCE (2025/BZP 00000258/01); 2025-01-13 Gmina Kielce - Miejski Zarząd Dróg w Kielcach (2025/BZP 00026670/01); 2025-01-22 Sąd Apelacyjny w Rzeszowie (2025/BZP 00055416/01).
Tenders with no signal (misses): [ted:137991-2026](https://ted.europa.eu/en/notice/-/detail/137991-2026) 2026-02-27; [ted:138028-2026](https://ted.europa.eu/en/notice/-/detail/138028-2026) 2026-02-27; [ted:138032-2026](https://ted.europa.eu/en/notice/-/detail/138032-2026) 2026-02-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-02-27; plus lab/corpus_extra/w4frt-pl-bzp-contract-notices.jsonl (14953 tenders). Thresholds: lab/bench.py, top of file.
