# PARTIAL: Romania: on the Ministry of Health I2.4 list (infection-control equipment, PNRR) -> own medical tender naming PNRR and the investment

**Idea.** The Romanian Ministry of Health publishes which hospital, county or town gets recovery-plan (PNRR) money for medical equipment; the beneficiary then tenders the equipment itself and writes the funding source into the notice.
**Rule.** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Romanian Ministry of Health (ms.ro): lists of investment objectives approved for financing through PNRR, component 12 Health

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-05-25: before 37% (43 of 116), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 116 in the file, 116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 43 of 116 (95% interval 29% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.5% (organisation level; after the signal: 37%; n=116) |
| Baseline 2: matched organisations without the signal | 0% (72 control organisations) |
| Same organisations, same length of time just before the signal | 0.9% |
| Lift over random days | 3.78 (95% interval 2.08 to 6.87) |
| Lift over matched organisations | 87.00 (95% interval 5.42 to 1396.67) |
| Lead time (signal to tender) | median 159.0 days; middle half 99.0 to 232.0; 98% at least 30 days ahead (n=43) |
| Real tenders in scope | 353; caught 88 (25%); missed 265 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 116 | 20% (23) | 7.6% (27 of 353) | 2.81 |
| balanced | 365 | 116 | 37% (43) | 25% (88 of 353) | 3.78 |
| wide | 540 | 116 | 45% (52) | 39% (139 of 353) | 5.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 116 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 29% to 46% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.78 (95% interval 2.08 to 6.87) over a baseline of 9.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 87.00 (95% interval 5.42 to 1396.67) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 159.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-25: before 37% (43 of 116), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 54. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-25: before 37% (43 of 116), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 104 organisations in the signals, 104 found as buyers in the corpus (6 exact name, 1 by name inside name, 0 by key words, 97 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-25: ORAS INEU, I2.4: DOTARE CU ECHIPAMENTE SI MATERIALE DESTINATE REDUCERII RISCULUI DE INFECTII NOSOCOMIALE LA NIVELUL SPITALULUI ORASENESC INEU (I2.4-99). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-10-31, 159 days later: ORASUL INEU, Echipamente și materiale destinate reducerii riscului de infecții nosocomiale (6 loturi). [ted:662910-2023](https://ted.europa.eu/en/notice/-/detail/662910-2023)
- **Saw** 2023-05-25: INSTITUTUL DE URGENTA PENTRU BOLI, I2.4: DOTAREA IUBCV "PROF. DR. C.C. ILIESCU"  CU ECHIPAMENTE ȘI MATERIALE DESTINATE PREVENIRII, DIAGNOSTICULUI SI TRATAMENTULUI INFECTIILOR ASOCIATE ASISTENTEI MEDICALE (I2.4-24). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-09-01, 99 days later: Institutul de Urgenta pentru Boli Cardiovasculare "Prof. Dr. C.C. Iliescu", ECHIPAMENTE LABORATOR DIVERSE. [ted:527607-2023](https://ted.europa.eu/en/notice/-/detail/527607-2023)
- **Saw** 2023-05-25: SPITALUL MUNICIPAL SACELE, I2.4: PREVENTIA SI COMBATEREA INFECTIILOR NOSOCOMIALE IN CADRUL SPITALULUI MUNICIPAL SACELE (I2.4-60). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-12-26, 215 days later: SPITALUL MUNICIPAL SACELE, Echipamente pentru prevenția și combaterea infecțiilor nosocomiale în cadrul Spitalului Municipal Săcele” în cadrul proiectului finanțat prin
Planul Național de Redresare și Reziliență. [ted:787379-2023](https://ted.europa.eu/en/notice/-/detail/787379-2023)
- **Saw** 2023-05-25: U.M. 02454, I2.4: PLASTICA, REPARATORIE SI ARSURI BUCURESTI REDUCEREA RISCULUI DE INFECȚII ASOCIATE ASISTENȚEI MEDICALE PRIN DOTAREA CU ECHIPAMENTE ȘI MATERIALE  - SITALUL CLINIC MILITAR DE URGENTA DR CTIN PAPILIAN CLUJ-NAPOCA (I2.4-10). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-07-31, 67 days later: Ministerul Apararii - Spitalul Militar de Urgenta "Dr. Constantin Papilian"Cluj-Napoca (U.M 02454), Achizitie echipamente PNRR/2022/C12/MS/I2.4 – I2.4. Echipamente și materiale destinate reducerii riscului de infecții nosocomiale. [ted:462043-2023](https://ted.europa.eu/en/notice/-/detail/462043-2023)
- **Saw** 2023-05-25: JUDETUL CLUJ, I2.4: REDUCEREA RISCULUI DE INFECȚII NOSOCOMIALE ÎN SPITALUL CLINIC DE PNEUMOFTIZIOLOGIE LEON DANIELLO (I2.4-87). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2024-02-26, 277 days later: JUDETUL CLUJ (CONSILIUL JUDETEAN), Furnizare dotări în cadrul proiectului „Reducerea Riscului de Infecții Nosocomiale în Spitalul Clinic De Urgență pentru Copii” - echipamente medicale - 7 Loturi. [ted:116357-2024](https://ted.europa.eu/en/notice/-/detail/116357-2024)

Signals with no tender (false alarms): 2023-05-25 INSTITUTUL ONCOLOGIC PROF.DR.ALEXANDRU TRESTIOREANU BUCURESTI ”REDUCEREA VULNERABILITĂȚILOR INSTITUTULUI (I2.4-6); 2023-05-25 SPITALUL CLINIC JUDETEAN DE URGENTA "SF. SPIRIDON" IASI (I2.4-40); 2023-05-25 JUDEŢUL HUNEDOARA (I2.4-76).
Tenders with no signal (misses): [ted:728537-2026](https://ted.europa.eu/en/notice/-/detail/728537-2026) 2026-10-21; [ted:721278-2026](https://ted.europa.eu/en/notice/-/detail/721278-2026) 2026-10-19; [ted:667361-2026](https://ted.europa.eu/en/notice/-/detail/667361-2026) 2026-09-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
