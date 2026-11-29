# PROVEN: Poland: hospital on a KPO health ranking list -> its own medical-supplies tender naming KPO and the list's field (cardiology, oncology, long-term care)

**Idea.** Narrower text test than the plain KPO rule: the notice must name the recovery plan and the field of the list the hospital is on, so a tender for another KPO project of the same hospital does not count.
**Rule.** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED with a medical CPV (33) whose text names KPO and the field of that list (kardiolog-, onkolog-/nowotwor-, długoterminow-/geriatr-/opiekuńczo-) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): ranking lists of the National Recovery Plan (KPO) health calls, PDF attachments

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 570 in the file, 494 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 143 of 494 (95% interval 25% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 29%; n=494) |
| Baseline 2: matched organisations without the signal | 5.9% (343 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 287.00 (95% interval 17.91 to 4597.97) |
| Lift over matched organisations | 4.80 (95% interval 3.30 to 6.97) |
| Lead time (signal to tender) | median 107.0 days; middle half 80.0 to 140.0; 91% at least 30 days ahead (n=143) |
| Real tenders in scope | 20551; caught 809 (3.9%); missed 19742 |
| Of those in Viran's dataset | 152 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 501 | 24% (122) | 2.5% (518 of 20551) | 20.37 |
| balanced | 365 | 494 | 29% (143) | 3.9% (809 of 20551) | 287.00 |
| wide | 540 | 175 | 29% (50) | 4.4% (911 of 20551) | 101.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 494 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 25% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 287.00 (95% interval 17.91 to 4597.97) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.80 (95% interval 3.30 to 6.97) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 107.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-01: before 26% (46 of 175), after 30% (97 of 319)

## Leakage
- Signals with any linked tender: 148. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-01: before 26% (46 of 175), after 30% (97 of 319). Holds.

## Organisations
- 432 organisations in the signals, 375 found as buyers in the corpus (239 exact name, 133 by name inside name, 3 by key words, 0 by national id); 57 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-28: Sam. Publiczny Zakład Opieki Zdrowotnej w Bielsku Podlaskim, KPO-LTC, county: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej w Bielsku Podlaskim, project 'Poprawa jakości i dostępności do świadczeń opieki długoterminowej Zakładu Opiekuńczo- Leczniczego SPZOZ w Bielsku Podlaskim' marked as supported. [source](https://www.gov.pl/attachment/61862a35-f875-4e61-8918-a3b823976096)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED with a medical CPV (33) whose text names KPO and the field of that list (kardiolog-, onkolog-/nowotwor-, długoterminow-/geriatr-/opiekuńczo-) within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-11-03, 248 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Bielsku Podlaskim, Dostawa aparatów USG i RTG. [ted:726044-2025](https://ted.europa.eu/en/notice/-/detail/726044-2025)
- **Saw** 2025-11-07: Wojewódzki Szpital Podkarpacki im. Jana Pawła II w Krośnie, KPO-CARD, KSK II: applicant Wojewódzki Szpital Podkarpacki im. Jana Pawła II w Krośnie, project 'Rozwój i wzmocnienie potencjału infrastruktury Wojewódzkiego Szpitala Podkarpackiego im. Jana Pawła II w Krośnie na rzecz poprawy standardów opieki kardiologicz' marked as supported. [source](https://www.gov.pl/attachment/ed00d224-7ed9-46ba-a667-85e5831f39f5)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED with a medical CPV (33) whose text names KPO and the field of that list (kardiolog-, onkolog-/nowotwor-, długoterminow-/geriatr-/opiekuńczo-) within 365 days. Window closes 2026-11-07.  
  **Happened** 2025-12-15, 38 days later: Wojewódzki Szpital Podkarpacki im. Jana Pawła II w Krośnie, Zakup sprzętu medycznego I w ramach projektu „Rozwój i wzmocnienie potencjału infrastruktury Wojewódzkiego Szpitala Podkarpackiego im. Jana Pawła II w Krośnie na rzecz poprawy standardów opieki kardiologicznej” w ramach Krajowego Planu Odbudowy i Zwiększenia Odporności.. [ted:830396-2025](https://ted.europa.eu/en/notice/-/detail/830396-2025)
- **Saw** 2025-11-12: Zes. Opieki Zdrowotnej w Ropczycach, KPO-CARD, KSK I: applicant Zespół Opieki Zdrowotnej w Ropczycach, project 'Rozwój opieki kardiologicznej poprzez modernizację infrastruktury Zespołu Opieki Zdrowotnej w Ropczycach' marked as supported. [source](https://www.gov.pl/attachment/0633b0e1-7c92-4925-9184-43b1e9b9cf0f)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED with a medical CPV (33) whose text names KPO and the field of that list (kardiolog-, onkolog-/nowotwor-, długoterminow-/geriatr-/opiekuńczo-) within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-02-27, 107 days later: Zespół Opieki Zdrowotnej w Ropczycach, „Rozwój opieki kardiologicznej poprzez modernizację infrastruktury Zespołu Opieki Zdrowotnej w Ropczycach” – 6 części. [ted:140466-2026](https://ted.europa.eu/en/notice/-/detail/140466-2026)
- **Saw** 2025-11-12: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. ks. B. Markiewicza, KPO-CARD, KSK I: applicant Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. ks. B. Markiewicza, project 'Doposażenie Oddziału Kardiologii z Pododdziałem Kardioonkologii i Pracownią Elektroterapii Szpitala Specjalistycznego w Brzozowie Podkarpackiego Ośrodka Onkolog' marked as. [source](https://www.gov.pl/attachment/0633b0e1-7c92-4925-9184-43b1e9b9cf0f)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED with a medical CPV (33) whose text names KPO and the field of that list (kardiolog-, onkolog-/nowotwor-, długoterminow-/geriatr-/opiekuńczo-) within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-01-30, 79 days later: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im.Ks. B.Markiewicza, „Doposażenie Oddziału Kardiologii z Pododdziałem Kardioonkologii i Pracownią Elektroterapii Szpitala Specjalistycznego w Brzozowie Podkarpackiego Ośrodka Onkologicznego” realizowanego w ramach Krajowego Planu Odbudowy i Zwiększania Odporności. [ted:71027-2026](https://ted.europa.eu/en/notice/-/detail/71027-2026)
- **Saw** 2025-11-12: Sam. Publiczny Zespół Zakładów Opieki Zdrowotnej w Pruszkowie, KPO-CARD, KSK I: applicant Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej w Pruszkowie, project 'Poprawa dostępu do wysokiej jakości opieki kardiologicznej w Samodzielnym Publicznym Zespole Zakładów Opieki Zdrowotnej w Pruszkowie' marked as supported. [source](https://www.gov.pl/attachment/0633b0e1-7c92-4925-9184-43b1e9b9cf0f)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED with a medical CPV (33) whose text names KPO and the field of that list (kardiolog-, onkolog-/nowotwor-, długoterminow-/geriatr-/opiekuńczo-) within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-04-01, 140 days later: Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej w Pruszkowie, Zakup wyposażenia w ramach realizacji przedsięwzięcia pn. „Poprawa dostępu do wysokiej jakości opieki kardiologicznej w Samodzielnym Publicznym Zespole Zakładów Opieki Zdrowotnej w Pruszkowie”. [ted:224582-2026](https://ted.europa.eu/en/notice/-/detail/224582-2026)

Signals with no tender (false alarms): 2025-02-28 Sam. Publiczny Zakład Opieki Zdrowotnej w Międzyrzecu Podlaskim; 2025-03-10 Białostockie Centrum Onkologii im. M. Skłodowskiej - Curie w Bialymstoku; 2025-11-12 SZPITAL POWIATOWY IM. TADEUSZA MALIŃSKIEGO W ŚREMIE SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ.
Tenders with no signal (misses): [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:824812-2026](https://ted.europa.eu/en/notice/-/detail/824812-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
