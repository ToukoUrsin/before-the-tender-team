# PROVEN: Poland: hospital on the published list of offerors of a Ministry of Health cardiology equipment competition (echocardiograph, angiograph) -> its own tender for that device

**Idea.** Two months before the result, the ministry publishes who applied. An applicant has already decided it needs the device; winners must buy within the year.
**Rule.** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): announcements of the equipment competitions of the National Programme for Circulatory Diseases (NPChUK 2022-2032) and POLKARD

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 202 in the file, 168 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 81 of 168 (95% interval 41% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 48%; n=168) |
| Baseline 2: matched organisations without the signal | 20% (155 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.73 (95% interval 1.29 to 2.30) |
| Lift over matched organisations | 2.36 (95% interval 1.69 to 3.31) |
| Lead time (signal to tender) | median 64.0 days; middle half 36.0 to 85.0; 79% at least 30 days ahead (n=81) |
| Real tenders in scope | 14694; caught 253 (1.7%); missed 14441 |
| Of those in Viran's dataset | 87 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 168 | 42% (71) | 1.1% (164 of 14694) | 3.13 |
| balanced | 365 | 168 | 48% (81) | 1.7% (253 of 14694) | 1.73 |
| wide | 540 | 168 | 57% (95) | 2.7% (393 of 14694) | 1.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 168 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 41% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.73 (95% interval 1.29 to 2.30) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.36 (95% interval 1.69 to 3.31) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-05: before 34% (29 of 85), after 63% (52 of 83)

## Leakage
- Signals with any linked tender: 118. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-05: before 34% (29 of 85), after 63% (52 of 83). Holds.

## Organisations
- 122 organisations in the signals, 101 found as buyers in the corpus (70 exact name, 30 by name inside name, 1 by key words, 0 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-01: GÓRNOŚLĄSKIE CENTRUM MEDYCZNE IM. PROF. LESZKA GIECA ŚLĄSKIEGO UNIWERSYTETU MEDYCZNEGO W KATOWICACH, List of offerors: GÓRNOŚLĄSKIE CENTRUM MEDYCZNE IM. PROF. LESZKA GIECA ŚLĄSKIEGO UNIWERSYTETU MEDYCZNEGO W KATOWICACH, echocardiograph (competition of 2024). [source](https://www.gov.pl/attachment/0f00eed8-fefc-481f-aad6-3a5619d648ea)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-08-01.  
  **Happened** 2024-10-25, 85 days later: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Dostawa wyposażenia medycznego w ramach Narodowego Programu Chorób Układu Krążenia. [ted:650092-2024](https://ted.europa.eu/en/notice/-/detail/650092-2024)
- **Saw** 2024-08-14: INSTYTUT ”POMNIK - CENTRUM ZDROWIA DZIECKA” W WARSZAWIE, List of offerors: INSTYTUT ”POMNIK - CENTRUM ZDROWIA DZIECKA” W WARSZAWIE, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-10-17, 64 days later: Instytut "Pomnik-Centrum Zdrowia Dziecka", ZP/CZD/157/24  DOSTAWA ANGIOGRAFU DWUPŁASZCZYZNOWEGO, 
w ramach trwającego konkursu ofert nr 2/NPCHUK/DL/2024 pn.: Poprawa dostępu do szpitalnej diagnostyki i leczenia chorób sercowo-naczyniowych poprzez dofinansowanie zakupu angiografu, w ramach Narodowego Programu Chorób Układu Krążenia na lata 2022-2032.. [ted:628523-2024](https://ted.europa.eu/en/notice/-/detail/628523-2024)
- **Saw** 2024-08-14: SPECJALISTYCZNY SZPITAL IM. E. SZCZEKLIKA W TARNOWIE, List of offerors: SPECJALISTYCZNY SZPITAL IM. E. SZCZEKLIKA W TARNOWIE, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-09-19, 36 days later: Specjalistyczny Szpital im. E. Szczeklika w Tarnowie, Dostawa angiografu jednopłaszczyznowego.. [ted:564694-2024](https://ted.europa.eu/en/notice/-/detail/564694-2024)
- **Saw** 2024-08-14: WOJEWÓDZKI SZPITAL SPECJALISTYCZNY IM. STEFANA KARDYNAŁA WYSZYŃSKIEGO SAM. PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W LUBLINIE, List of offerors: WOJEWÓDZKI SZPITAL SPECJALISTYCZNY IM. STEFANA KARDYNAŁA WYSZYŃSKIEGO SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W LUBLINIE, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-08-27, 13 days later: Wojewódzki Szpital Specjalistyczny im. Stefana Kardynała Wyszyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej, Zakup, dostawa i montaż sprzętu medycznego – 3 szt. angiografów dla potrzeb Oddziału Kardiologii w  Wojewódzkim Szpitalu Specjalistycznym im. Stefana Kardynała Wyszyńskiego SP ZOZ w Lublinie z możliwością składania ofert częściowych. [ted:513647-2024](https://ted.europa.eu/en/notice/-/detail/513647-2024)
- **Saw** 2024-08-14: WOJ. SZPITAL ZESPOLONY W KIELCACH, List of offerors: WOJEWÓDZKI SZPITAL ZESPOLONY W KIELCACH, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-08-14.  
  **Happened** 2025-02-03, 173 days later: Wojewódzki Szpital Zespolony w Kielcach, Sukcesywne dostawy stentów i materiałów medycznych dla potrzeb Klinicznego Oddziału Chirurgii Naczyniowej Wojewódzkiego Szpitala Zespolonego w Kielcach. [ted:72879-2025](https://ted.europa.eu/en/notice/-/detail/72879-2025)

Signals with no tender (false alarms): 2024-08-01 KRAKOWSKI SZPITAL SPECJALISTYCZNY IM. ŚW. JANA PAWŁA II; 2024-08-01 WIELOSPECJALISTYCZNY SZPITAL - SAMODZIELNY PUBLICZNY ZES. OPIEKI ZDROWOTNEJ W ZGORZELCU; 2024-08-14 SAM. PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ CENTRALNY SZPITAL KLINICZNY.
Tenders with no signal (misses): [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27; [ted:825422-2026](https://ted.europa.eu/en/notice/-/detail/825422-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
