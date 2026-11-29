# DEAD: Asset age from the buyer's own past award: CT, MRI and radiotherapy units, 7 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 7 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 7th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.94, interval 0.78 to 1.14, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 960 in the file, 853 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 177 of 853 (95% interval 18% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 21%; n=770) |
| Baseline 2: matched organisations without the signal | 22% (498 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 0.94 (95% interval 0.78 to 1.14) |
| Lift over matched organisations | 0.93 (95% interval 0.78 to 1.12) |
| Lead time (signal to tender) | median 197.0 days; middle half 62.0 to 406.0; 88% at least 30 days ahead (n=177) |
| Real tenders in scope | 1407; caught 472 (34%); missed 935 |
| Of those in Viran's dataset | 16 in scope, 4 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 853 | 17% (149) | 25% (356 of 1407) | 0.92 |
| balanced | 365 | 853 | 21% (177) | 34% (472 of 1407) | 0.94 |
| wide | 730 | 637 | 25% (162) | 47% (667 of 1407) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 853 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 18% to 24% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.94 (95% interval 0.78 to 1.14) over a baseline of 23%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.93 (95% interval 0.78 to 1.12) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 197.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 21% (133 of 637), after 20% (44 of 216)

## Leakage
- Signals with any linked tender: 246. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 960.

## Out of time
- cut 2023-07-02: before 21% (133 of 637), after 20% (44 of 216). Does not hold.

## Organisations
- 770 organisations in the signals, 684 found as buyers in the corpus (577 exact name, 67 by name inside name, 40 by key words, 0 by national id); 86 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-15: Szpital Specjalistyczny im. Jędrzeja Śniadeckiego, Dostawa; instalacja i uruchomienie tomografu komputerowego minimum 64 – rzędowego (award notice of 2015-01-15, CPV 33115100). [source](https://ted.europa.eu/en/notice/-/detail/18964-2015)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 7th anniversary of that award. Window closes 2023-01-15.  
  **Happened** 2022-09-02, 595 days later: Szpital Specjalistyczny im. Jędrzeja Śniadeckiego w Nowym Sączu, „Dostawa i montaż tomografu komputerowego dla Szpitala Specjalistycznego im. J. Śniadeckiego w Nowym Sączu". [ted:476327-2022](https://ted.europa.eu/en/notice/-/detail/476327-2022)
- **Saw** 2021-09-08: Klinikverbund Südwest GmbH, CT, MRI and radiotherapy units (award notice of 2015-09-08, CPV 33115100). [source](https://ted.europa.eu/en/notice/-/detail/321113-2015)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 7th anniversary of that award. Window closes 2023-09-08.  
  **Happened** 2022-10-19, 406 days later: Klinikverbund Südwest, Radiologische Großgeräte. [ted:574486-2022](https://ted.europa.eu/en/notice/-/detail/574486-2022)
- **Saw** 2021-10-09: Azienda USL di Bologna, Fornitura; installazione e posa in opera di una TC Dual Energy presso l'Istituto Ortopedico Rizzoli di Bologna (award notice of 2015-10-09, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/361214-2015)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 7th anniversary of that award. Window closes 2023-10-09.  
  **Happened** 2021-12-10, 62 days later: Azienda USL di Bologna, PROCEDURA APERTA. [ted:630114-2021](https://ted.europa.eu/en/notice/-/detail/630114-2021)
- **Saw** 2021-11-02: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Sejnach, Dostawa tomografu komputerowego. (award notice of 2015-11-02, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/388636-2015)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 7th anniversary of that award. Window closes 2023-11-02.  
  **Happened** 2022-05-18, 197 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ, DOSTAWA TOMOGRAFU  KOMPUTEROWEGO. [ted:264460-2022](https://ted.europa.eu/en/notice/-/detail/264460-2022)
- **Saw** 2024-07-01: Centrum Onkologii Instytut im. Marii Skłodowskiej - Curie Oddział w Krakowie, Umożliwienie realizacji procedury radioterapii protonowej w odniesieniu do pacjentów z nowotworami zlokalizowanymi poza narządem wzroku poprzez wytworzenie i do (award notice of 2018-07-01, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/53176-2018)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 7th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-07-25, 24 days later: WIELKOPOLSKIE CENTRUM ONKOLOGII IM. MARII SKŁODOWSKIEJ-CURIE, Doposażenie Zakładu Radioterapii w Poznaniu o unieruchomienia do pozycjonowania pacjenta oraz Zakładu Radioterapii w Pile w system do kontroli leczenia po powierzchni ciała pacjenta. [ted:447758-2024](https://ted.europa.eu/en/notice/-/detail/447758-2024)

Signals with no tender (false alarms): 2021-01-07 109 Szpital Wojskowy z Przychodnią SP ZOZ; 2022-03-30 Oblastní nemocnice Kolín; a.s.; nemocnice Středočeského kraje; 2023-07-02 Servicio Andaluz de Salud, Área Hospitalaria Virgen del Rocío.
Tenders with no signal (misses): [ted:821414-2026](https://ted.europa.eu/en/notice/-/detail/821414-2026) 2026-11-26; [ted:822025-2026](https://ted.europa.eu/en/notice/-/detail/822025-2026) 2026-11-26; [ted:818981-2026](https://ted.europa.eu/en/notice/-/detail/818981-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
