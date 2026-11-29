# PROVEN: Romania: on a Ministry of Health list of PNRR-funded medical equipment projects -> own medical tender naming the investment (PNRR need not be named)

**Idea.** The Romanian Ministry of Health publishes which hospital, county or town gets recovery-plan money for outpatient-unit equipment or for equipment against hospital-acquired infections; the beneficiary then tenders that equipment itself. Many of these calls do not write the funding source, so the rule looks for the investment, not for the word PNRR.
**Rule.** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names the investment (the outpatient unit, or hospital-acquired infections), within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Romanian Ministry of Health (ms.ro): lists of investment objectives approved for financing through PNRR, component 12 Health

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 185 in the file, 184 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 126 of 184 (95% interval 61% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 68%; n=184) |
| Baseline 2: matched organisations without the signal | 3.7% (250 control organisations) |
| Same organisations, same length of time just before the signal | 8.7% |
| Lift over random days | 2.88 (95% interval 2.19 to 3.80) |
| Lift over matched organisations | 17.33 (95% interval 8.45 to 35.52) |
| Lead time (signal to tender) | median 152.0 days; middle half 92.0 to 238.5; 98% at least 30 days ahead (n=126) |
| Real tenders in scope | 5975; caught 270 (4.5%); missed 5705 |
| Of those in Viran's dataset | 64 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 184 | 39% (71) | 1.5% (87 of 5975) | 1.92 |
| balanced | 365 | 184 | 68% (126) | 4.5% (270 of 5975) | 2.88 |
| wide | 540 | 184 | 86% (158) | 7.4% (441 of 5975) | 3.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 184 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 61% to 75% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.88 (95% interval 2.19 to 3.80) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.33 (95% interval 8.45 to 35.52) over a baseline of 3.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 152.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-06: before 63% (43 of 68), after 72% (83 of 116)

## Leakage
- Signals with any linked tender: 163. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-06: before 63% (43 of 68), after 72% (83 of 116). Holds.

