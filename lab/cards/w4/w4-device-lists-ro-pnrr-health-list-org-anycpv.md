# PROVEN: Romania: on a Ministry of Health list of PNRR-funded medical equipment projects -> own tender (any CPV) naming PNRR and the investment

**Idea.** The Romanian Ministry of Health publishes which hospital, county or town gets recovery-plan (PNRR) money for medical equipment; the beneficiary then tenders the equipment itself and writes the funding source into the notice.
**Rule.** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with any CPV, whose text names PNRR and the investment, within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Romanian Ministry of Health (ms.ro): lists of investment objectives approved for financing through PNRR, component 12 Health

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 185 in the file, 184 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 64 of 184 (95% interval 28% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 35%; n=184) |
| Baseline 2: matched organisations without the signal | 0.8% (165 control organisations) |
| Same organisations, same length of time just before the signal | 1.1% |
| Lift over random days | 4.80 (95% interval 2.76 to 8.32) |
| Lift over matched organisations | 33.95 (95% interval 8.14 to 141.61) |
| Lead time (signal to tender) | median 193.0 days; middle half 99.0 to 249.5; 97% at least 30 days ahead (n=64) |
| Real tenders in scope | 767; caught 128 (17%); missed 639 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 184 | 16% (30) | 5.2% (40 of 767) | 2.19 |
| balanced | 365 | 184 | 35% (64) | 17% (128 of 767) | 4.80 |
| wide | 540 | 184 | 41% (75) | 29% (226 of 767) | 6.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 184 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 28% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.80 (95% interval 2.76 to 8.32) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 33.95 (95% interval 8.14 to 141.61) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 193.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-06: before 28% (19 of 68), after 39% (45 of 116)

## Leakage
- Signals with any linked tender: 78. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-06: before 28% (19 of 68), after 39% (45 of 116). Holds.

## Organisations
- 140 organisations in the signals, 139 found as buyers in the corpus (7 exact name, 1 by name inside name, 0 by key words, 131 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-25: JUDEŢUL BACĂU, I2.4: DOTAREA CU ECHIPAMENTE ȘI MATERIALE DESTINATE REDUCERII RISCULUI DE INFECȚII NOSOCOMIALE” (I2.4-85). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with any CPV, whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-11-29, 188 days later: JUDETUL BACAU, Dotarea cu echipamente medicale (aparatură medicală) destinată reducerii riscului de infecții nosocomiale, din cadrul proiectului  “Îmbunătățirea capacității și capabilității Spitalului Județean de Urgență Bacău prin dotarea cu echipamente și materiale destinate reducerii riscului de infecții nosocomiale” finanțat prin Planul Național de Redresare și Reziliență.. [ted:724242-2023](https://ted.europa.eu/en/notice/-/detail/724242-2023)
- **Saw** 2023-05-25: INSTITUTUL DE URGENTA PENTRU BOLI, I2.4: DOTAREA IUBCV "PROF. DR. C.C. ILIESCU"  CU ECHIPAMENTE ȘI MATERIALE DESTINATE PREVENIRII, DIAGNOSTICULUI SI TRATAMENTULUI INFECTIILOR ASOCIATE ASISTENTEI MEDICALE (I2.4-24). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with any CPV, whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-09-01, 99 days later: Institutul de Urgenta pentru Boli Cardiovasculare "Prof. Dr. C.C. Iliescu", ECHIPAMENTE LABORATOR. [ted:528200-2023](https://ted.europa.eu/en/notice/-/detail/528200-2023)
- **Saw** 2023-05-25: SPITALUL MUNICIPAL TG.SECUIESC, I2.4: REDUCEREA RISCULUI DE INFECȚII NOSOCOMIALE ÎN SPITALUL MUNICIPAL TÂRGU SECUIESC (I2.4-96). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with any CPV, whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2024-01-29, 249 days later: Spitalul Municipal Targu Secuiesc, Furnizare dotari/echipamente in cadrul proiectului “Reducerea riscului de infecții nosocomiale în Spitalul Municipal Târgu Secuiesc” Loturile 1,2,3,4,5. [ted:58116-2024](https://ted.europa.eu/en/notice/-/detail/58116-2024)
- **Saw** 2023-05-25: SPITALUL CLINIC DE URGENTA PENTRU COPII "M.S.CURIE", I2.4: DOTAREA SPITALULUI CLINIC DE URGENTA PENTRU COPII M.S.CURIE CU ECHIPAMENTE ȘI MATERIALE RELEVANTE PENTRU PREVENIREA, DIAGNOSTICUL ȘI TRATAMENTUL INFECȚIILOR ASOCIATE ASISTENȚEI MEDICALE (I2.4-1). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with any CPV, whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-08-02, 69 days later: SPITALUL CLINIC DE URGENTA PENTRU COPII ,,Maria Sklodowska Curie", FURNIZARE, INSTALARE SI PUNERE IN FUNCTIUNE ECHIPAMENTE SI MATERIALE DESTINATE REDUCERII RISCULUI DE INFECTII NOSOCOMIALE - LICITATIE 1-PNRR. [ted:470243-2023](https://ted.europa.eu/en/notice/-/detail/470243-2023)
- **Saw** 2023-05-25: JUDETUL CLUJ, I2.4: DESTINATE REDUCERII RISCULUI DE INFECȚII NOSOCOMIALE. REDUCEREA RISCULUI DE INFECȚII NOSOCOMIALE ÎN SPITALUL CLINIC DE URGENȚĂ PENTRU COPII (I2.4-93). [source](https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf)  
  **Predicted** If a hospital, county or town is on a Ministry of Health list of objectives approved for PNRR financing (ambulatory units I1.3, infection-control equipment I2.4), expect a call for tenders on TED from it or from the hospital named in the project, with any CPV, whose text names PNRR and the investment, within 365 days. Window closes 2024-05-24.  
  **Happened** 2024-02-26, 277 days later: JUDETUL CLUJ (CONSILIUL JUDETEAN), Furnizare dotări în cadrul proiectului „Reducerea Riscului de Infecții Nosocomiale în Spitalul Clinic De Urgență pentru Copii” - echipamente medicale - 7 Loturi. [ted:116357-2024](https://ted.europa.eu/en/notice/-/detail/116357-2024)

Signals with no tender (false alarms): 2023-03-06 ORAŞ STREHAIA (I1.3-1); 2023-03-06 ORAS CHITILA (I1.3-58); 2023-05-25 JUDEŢUL VÂLCEA (I2.4-49).
Tenders with no signal (misses): [ted:728537-2026](https://ted.europa.eu/en/notice/-/detail/728537-2026) 2026-10-21; [ted:721278-2026](https://ted.europa.eu/en/notice/-/detail/721278-2026) 2026-10-19; [ted:667361-2026](https://ted.europa.eu/en/notice/-/detail/667361-2026) 2026-09-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
