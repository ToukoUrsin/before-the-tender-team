# PARTIAL: Poland, September 2024 flood: a buyer publishes an award without a call that names the flood; a competitive tender naming the flood follows from the same buyer

**Idea.** The emergency purchase is the buyer itself telling the market it was hit; the competitive reconstruction tender comes months later.
**Rule.** If a buyer publishes a result notice of an award without a call that names the flood, expect a contract notice from the same buyer that names the flood within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Biuletyn Zamówień Publicznych: result notices of procedures without a call (wolna ręka, negotiation without notice) whose title, description or justification names the flood

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 0.86 (95% interval 0.61 to 1.21) over a baseline of 61%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 60 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 26 of 50 (95% interval 39% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 52%; n=42) |
| Baseline 2: matched organisations without the signal | 61% (55 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 7.27 (95% interval 2.39 to 22.08) |
| Lift over matched organisations | 0.86 (95% interval 0.61 to 1.21) |
| Lead time (signal to tender) | median 169.0 days; middle half 86.2 to 209.5; 85% at least 30 days ahead (n=26) |
| Real tenders in scope | 349; caught 157 (45%); missed 192 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 53 | 26% (14) | 14% (50 of 349) | 1.26 |
| balanced | 365 | 50 | 52% (26) | 45% (157 of 349) | 7.27 |
| wide | 730 | 29 | 59% (17) | 83% (291 of 349) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 39% to 65% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.27 (95% interval 2.39 to 22.08) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.86 (95% interval 0.61 to 1.21) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 169.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-12: before 46% (16 of 35), after 67% (10 of 15)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (7.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-12: before 46% (16 of 35), after 67% (10 of 15). Holds.

## Organisations
- 60 organisations in the signals, 60 found as buyers in the corpus (60 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-04: Dolnośląska Służba Dróg i Kolei we Wrocławiu, Result notice of an award without a call (zamówienia z wolnej ręki na podstawie: art. 305 pkt 1 ustawy w zw. z art. 214 ust. 1 pkt 5 ustawy) that names the flood: Usuwanie skutków powodzi - awaryjne zabezpieczenie w ciągu drogi wojewódzkiej nr 381 na odcinku od skrzyżowania w kierunku m. Dworki do s. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dce462-a041-e583-1a9f-3e0001b72d8d)  
  **Predicted** If a buyer publishes a result notice of an award without a call that names the flood, expect a contract notice from the same buyer that names the flood within 365 days. Window closes 2025-10-04.  
  **Happened** 2024-12-23, 80 days later: Dolnośląska Służba Dróg i Kolei we Wrocławiu, Usuwanie skutków powodzi - Remont drogi wojewódzkiej nr 367 w m. Kowary w km 19+400-22+800.. [bzp:2024/BZP 00670178/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd233d-d896-eedd-a8d2-3c0001c5650f)
- **Saw** 2024-10-04: Zarząd Dróg Wojewódzkich w Opolu z up. Województwa Opolskiego (Opole), Result notice of an award without a call (zamówienia z wolnej ręki na podstawie: art. 305 pkt 1 ustawy w zw. z art. 214 ust. 1 pkt 5 ustawy) that names the flood: Remont drogi wojewódzkiej DW 416 w m. Żywocice. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dce477-744c-420a-1a9f-3e0001b730e0)  
  **Predicted** If a buyer publishes a result notice of an award without a call that names the flood, expect a contract notice from the same buyer that names the flood within 365 days. Window closes 2025-10-04.  
  **Happened** 2024-10-23, 19 days later: Zarząd Dróg Wojewódzkich w Opolu z up. Województwa Opolskiego (Opole), Odmulenie po powodzi rowów w ciągu dróg wojewódzkich na terenie działania Zarządu Dróg Wojewódzkich w Opolu – w podziale na zadania. [bzp:2024/BZP 00560587/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dcf358-ef3d-a4de-985c-bb000133e3df)
- **Saw** 2024-10-28: Gmina Wołów, Result notice of an award without a call (zamówienia z wolnej ręki na podstawie: art. 305 pkt 1 ustawy w zw. z art. 214 ust. 1 pkt 5 ustawy) that names the flood: „Ochrona przeciwpowodziowa obiektu infrastruktury turystycznej- przystani pasażerskiej na rzece Odra w Lubiążu”. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dcf739-4800-2b47-985c-bb000134092c)  
  **Predicted** If a buyer publishes a result notice of an award without a call that names the flood, expect a contract notice from the same buyer that names the flood within 365 days. Window closes 2025-10-28.  
  **Happened** 2025-08-26, 302 days later: Gmina Wołów, PONOWNY MONTAŻ PONTONÓW BETONOWYCH W RAMACH ZADANIA PN.: OCHRONA I UDOSTĘPNIANIE CENNYCH PRZYRODNICZO TERENÓW RZEKI ODRY POPRZEZ BUDOWĘ NIEZBĘDNEJ INFRASTRUKTURY  TURYSTYCZNEJ.... [bzp:2025/BZP 00390990/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dde47a-0389-4352-e769-360001c7c735)
