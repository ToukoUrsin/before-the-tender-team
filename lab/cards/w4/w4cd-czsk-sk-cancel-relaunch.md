# PARTIAL: Slovakia: a result notice in the ÚVO bulletin says no winner was chosen, and the same object comes back as a new call

**Idea.** A Slovak buyer whose tender ends without a winner still has the need, so it publishes a new call for the same object, usually within weeks.
**Rule.** If a Slovak buyer publishes a result notice saying no winner was chosen and the procedure is closed, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Vestník verejného obstarávania (ÚVO bulletin), result notices above and below the EU threshold; field 'Informácia, či bol vybratý víťaz: Nebol vybratý žiadny víťaz a súťaž je ukončená'

**Verdict: PARTIAL.** fails: lead time (median 18.0 days (need 30))

| | |
|---|---|
| Signals | 718 in the file, 718 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 311 of 718 (95% interval 40% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 43%; n=718) |
| Baseline 2: matched organisations without the signal | 1.0% (246 control organisations) |
| Same organisations, same length of time just before the signal | 84% |
| Lift over random days | 2.04 (95% interval 1.73 to 2.40) |
| Lift over matched organisations | 41.53 (95% interval 20.28 to 85.06) |
| Lead time (signal to tender) | median 18.0 days; middle half 5.0 to 43.0; 36% at least 30 days ahead (n=311) |
| Real tenders in scope | 11268; caught 747 (6.6%); missed 10521 |
| Of those in Viran's dataset | 144 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 718 | 39% (279) | 4.9% (549 of 11268) | 2.94 |
| balanced | 180 | 718 | 43% (311) | 6.6% (747 of 11268) | 2.04 |
| wide | 365 | 718 | 50% (360) | 8.6% (966 of 11268) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 718 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 40% to 47% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.04 (95% interval 1.73 to 2.40) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.53 (95% interval 20.28 to 85.06) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-19: before 43% (220 of 506), after 43% (91 of 212)

## Leakage
- Signals with any linked tender: 372. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 89 (29%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-19: before 43% (220 of 506), after 43% (91 of 212). Holds.

## Organisations
- 318 organisations in the signals, 318 found as buyers in the corpus (108 exact name, 0 by name inside name, 0 by key words, 210 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-30: Nitriansky samosprávny kraj, Result notice 7407 - VSP: no winner chosen, procedure closed (whole notice). Most ev.č. 1579-011 cez miestny potok - Uhliská (1348911). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1348911)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen and the procedure is closed, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2025-10-27.  
  **Happened** 2025-05-02, 2 days later: Nitriansky samosprávny kraj, Most ev.č. 1579-011 cez miestny potok - Uhliská. [ted:281681-2025](https://ted.europa.eu/en/notice/-/detail/281681-2025)
- **Saw** 2025-05-21: Obec Nitrianska Blatnica, Result notice 8441 - IPP: no winner chosen, procedure closed (whole notice). Vodozádržné opatrenia v obci Nitrianska Blatnica (1352051). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1352051)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen and the procedure is closed, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2025-11-17.  
  **Happened** 2025-05-26, 5 days later: Obec Nitrianska Blatnica, Vodozádržné opatrenia v obci Nitrianska Blatnica. [uvo:1352228](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1352228)
- **Saw** 2025-06-19: Univerzita Komenského v Bratislave, Result notice 10013 - VST: no winner chosen, procedure closed (whole notice). Automatizovaný systém elektronickej správy registratúry a obehu dokumentov pre Univerzitu Komenského v Bratislave (1355872). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1355872)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen and the procedure is closed, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2025-12-16.  
  **Happened** 2025-08-01, 43 days later: Univerzita Komenského v Bratislave, Automatizovaný systém elektronickej správy registratúry a obehu dokumentov pre Univerzitu Komenského v Bratislave. [ted:504368-2025](https://ted.europa.eu/en/notice/-/detail/504368-2025)
- **Saw** 2025-07-17: Technická univerzita v Košiciach, Result notice 11649 - VST: no winner chosen, procedure closed (2 of 4 lots). Potraviny 3-2025 (1358244). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1358244)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen and the procedure is closed, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2026-01-13.  
  **Happened** 2025-08-04, 18 days later: Technická univerzita v Košiciach, Potraviny 4-2025. [ted:509515-2025](https://ted.europa.eu/en/notice/-/detail/509515-2025)
- **Saw** 2025-10-28: Obec Dubové, Result notice 17087 - IPP: no winner chosen, procedure closed (whole notice). Odkanalizovanie obcí Budiš, Dubové, Jasenovo, Liešno, Rudno, Kaľamenová - časť SO 01 OBEC DUBOVÉ a DOPLNOK č. 1 (1373148). [source](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1373148)  
  **Predicted** If a Slovak buyer publishes a result notice saying no winner was chosen and the procedure is closed, expect a new call from the same buyer whose title starts with the same 30 characters within 180 days. Window closes 2026-04-26.  
  **Happened** 2026-01-27, 91 days later: Obec Dubové, Odkanalizovanie obcí Budiš, Dubové, Jasenovo, Liešno, Rudno, Kaľamenová - časť SO 01 OBEC DUBOVÉ a Doplnok č.1.. [uvo:1386092](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1386092)

Signals with no tender (false alarms): 2025-06-30 Ministerstvo životného prostredia Slovenskej republiky (1356984); 2025-03-10 Národný ústav reumatických chorôb (1342081); 2025-05-26 Úrad vlády Slovenskej republiky (1352646).
Tenders with no signal (misses): [ted:824625-2026](https://ted.europa.eu/en/notice/-/detail/824625-2026) 2026-11-27; [ted:824679-2026](https://ted.europa.eu/en/notice/-/detail/824679-2026) 2026-11-27; [ted:825282-2026](https://ted.europa.eu/en/notice/-/detail/825282-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-24 to 2026-11-27; plus lab/corpus_extra/w4cd-czsk-sk-calls.jsonl (17468 tenders). Thresholds: lab/bench.py, top of file.