## Organisations
- 140 organisations in the signals, 139 found as buyers in the corpus (7 exact name, 1 by name inside name, 0 by key words, 131 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-06: MUNICIPIUL CRAIOVA 13103055, I1.3: DOTAREA CABINETELOR DE ASISTENȚĂ MEDICALĂ AMBULATORIE DIN CADRUL SPITALULUI CLINIC MUNICIPAL FILANTROPIA CRAIOVA ȘI ÎNFIINȚAREA DE NOI SPECIALITĂȚI/CABINETE DE ASISTENȚĂ MEDICALĂ AMBULATORIE (I1.3-56). [source](https://www.ms.ro/media/documents/PNRR-_-Investi%C8%9Bia-specific%C4%83-I1.3.-Unit%C4%83%C8%9Bi-de-asisten%C8%9B%C4%83-medical%C4%83-ambulatorie-_-_UV6L8Wj.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names the investment (the outpatient unit, or hospital-acquired infections), within 365 days. Window closes 2024-03-05.  
  **Happened** 2023-06-05, 91 days later: Municipiul Craiova, Dotarea cabinetelor de asistenta ambulatorie din cadrul Spitalului Clinic Municipal Filantropia Craiova si infiintarea de noi specialitati/cabinete de asistenta medicala ambulatorie” – Lot 1 – Aparatura medicala. [ted:333962-2023](https://ted.europa.eu/en/notice/-/detail/333962-2023)
- **Saw** 2023-03-06: SPITALUL SOVATA - NIRAJ, I1.3: DEZVOLTAREA INFRASTRUCTURII UNITĂȚII DE ASISTENȚĂ MEDICALĂ AMBULATORIE DIN CADRUL SPITALULUI SOVATA-NIRAJ (I1.3-59). [source](https://www.ms.ro/media/documents/PNRR-_-Investi%C8%9Bia-specific%C4%83-I1.3.-Unit%C4%83%C8%9Bi-de-asisten%C8%9B%C4%83-medical%C4%83-ambulatorie-_-_UV6L8Wj.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names the investment (the outpatient unit, or hospital-acquired infections), within 365 days. Window closes 2024-03-05.  
  **Happened** 2023-10-20, 228 days later: Spitalul Sovata-Niraj, Echipamente medicale laborator radiologie – APARAT ROENTGEN - în cadrul proiectului  ”Dezvoltarea infrastructurii unității de asistență medicală ambulatorie din cadrul Spitalului Sovata-Niraj”. [ted:637676-2023](https://ted.europa.eu/en/notice/-/detail/637676-2023)
- **Saw** 2023-05-25: MUNICIPIUL CRAIOVA, I2.4: MASURI DE REDUCERE A RISCULUI DE INFECTII NOSOCOMIALE IN CADRUL SPITALULUI CLINIC MUNICIPAL “FILANTROPIA” CRAIOVA (I2.4-55). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names the investment (the outpatient unit, or hospital-acquired infections), within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-10-24, 152 days later: Municipiul Craiova, „Măsuri de reducere a riscului de infecţii nosocomiale în cadrul Spitalului Clinic de Neuropsihiatrie Craiova”– Achiziţie Echipamente medicale - Lot I. [ted:644934-2023](https://ted.europa.eu/en/notice/-/detail/644934-2023)
- **Saw** 2023-05-25: ORASUL ZARNESTI, I2.4: ”DOTARE UNITATE SANITARA PENTRU REDUCEREA RISCULUI DE INFECTII NOSOCOMIALE,  SPITALUL ORASENESC DR. CAIUS TIBERIU SPARCHEZ, DIN ORASUL ZARNESTI, JUDETUL BRASOV (I2.4-31). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names the investment (the outpatient unit, or hospital-acquired infections), within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-07-21, 57 days later: Orasul Zarnesti (Primaria Orasului Zarnesti), Achizitie echipamente medicale si de specialitate, in cadrul proiectului ”Dotare unitate sanitara pentru reducerea riscului de infectii nosocomiale”, Spitalul orasenesc Dr. Caius Tiberiu Sparchez, din orasul Zarnesti, judetul Brasov. [ted:439847-2023](https://ted.europa.eu/en/notice/-/detail/439847-2023)
- **Saw** 2023-05-25: INSTITUTUL NATIONAL PENTRU SANATATEA MAMEI SI COPILULUI "ALESSANDRESCU-RUSESCU", I2.4: DOTĂRI MEDICALE DESTINATE REDUCERII RISCULUI DE INFECȚII NOSOCOMIALE LA INSTITUTUL NATIONAL PENTRU SANATATEA MAMEI SI COPILULUI „ALESSANDRESCU – RUSESCU” (I2.4-26). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names the investment (the outpatient unit, or hospital-acquired infections), within 365 days. Window closes 2024-05-24.  
  **Happened** 2024-03-05, 285 days later: Institutul National pentru Sanatatea Mamei si Copilului "Alessandrescu-Rusescu Bucuresti", Contractul de furnizare: Echipamente destinate reducerii riscului de infecții nosocomiale intraspitalicești și de monitorizare a protocolului de igienă a mâinilor  în cadrul proiectului „Dotări medicale destinate reducerii riscului de infecții nosocomiale la Institutul National pentru Sanatatea Mamei si Copilului „Alessandrescu - Rusescu”. [ted:132959-2024](https://ted.europa.eu/en/notice/-/detail/132959-2024)

Signals with no tender (false alarms): 2023-03-06 UNIVERSITATEA DE MEDICINA, FARMACIE, STIINTE SI TEHNOLOGIE ”GEORGE EMIL PALADE” DIN TARGU MURES (I1.3-2); 2023-03-06 ORASUL ZIMNICEA (I1.3-52); 2023-05-25 SPITALUL CLINIC "DR. C.I. PARHON" IASI (I2.4-46).
Tenders with no signal (misses): [ted:825408-2026](https://ted.europa.eu/en/notice/-/detail/825408-2026) 2026-11-27; [ted:825440-2026](https://ted.europa.eu/en/notice/-/detail/825440-2026) 2026-11-27; [ted:826683-2026](https://ted.europa.eu/en/notice/-/detail/826683-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
