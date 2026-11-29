# PROVEN: Italy: works programme lines for school and social buildings, first year, not yet tendered

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project on a school or social building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6136 in the file, 6070 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 960 of 6070 (95% interval 15% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 88%; n=5948) |
| Baseline 2: matched organisations without the signal | 72% (642 control organisations) |
| Same organisations, same length of time just before the signal | 87% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.23 (95% interval 1.21 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 2039 codes ever seen in a notice |
| Lead time (signal to tender) | median 142.5 days; middle half 70.0 to 257.0; 88% at least 30 days ahead (n=960) |
| Real tenders in scope | 37838; caught 1016 (2.7%); missed 36822 |
| Of those in Viran's dataset | 57 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6105 | 9.2% (565) | 1.6% (591 of 37838) | 0.96 |
| balanced | 365 | 6070 | 16% (960) | 2.7% (1016 of 37838) | 1.00 |
| wide | 540 | 5988 | 20% (1221) | 3.5% (1315 of 37838) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6070 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 1517 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.02) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 142.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-25: before 12% (529 of 4251), after 24% (431 of 1819)

## Leakage
- Signals with any linked tender: 1517. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 22 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2039; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 522.

## Out of time
- cut 2024-06-25: before 12% (529 of 4251), after 24% (431 of 1819). Holds.

## Organisations
- 1932 organisations in the signals, 1906 found as buyers in the corpus (1138 exact name, 6 by name inside name, 4 by key words, 758 by national id); 26 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-18: CITTA METROPOLITANA DI TORINO, ISTITUTO BIRAGO C.SO NOVARA 64 TORINO - " INTERVENTI DI BONIFICA CON RIMOZIONE DI MANUFATTI CONTENENTI AMIANTO (L01907990012202200138). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=86723)  
  **Predicted** If a buyer lists a works project on a school or social building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2024-10-17.  
  **Happened** 2023-12-27, 70 days later: CITTA' METROPOLITANA DI TORINO, PROGETTO N. 2022/603 - ISTITUTO BIRAGO C.SO NOVARA 64 TORINO - INTERVENTI DI BONIFICA CON RIMOZIONE DI MANUFATTI CONTENENTI AMIANTO. (CLASS.FIN. 173-AMIANTO _DD 334_2022_REGIONE) (APPLICAZIONE C.A.M. DM 23 GIUGNO 2022 DNSH)', DI CUI ALLA CIRCOLARE MEF DEL 30 DICEMBRE 2021 N. 32) (C.U.P. J12B22003690. [anac:A03DE02BC4](https://dettaglio-cig.anticorruzione.it/cig/A03DE02BC4)
- **Saw** 2024-02-13: CITTA'METROPOLITANA DI PALERMO, Lavori di riqualificazione e trasformazione in complesso scolastico polivalente dell'ex sede compartimentale delle Poste italiane sita in Palermo, via Cirrincione - Quartiere Brancaccio - 1° lotto (ex ID093) (L80021470820201900058). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=93694)  
  **Predicted** If a buyer lists a works project on a school or social building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-02-12.  
  **Happened** 2024-12-30, 321 days later: CITTA'METROPOLITANA DI PALERMO, PROGETTO DI RIQUALIFICAZIONE E TRASFORMAZIONE IN COMPLESSO SCOLASTICO POLIVALENTE DELL&#8217;EX SEDE COMPARTIMENTALE DELLE POSTE ITALIANE S.P.A. SITA IN PALERMO VIA CIRINCIONE S.N.C. QUARTIERE BRANCACCIO.. [anac:B505A72660](https://dettaglio-cig.anticorruzione.it/cig/B505A72660)
- **Saw** 2024-06-18: CITTA' METROPOLITANA DI ROMA CAPITALE, ROMA - Risanamento conservativo e riconfigurazione di spazi aperti e di prossimita porzione del complesso 'Buon Pastore' come porta di accesso alla Riserva naturale della Valle dei Casali (L80034390585201700036). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=99503)  
  **Predicted** If a buyer lists a works project on a school or social building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-06-18.  
  **Happened** 2024-11-07, 142 days later: CITTA' METROPOLITANA DI ROMA CAPITALE, PN ESF29/24/1 RISANAMENTO CONSERVATIVO E RICONFIGURAZIONE SPAZI APERTI E DI PROSSIMITÀ PORZIONE DEL COMPLESSO BUON PASTORE COME PORTA DI ACCESSO ALLA RISERVA NATURALE DELLA VALLE DEI CASALI – RM XII - (DPCM DEL 25.05.2016 RELATIVO A BANDO PER LA RIQUALIFICAZIONE URBANA E SICUREZZA) - CIA EE 17 0023 . [anac:B42E15492D](https://dettaglio-cig.anticorruzione.it/cig/B42E15492D)
- **Saw** 2024-08-22: ROMA CAPITALE, PROGETTO RESET (RESIDENZA E TETTO) 2 - PRESIDIO SOCIALE PER PERSONE O NUCLEI FAMILIARI IN CONDIZIONE DI DEPRIVAZIONE MATERIALE, MARGINALITÀ ESTREMA E SENZA DIMORA PER LA FRUIZIONE DEI DIRITTI SOCIALI E DELL'ISCRIZIONE ALLA RESIDENZA ANAGRAFICA VIRTUALE (L02438750586202200448). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=101439)  
  **Predicted** If a buyer lists a works project on a school or social building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-08-22.  
  **Happened** 2025-05-06, 257 days later: ROMA CAPITALE, APPALTO INVESTIMENTO 1.3.2 STAZIONI DI POSTA - PROGETTO RESET (RESIDENZA E TETTO) 2 – PRESIDIO SOCIALE PER PERSONE O NUCLEI FAMILIARI IN CONDIZIONE DI DEPRIVAZIONE MATERIALE, MARGINALITÀ ESTREMA E SENZA DIMORA PRESSO L'IMMOBILE IN VIA OTTORINO GENTILONI 3-13 PT20221248 - CUP J84H22000480006. [anac:B6B70038EF](https://dettaglio-cig.anticorruzione.it/cig/B6B70038EF)
- **Saw** 2024-11-22: COMUNE DI MISTERBIANCO, Costruzione di una mensa scolastica all’interno dell’area di pertinenza dell’I.C. Leonardo Sciascia, plesso di via Puglia (L80006270872202400021). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=105135)  
  **Predicted** If a buyer lists a works project on a school or social building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-11-22.  
  **Happened** 2024-12-18, 26 days later: COMUNE DI MISTERBIANCO, COSTRUZIONE DI UNA MENSA SCOLASTICA NELLAREA DI PERTINENZA DELLI.C. LEONARDO SCIASCIA PLESSO DI VIA PUGLIA. [anac:B4DFE278B8](https://dettaglio-cig.anticorruzione.it/cig/B4DFE278B8)

Signals with no tender (false alarms): 2023-07-06 COMUNE DI VILLANOVA DEL GHEBBO (L82000570299202200001); 2024-02-06 COMUNE DI TARANTO (L80008750731202400163); 2024-05-29 UNIVERSITA DEGLI STUDI DI PADOVA (L80006480281202400008).
Tenders with no signal (misses): [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30; [ted:753151-2026](https://ted.europa.eu/en/notice/-/detail/753151-2026) 2026-10-30; [ted:753170-2026](https://ted.europa.eu/en/notice/-/detail/753170-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.
