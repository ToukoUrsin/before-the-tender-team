# PARTIAL: TED next-notice field, sector lab

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.57 (95% interval 1.03 to 2.40) over a baseline of 19%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 222 in the file, 142 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 42 of 142 (95% interval 23% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 30%; n=142) |
| Baseline 2: matched organisations without the signal | 5.5% (635 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.57 (95% interval 1.03 to 2.40) |
| Lift over matched organisations | 5.12 (95% interval 2.53 to 10.38) |
| Lead time (signal to tender) | median 681.5 days; middle half 350.2 to 1177.2; 98% at least 30 days ahead (n=42) |
| Real tenders in scope | 28372; caught 68 (0.2%); missed 28304 |
| Of those in Viran's dataset | 95 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 145 | 23% (34) | 0.1% (43 of 28372) | 1.72 |
| balanced | 90 | 142 | 30% (42) | 0.2% (68 of 28372) | 1.57 |
| wide | 270 | 112 | 37% (41) | 0.4% (101 of 28372) | 1.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 142 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 23% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.57 (95% interval 1.03 to 2.40) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.12 (95% interval 2.53 to 10.38) over a baseline of 5.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 681.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-09: before 24% (24 of 99), after 42% (18 of 43)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 222.

## Out of time
- cut 2022-09-09: before 24% (24 of 99), after 42% (18 of 43). Holds.

## Organisations
- 160 organisations in the signals, 160 found as buyers in the corpus (112 exact name, 0 by name inside name, 0 by key words, 48 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-31: Pomorski Uniwersytet Medyczny w Szczecinie, Zakup akcesoriów i materiałów zużywalnych | Estimated timing for further notices: Maj 2023 r. | parsed window 2023-05-01..2023-05-31 (month) (270544-2021). [source](https://ted.europa.eu/en/notice/-/detail/270544-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-03-28, 666 days later: Pomorski Uniwersytet Medyczny w Szczecinie, Zakup akcesoriów i materiałów laboratoryjnych. [ted:185471-2023](https://ted.europa.eu/en/notice/-/detail/185471-2023)
- **Saw** 2021-12-10: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Przedmiotem zamówienia jest dostawa aparatury naukowo – badawczej dla INTiBS PAN we Wrocławiu z podziałem na 2 zadania. | Estimated timing for further notices: cały rok 2022 | parsed window 2022-01-01..2022-12-31 (year) (629876-2021). [source](https://ted.europa.eu/en/notice/-/detail/629876-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-30.  
  **Happened** 2022-06-29, 201 days later: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Dostawa wstawki do kriostatu platformy PPMS-9 umożliwiającej pomiary transportu elektronowego AC/DC i ciepła właściwego w zakresie temperatur od 400 mK do 350 K dla INTiBS PAN we Wrocławiu. [ted:349023-2022](https://ted.europa.eu/en/notice/-/detail/349023-2022)
- **Saw** 2022-06-24: APUC Limited, The Supply of Mass Spectrometry and Chromatography Equipment including Associated Servicing, Maintenance and Repairs | Estimated timing for further notices: 48 months | parsed window 2026-03-24..2026-09-24 (relative) (342786-2022). [source](https://ted.europa.eu/en/notice/-/detail/342786-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-22.  
  **Happened** 2026-06-15, 1452 days later: APUC Limited, LAB1040 AP - Mass Spectrometry & Chromatography Equipment (APUC). [ted:406237-2026](https://ted.europa.eu/en/notice/-/detail/406237-2026)
- **Saw** 2023-03-01: sce departemental incendie et secours, fourniture d'appareils de détection, contrôle et maintenance | Estimated timing for further notices: début 2026 | parsed window 2026-01-01..2026-04-30 (part) (125768-2023). [source](https://ted.europa.eu/en/notice/-/detail/125768-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-05-30.  
  **Happened** 2026-05-07, 1163 days later: SDIS DE LA MOSELLE, Fourniture de produits et de dispositifs médicaux. [ted:315151-2026](https://ted.europa.eu/en/notice/-/detail/315151-2026)
- **Saw** 2023-05-15: Główny Inspektorat Ochrony Środowiska, Zakup materiałów zużywalnych dla sieci KSPM w podziale na części | Estimated timing for further notices: II kwartał 2024 roku; | parsed window 2024-04-01..2024-06-30 (quarter) (286322-2023). [source](https://ted.europa.eu/en/notice/-/detail/286322-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-04-29, 350 days later: Główny Inspektorat Ochrony Środowiska, Zakup materiałów eksploatacyjnych i zużywalnych do sieci KSPM w podziale na zadania. [ted:252294-2024](https://ted.europa.eu/en/notice/-/detail/252294-2024)

Signals with no tender (false alarms): 2023-01-20 uniha GCS (41187-2023); 2021-05-17 Office français de la biodiversité (246611-2021); 2021-12-24 Skatteforvaltningen (660402-2021).
Tenders with no signal (misses): [ted:824807-2026](https://ted.europa.eu/en/notice/-/detail/824807-2026) 2026-11-27; [ted:824821-2026](https://ted.europa.eu/en/notice/-/detail/824821-2026) 2026-11-27; [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
