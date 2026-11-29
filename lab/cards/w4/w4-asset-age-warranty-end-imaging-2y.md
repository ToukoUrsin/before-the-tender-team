# DEAD: Warranty and service end after the buyer's own award: a CT, MRI or radiotherapy unit, 2 years on -> maintenance tender

**Idea.** A new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance. The award notice dates the start of that clock.
**Rule.** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices (Commission TED CSV open data 2006-2023, TED 2023-2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.90, interval 0.72 to 1.12, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1064 in the file, 1057 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 138 of 1057 (95% interval 11% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 13%; n=989) |
| Baseline 2: matched organisations without the signal | 7.5% (811 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 0.90 (95% interval 0.72 to 1.12) |
| Lift over matched organisations | 1.74 (95% interval 1.34 to 2.26) |
| Lead time (signal to tender) | median 239.0 days; middle half 79.2 to 463.8; 88% at least 30 days ahead (n=138) |
| Real tenders in scope | 4405; caught 301 (6.8%); missed 4104 |
| Of those in Viran's dataset | 32 in scope, 6 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1057 | 11% (112) | 4.7% (205 of 4405) | 0.86 |
| balanced | 365 | 1057 | 13% (138) | 6.8% (301 of 4405) | 0.90 |
| wide | 730 | 815 | 16% (132) | 9.1% (399 of 4405) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1057 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 15% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.90 (95% interval 0.72 to 1.12) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.74 (95% interval 1.34 to 2.26) over a baseline of 7.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 239.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 13% (103 of 815), after 14% (35 of 242)

## Leakage
- Signals with any linked tender: 184. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1064.

## Out of time
- cut 2023-07-02: before 13% (103 of 815), after 14% (35 of 242). Does not hold.

## Organisations
- 822 organisations in the signals, 815 found as buyers in the corpus (794 exact name, 19 by name inside name, 2 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-01: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie; Państwowy Instytut Badawczy Oddział w Krakowie, Umożliwienie realizacji procedury radioterapii protonowej w odniesieniu do pacjentów z nowotworami zlokalizowanymi poza narządem wzroku poprzez wytworzenie i do (award notice of 2020-07-01, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/3199-2020)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2022-02-25, 239 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej–Curie - Państwowy Instytut Badawczy, Świadczenie usługi  opieki serwisowej, przeglądów  akceleratorów produkcji Varian Medical Systems, PN-35/22/DW. [ted:102793-2022](https://ted.europa.eu/en/notice/-/detail/102793-2022)
- **Saw** 2021-07-01: Spitalul Clinic Municipal de Urgență Timișoara, Acord-cadru furnizare (award notice of 2020-07-01, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/103681-2020)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2022-10-04, 460 days later: Spitalul Clinic Municipal de Urgenta Timisoara, Acord cadru  de prestari servicii pentru aparatura  radiologie. [ted:540999-2022](https://ted.europa.eu/en/notice/-/detail/540999-2022)
- **Saw** 2023-07-02: Beskidzkie Centrum Onkologii - Szpital Miejski im. Jana Pawła II w Bielsku - Białej, a CT, MRI or radiotherapy unit (award notice of 2022-07-01, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/518930-2022)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2025-07-01.  
  **Happened** 2023-09-19, 79 days later: Beskidzkie Centrum Onkologii - Szpital Miejski im. Jana Pawła II w Bielsku - Białej, Świadczenie pogwarancyjnej usługi serwisowej dla aparatury radioterapeutycznej producenta Varian Medical Systems wraz z urządzeniami towarzyszącymi zainstalowanej w BCO-SM w Bielsku-Białej. [ted:564215-2023](https://ted.europa.eu/en/notice/-/detail/564215-2023)
- **Saw** 2024-04-11: ΠΑΝΕΠΙΣΤΗΜΙΑΚΟ ΓΕΝΙΚΟ ΝΟΣΟΚΟΜΕΙΟ ΑΛΕΞΑΝΔΡΟΥΠΟΛΗΣ, Προμήθεια Αξονικού Τομογράφου Εξομοίωσης Ακτινοθεραπείας (award notice of 2023-04-11, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/216906-2023)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2026-04-11.  
  **Happened** 2026-01-12, 641 days later: ΠΑΝΕΠΙΣΤΗΜΙΑΚΟ ΓΕΝΙΚΟ ΝΟΣΟΚΟΜΕΙΟ ΑΛΕΞΑΝΔΡΟΥΠΟΛΗΣ, Διακήρυξη 59/2025 Ανάδειξη αναδόχου για την παροχή υπηρεσιών συντήρησης (τεχνική υποστήριξη, προληπτικό έλεγχο, αποκατάσταση βλαβών και ανταλλακτικά) του συστήματος Ποζιτρονικής & αξονικής τομογραφίας (PET-CT) από δωρεά του «ΙΔΡΥΜΑΤΟΣ ΣΤΑΥΡΟΣ ΝΙΑΡΧΟΣ» του τμήματος Πυρηνικής Ιατρικής του Π.Γ.Ν.Αλεξανδρούπολης, με σύμβαση διάρκειας 7 ετών, έναντι προϋπολογισθείσας δαπάνης 840.000,00€ πλέον ΦΠΑ. [ted:15016-2026](https://ted.europa.eu/en/notice/-/detail/15016-2026)
- **Saw** 2024-10-27: Consorcio Hospital General Universitario de Valencia, Suministro de un equipo de Tomografía Axial Computerizada de imagen espectral, su instalación y puesta en marcha, legalización y mantenimiento integral, para el (award notice of 2023-10-27, CPV 33115200). [source](https://ted.europa.eu/en/notice/-/detail/653691-2023)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2026-10-27.  
  **Happened** 2024-11-18, 22 days later: Consorcio Hospital General Universitario de Valencia, Servicio del mantenimiento integral de los equipos de hemodinámica, electrofisiología, de radiología vascular e intervencionista, para el Consorcio Hospital General Universitario de Valencia.. [ted:700757-2024](https://ted.europa.eu/en/notice/-/detail/700757-2024)

Signals with no tender (false alarms): 2021-07-01 Spitalul Clinic de Pneumoftiziologie Braşov; 2022-07-01 Vasa sjukvårdsdistrikt samkommun – Vaasan sairaanhoitopiirin kuntayhtymä; 2023-07-02 AZIENDA OSPEDALIERA DI RILIEVO NAZIONALE ANTONIO CARDARELLI.
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:825459-2026](https://ted.europa.eu/en/notice/-/detail/825459-2026) 2026-11-27; [ted:825784-2026](https://ted.europa.eu/en/notice/-/detail/825784-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