- **Saw** 2024-12-17: Izba Administracji Skarbowej w Opolu (Opole), Result notice of an award without a call (negocjacji bez ogłoszenia na podstawie: art. 301 ust. 1 pkt 3 ustawy) that names the flood: Usunięcie skutków powodzi w pomieszczeniach piwnic i na parterze w Urzędzie Skarbowym w Nysie oraz  w pomieszczeniach piwnic w Centrum Mandatowym w Nysie. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd1e88-4df5-de9a-a8d2-3c0001c52249)  
  **Predicted** If a buyer publishes a result notice of an award without a call that names the flood, expect a contract notice from the same buyer that names the flood within 365 days. Window closes 2025-12-17.  
  **Happened** 2025-07-10, 205 days later: Izba Administracji Skarbowej w Opolu (Opole), Przebudowa sali obsługi bezpośredniej i korytarza na parterze wraz z usunięciem skutków powodzi w pomieszczeniach piwnic i parteru budynku Urzędu Skarbowego w Nysie. [bzp:2025/BZP 00318878/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddbf98-48ee-d823-e769-360001c60f70)
- **Saw** 2024-12-19: Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Prudnik, Result notice of an award without a call (zamówienia z wolnej ręki na podstawie: art. 305 pkt 1 ustawy w zw. z art. 214 ust. 1 pkt 5 ustawy) that names the flood: Dostawa kruszywa naturalnego, łamanego w ramach usuwania szkód powstałych w skutek powodzi na terenie Nadleśnictwa Prudnik. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd201a-45fe-d1c4-a8d2-3c0001c5427c)  
  **Predicted** If a buyer publishes a result notice of an award without a call that names the flood, expect a contract notice from the same buyer that names the flood within 365 days. Window closes 2025-12-19.  
  **Happened** 2025-06-06, 169 days later: Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Prudnik, „Naprawa uszkodzonego po powodzi korpusu drogowego drogi leśnej nr 569/242 w leśnictwie Pokrzywna”. [bzp:2025/BZP 00266463/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dda4f8-1d0b-308b-e710-760001de94da)

Signals with no tender (false alarms): 2024-12-03 POWIAT KRAPKOWICKI (Krapkowice); 2025-01-17 Gmina Jawor; 2024-11-19 Zakład Wodociągów i Kanalizacji Sp. z o.o. (Stronie Śląskie).
Tenders with no signal (misses): [bzp:2026/BZP 00565569/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4c8b-99b2-418e-9ef4-5c0001e81075) 2026-11-27; [bzp:2026/BZP 00541470/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df43ed-90c7-2d43-c1c5-d5000194351b) 2026-11-16; [bzp:2026/BZP 00537513/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4170-8f89-4f8c-c1c5-d50001941ca0) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-01 to 2026-11-27; plus lab/corpus_extra/w4sa-disasters-pl-bzp-all.jsonl (102976 tenders). Thresholds: lab/bench.py, top of file.
