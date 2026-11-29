# PROVEN: Romania: on a Ministry of Health list of PNRR-funded medical equipment projects -> own medical tender naming PNRR and the investment

**Idea.** The Romanian Ministry of Health publishes which hospital, county or town gets recovery-plan (PNRR) money for medical equipment; the beneficiary then tenders the equipment itself and writes the funding source into the notice.
**Rule.** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Romanian Ministry of Health (ms.ro): lists of investment objectives approved for financing through PNRR, component 12 Health

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 185 in the file, 184 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 61 of 184 (95% interval 27% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.6% (organisation level; after the signal: 33%; n=184) |
| Baseline 2: matched organisations without the signal | 0% (75 control organisations) |
| Same organisations, same length of time just before the signal | 1.1% |
| Lift over random days | 4.22 (95% interval 2.47 to 7.19) |
| Lift over matched organisations | 123.00 (95% interval 7.66 to 1974.00) |
| Lead time (signal to tender) | median 188.0 days; middle half 99.0 to 251.0; 97% at least 30 days ahead (n=61) |
| Real tenders in scope | 385; caught 115 (30%); missed 270 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 184 | 16% (30) | 10% (39 of 385) | 2.14 |
| balanced | 365 | 184 | 33% (61) | 30% (115 of 385) | 4.22 |
| wide | 540 | 184 | 41% (75) | 52% (200 of 385) | 8.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 184 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 27% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.22 (95% interval 2.47 to 7.19) over a baseline of 7.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 123.00 (95% interval 7.66 to 1974.00) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 188.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-06: before 26% (18 of 68), after 37% (43 of 116)

## Leakage
- Signals with any linked tender: 78. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-06: before 26% (18 of 68), after 37% (43 of 116). Holds.

## Organisations
- 140 organisations in the signals, 139 found as buyers in the corpus (7 exact name, 1 by name inside name, 0 by key words, 131 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-25: JUDEŢUL BACĂU, I2.4: DOTAREA CU ECHIPAMENTE ȘI MATERIALE DESTINATE REDUCERII RISCULUI DE INFECȚII NOSOCOMIALE” (I2.4-85). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-11-29, 188 days later: JUDETUL BACAU, Dotarea cu echipamente medicale (aparatură medicală) destinată reducerii riscului de infecții nosocomiale, din cadrul proiectului  “Îmbunătățirea capacității și capabilității Spitalului Județean de Urgență Bacău prin dotarea cu echipamente și materiale destinate reducerii riscului de infecții nosocomiale” finanțat prin Planul Național de Redresare și Reziliență.. [ted:724242-2023](https://ted.europa.eu/en/notice/-/detail/724242-2023)
- **Saw** 2023-05-25: INSTITUTUL DE URGENTA PENTRU BOLI, I2.4: DOTAREA IUBCV "PROF. DR. C.C. ILIESCU"  CU ECHIPAMENTE ȘI MATERIALE DESTINATE PREVENIRII, DIAGNOSTICULUI SI TRATAMENTULUI INFECTIILOR ASOCIATE ASISTENTEI MEDICALE (I2.4-24). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-09-01, 99 days later: Institutul de Urgenta pentru Boli Cardiovasculare "Prof. Dr. C.C. Iliescu", ECHIPAMENTE LABORATOR DIVERSE. [ted:527607-2023](https://ted.europa.eu/en/notice/-/detail/527607-2023)
- **Saw** 2023-05-25: INSTITUTUL DE PSIHIATRIE "SOCOLA" IAŞI, I2.4: REDUCEREA RISCULUI DE INFECTII NOSOCOMIALE PRIN ECHIPAREA SI DOTAREA INSTITUTULUI DE PSIHIATRIE SOCOLA, IASI (I2.4-29). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2024-01-31, 251 days later: INSTITUTUL DE PSIHIATRIE "SOCOLA" IASI, ACHIZITIA DE ECHIPAMENTE SI MATERIALE DESTINATE REDUCERII RISCULUI DE INFECTII NOSOCOMIALE  in cadrul proiectului "Reducerea riscului de infectii nosocomiale prin echiparea si dotarea Institutului de Psihiatrie SOCOLA, IASI" finantat prin PNRR/2022/C12/MS/I2.4. [ted:65486-2024](https://ted.europa.eu/en/notice/-/detail/65486-2024)
- **Saw** 2023-05-25: SPITALUL CLINIC DE URGENTA PENTRU COPII "M.S.CURIE", I2.4: DOTAREA SPITALULUI CLINIC DE URGENTA PENTRU COPII M.S.CURIE CU ECHIPAMENTE ȘI MATERIALE RELEVANTE PENTRU PREVENIREA, DIAGNOSTICUL ȘI TRATAMENTUL INFECȚIILOR ASOCIATE ASISTENȚEI MEDICALE (I2.4-1). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-08-02, 69 days later: SPITALUL CLINIC DE URGENTA PENTRU COPII ,,Maria Sklodowska Curie", FURNIZARE, INSTALARE SI PUNERE IN FUNCTIUNE ECHIPAMENTE SI MATERIALE DESTINATE REDUCERII RISCULUI DE INFECTII NOSOCOMIALE - LICITATIE 1-PNRR. [ted:470243-2023](https://ted.europa.eu/en/notice/-/detail/470243-2023)
- **Saw** 2023-05-25: JUDETUL CLUJ, I2.4: REDUCEREA RISCULUI DE INFECȚII NOSOCOMIALE ÎN SPITALUL CLINIC DE BOLI INFECȚIOASE CLUJ- NAPOCA (I2.4-94). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2024-02-26, 277 days later: JUDETUL CLUJ (CONSILIUL JUDETEAN), Furnizare dotări în cadrul proiectului „Reducerea Riscului de Infecții Nosocomiale în Spitalul Clinic De Urgență pentru Copii” - echipamente medicale - 7 Loturi. [ted:116357-2024](https://ted.europa.eu/en/notice/-/detail/116357-2024)

Signals with no tender (false alarms): 2023-03-06 ORAŞ STREHAIA (I1.3-1); 2023-03-06 ORAS CHITILA (I1.3-58); 2023-05-25 JUDEŢUL DÂMBOVIŢA (I2.4-51).
Tenders with no signal (misses): [ted:728537-2026](https://ted.europa.eu/en/notice/-/detail/728537-2026) 2026-10-21; [ted:721278-2026](https://ted.europa.eu/en/notice/-/detail/721278-2026) 2026-10-19; [ted:667361-2026](https://ted.europa.eu/en/notice/-/detail/667361-2026) 2026-09-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
