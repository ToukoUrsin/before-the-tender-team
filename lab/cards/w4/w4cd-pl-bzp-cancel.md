# PARTIAL: Poland, national bulletin: the whole procedure was cancelled, the same object comes back

**Idea.** A Polish buyer cancels a below-threshold tender in the national bulletin; the need stays, so the same buyer publishes the same object again.
**Rule.** If a BZP result notice says the whole procedure was cancelled, expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BZP result notices (Ogloszenie o wyniku postepowania), open API

**Verdict: PARTIAL.** fails: lead time (median 11.0 days (need 30))

| | |
|---|---|
| Signals | 29540 in the file, 29531 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 15172 of 29531 (95% interval 51% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 52%; n=19793) |
| Baseline 2: matched organisations without the signal | 0.5% (696 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 2.73 (95% interval 2.65 to 2.82) |
| Lift over matched organisations | 101.22 (95% interval 86.25 to 118.79) |
| Lead time (signal to tender) | median 11.0 days; middle half 4.0 to 32.0; 26% at least 30 days ahead (n=15172) |
| Real tenders in scope | 337274; caught 19587 (5.8%); missed 317687 |
| Of those in Viran's dataset | 644 in scope, 9 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 29531 | 47% (13902) | 4.9% (16390 of 337274) | 4.01 |
| balanced | 180 | 29531 | 51% (15172) | 5.8% (19587 of 337274) | 2.73 |
| wide | 365 | 20326 | 59% (11975) | 7.3% (24501 of 337274) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 29531 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 51% to 52% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.73 (95% interval 2.65 to 2.82) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 101.22 (95% interval 86.25 to 118.79) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 11.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-02: before 53% (10940 of 20753), after 48% (4232 of 8778)

## Leakage
- Signals with any linked tender: 16968. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 5540 (36%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-12-02: before 53% (10940 of 20753), after 48% (4232 of 8778). Holds.

## Organisations
- 7104 organisations in the signals, 7095 found as buyers in the corpus (3781 exact name, 8 by name inside name, 0 by key words, 3306 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-30: Dom Pracy Twórczej w Radziejowicach, Result notice, whole procedure cancelled (255/1): Remont wszystkich gzymsów wieńczących budynki pałacu, łącznika i zamku oraz remont lukarn i balkonów w budynku pałacu. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddb7ee-f93c-04a5-e769-360001c5a117)  
  **Predicted** If a BZP result notice says the whole procedure was cancelled, expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-12-27.  
  **Happened** 2025-07-04, 4 days later: Dom Pracy Twórczej w Radziejowicach, Remont wszystkich gzymsów wieńczących budynki pałacu, łącznika i zamku oraz remont lukarn i balkonów w budynku pałacu. [bzp:2025/BZP_00310511/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddbb06-97a7-3d42-e769-360001c5db46)
- **Saw** 2025-08-01: Komenda Wojewódzka Policji w Łodzi, Result notice, whole procedure cancelled (255/1): Aktualizacja oprogramowania specjalistycznego dla jednostek zaopatrywanych przez KWP w Łodzi. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddd0c1-3c6f-619c-e769-360001c6f340)  
  **Predicted** If a BZP result notice says the whole procedure was cancelled, expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-01-28.  
  **Happened** 2025-09-02, 32 days later: Komenda Wojewódzka Policji w Łodzi, Aktualizacja oprogramowania specjalistycznego dla jednostek zaopatrywanych przez KWP w Łodzi. [bzp:2025/BZP_00402222/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddea0f-bfad-6b19-ac53-c40001fae3ed)
- **Saw** 2025-08-25: POMORSKI URZĄD WOJEWÓDZKI W GDAŃSKU, Result notice, whole procedure cancelled (255/1): Dostawa agregatów prądotwórczych wraz z przeprowadzeniem szkolenia dla osób wyznaczonych przez Zamawiającego z obsługi i eksploatacji agregatów z podziałem na części.. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dde3d4-b030-c988-e769-360001c7c00e)  
  **Predicted** If a BZP result notice says the whole procedure was cancelled, expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-02-21.  
  **Happened** 2025-08-26, 1 days later: POMORSKI URZĄD WOJEWÓDZKI W GDAŃSKU, Dostawa agregatów prądotwórczych wraz z przeprowadzeniem szkolenia dla osób wyznaczonych przez Zamawiającego z obsługi i eksploatacji agregatów z podziałem na części.. [bzp:2025/BZP_00392346/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dde4a5-fea5-217c-e769-360001c7ce43)
- **Saw** 2025-12-12: Gmina Nowa Dęba, Result notice, whole procedure cancelled (255/6): Wyżywienie dzieci w szkołach podstawowych na terenie Miasta i Gminy
Nowa Dęba w okresie od 07.01.2026r. do 26.06.2026r. i od 01.09.2026r. do 21.12.2026r.. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de3953-8a0a-3274-d6d3-f50001ce9ce1)  
  **Predicted** If a BZP result notice says the whole procedure was cancelled, expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-06-10.  
  **Happened** 2025-12-23, 11 days later: Gmina Nowa Dęba, Wyżywienie dzieci w szkołach podstawowych na terenie Miasta i Gminy
Nowa Dęba w okresie od 07.01.2026r. do 26.06.2026r. i od 01.09.2026r. do 21.12.2026r.. [bzp:2025/BZP_00618377/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de41fe-5dbe-8966-d6d3-f50001626b9a)
- **Saw** 2025-12-22: PODLASKI FUNDUSZ EKOSYSTEM DOLINA ROLNICZA 4.0 SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, Result notice, whole procedure cancelled (255/1): Usługa wynajmu długoterminowego 2 fabrycznie nowych samochodów osobowych. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de413c-d51c-e2f3-d6d3-f500016259a4)  
  **Predicted** If a BZP result notice says the whole procedure was cancelled, expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-06-20.  
  **Happened** 2026-03-12, 80 days later: PODLASKI FUNDUSZ EKOSYSTEM DOLINA ROLNICZA 4.0 SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, „Usługa wynajmu długoterminowego lub leasingu operacyjnego w formule Full Service Leasing 2 fabrycznie nowych samochodów osobowych”. [bzp:2026/BZP_00152864/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de803a-39a3-e4ab-056e-e50001ac7e94)

Signals with no tender (false alarms): 2025-05-13 WOJEWÓDZKI SZPITAL SPECJALISTYCZNY im. Stefana Kardynała Wyszyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej; 2025-06-17 Gmina Banie; 2025-12-22 GMINA MAGNUSZEW.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
