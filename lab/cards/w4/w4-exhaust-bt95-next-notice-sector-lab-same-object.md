# PARTIAL: TED next-notice field, sector lab (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 8.2% to 19% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.34 (95% interval 1.05 to 5.20) over a baseline of 5.2%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 222 in the file, 142 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 18 of 142 (95% interval 8.2% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.2% (organisation level; after the signal: 13%; n=142) |
| Baseline 2: matched organisations without the signal | 0.1% (635 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 2.34 (95% interval 1.05 to 5.20) |
| Lift over matched organisations | 26.43 (95% interval 2.46 to 284.21) |
| Lead time (signal to tender) | median 571.5 days; middle half 239.8 to 1221.5; 100% at least 30 days ahead (n=18) |
| Real tenders in scope | 28372; caught 24 (0.1%); missed 28348 |
| Of those in Viran's dataset | 95 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 145 | 11% (16) | 0.1% (18 of 28372) | 2.66 |
| balanced | 90 | 142 | 13% (18) | 0.1% (24 of 28372) | 2.34 |
| wide | 270 | 112 | 18% (20) | 0.1% (33 of 28372) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 142 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.2% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.34 (95% interval 1.05 to 5.20) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.43 (95% interval 2.46 to 284.21) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 571.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-09: before 12% (12 of 99), after 14% (6 of 43)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 222.

## Out of time
- cut 2022-09-09: before 12% (12 of 99), after 14% (6 of 43). Holds.

## Organisations
- 160 organisations in the signals, 160 found as buyers in the corpus (112 exact name, 0 by name inside name, 0 by key words, 48 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-05: Compania Aquaserv S.A., Furnizare contoare de apă rece | Estimated timing for further notices: 2022 | parsed window 2022-01-01..2022-12-31 (year) (113780-2021). [source](https://ted.europa.eu/en/notice/-/detail/113780-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2022-09-30.  
  **Happened** 2022-07-08, 490 days later: COMPANIA AQUASERV S.A, Furnizare contoare de apă rece pre-echipate pentru transmitere date la distanță. Module transmitere date la distanță. [ted:371680-2022](https://ted.europa.eu/en/notice/-/detail/371680-2022)
- **Saw** 2021-10-08: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Dostawa aparatury naukowo – badawczej dla INTiBS PAN we Wrocławiu z podziałem na 2 zadania | Estimated timing for further notices: 12.2021 | parsed window 2021-12-01..2021-12-31 (month) (508200-2021). [source](https://ted.europa.eu/en/notice/-/detail/508200-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2022-03-16.  
  **Happened** 2021-12-10, 63 days later: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Przedmiotem zamówienia jest dostawa aparatury naukowo – badawczej dla INTiBS PAN we Wrocławiu z podziałem na 2 zadania.. [ted:629876-2021](https://ted.europa.eu/en/notice/-/detail/629876-2021)
- **Saw** 2022-06-24: APUC Limited, The Supply of Mass Spectrometry and Chromatography Equipment including Associated Servicing, Maintenance and Repairs | Estimated timing for further notices: 48 months | parsed window 2026-03-24..2026-09-24 (relative) (342786-2022). [source](https://ted.europa.eu/en/notice/-/detail/342786-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-09-22.  
  **Happened** 2026-06-15, 1452 days later: APUC Limited, LAB1040 AP - Mass Spectrometry & Chromatography Equipment (APUC). [ted:406237-2026](https://ted.europa.eu/en/notice/-/detail/406237-2026)
- **Saw** 2022-09-09: Szpital Specjalistyczny w Kościerzynie Sp. z o.o., DZP/24/22 DOSTAWA ODCZYNNIKÓW, TESTÓW I DROBNEGO SPRZĘTU LABORATORYJNEGO | Estimated timing for further notices: wrzesień 2024 | parsed window 2024-09-01..2024-09-30 (month) (489862-2022). [source](https://ted.europa.eu/en/notice/-/detail/489862-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-18, 740 days later: Szpital Specjalistyczny w Kościerzynie sp. z o.o., DZP/31/24 DOSTAWA ODCZYNNIKÓW, TESTÓW I DROBNEGO SPRZĘTU LABORATORYJNEGO DLA ZAKŁADU DIAGNOSTYKI LABOLATORYJNEJ I MIKROBIOLOGICZNEJ Z BANKIEM KRWI ORAZ ZAKŁADU PATOMORFOLOGII Z PROSEKTORIUM. [ted:558791-2024](https://ted.europa.eu/en/notice/-/detail/558791-2024)
- **Saw** 2023-08-25: AGENCJA MIENIA WOJSKOWEGO, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Pozna | Estimated timing for further notices: II kwartał 2024 | parsed window 2024-04-01..2024-06-30 (quarter) (513408-2023). [source](https://ted.europa.eu/en/notice/-/detail/513408-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-03-25, 213 days later: Agencja Mienia Wojskowego, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Poznaniu. [ted:176154-2024](https://ted.europa.eu/en/notice/-/detail/176154-2024)

Signals with no tender (false alarms): 2023-01-20 uniha GCS (41187-2023); 2021-05-26 Communauté urbaine du Grand Reims (263189-2021); 2021-12-31 communauté d'agglomération du Cotentin (673527-2021).
Tenders with no signal (misses): [ted:824807-2026](https://ted.europa.eu/en/notice/-/detail/824807-2026) 2026-11-27; [ted:824821-2026](https://ted.europa.eu/en/notice/-/detail/824821-2026) 2026-11-27; [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
