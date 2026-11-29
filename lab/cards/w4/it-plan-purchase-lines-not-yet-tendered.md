# PARTIAL: Italy: purchase programme lines planned for the first year and not yet tendered

**Idea.** Italian public buyers must list every purchase of goods or services of EUR 140,000 or more in a three-year purchase programme before they tender it; each line has a code (CUI), a CPV code, an amount and a planned year, and the tender lot is supposed to quote the code.
**Rule.** If a buyer lists a purchase for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti di beni e servizi (public REST API, no key)

**Verdict: PARTIAL.** fails: hit rate (9.3%, 95% interval 9.0% to 9.5% (lower end must reach 10%))

| | |
|---|---|
| Signals | 42197 in the file, 41932 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.3%: 3884 of 41932 (95% interval 9.0% to 9.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 92%; n=23449) |
| Baseline 2: matched organisations without the signal | 73% (678 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.27 (95% interval 1.26 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 42 of 5498 codes ever seen in a notice |
| Lead time (signal to tender) | median 137.0 days; middle half 63.0 to 227.0; 87% at least 30 days ahead (n=3884) |
| Real tenders in scope | 133301; caught 8899 (6.7%); missed 124402 |
| Of those in Viran's dataset | 215 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 42104 | 5.8% (2429) | 4.0% (5263 of 133301) | 1.00 |
| balanced | 365 | 41932 | 9.3% (3884) | 6.7% (8899 of 133301) | 1.00 |
| wide | 540 | 40892 | 11% (4480) | 8.0% (10664 of 133301) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 41932 scoreable signals (need 30)
- FAIL **hit rate**: 9.3%, 95% interval 9.0% to 9.5% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 14 of 4977 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.00) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 137.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-13: before 9.5% (2795 of 29371), after 8.7% (1089 of 12561)

## Leakage
- Signals with any linked tender: 4977. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 125 (3.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5498; already in a notice on or before the signal date: 42; only ever in awards, direct awards or prior notices (no call): 521.

## Out of time
- cut 2024-06-13: before 9.5% (2795 of 29371), after 8.7% (1089 of 12561). Holds.

## Organisations
- 3297 organisations in the signals, 2976 found as buyers in the corpus (1415 exact name, 54 by name inside name, 51 by key words, 1456 by national id); 321 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-23: COMUNE DI CARATE BRIANZA - SERVIZI DIVERSI, AFFIDAMENTO DEI SERVIZI ASSICURATIVI PERIODO 31.12.2024 - 31.12.2027 (S01495680157202400003). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=87004)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2024-10-22.  
  **Happened** 2024-06-06, 227 days later: COMUNE DI CARATE BRIANZA - SERVIZI DIVERSI, LIBRO MATRICOLA. [anac:B1F9F9E897](https://dettaglio-cig.anticorruzione.it/cig/B1F9F9E897)
- **Saw** 2023-10-27: AZIENDA SOCIO-SANITARIA TERRITORIALE (ASST) SANTI PAOLO E CARLO, FORNITURA DI DERRATE ALIMENTARI OCCORRENTI ALLA MENSA DIPENDENTI DEL PRESIDIO SAN CARLO (F09321970965202300011). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=87189)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2024-10-26.  
  **Happened** 2023-12-29, 63 days later: AZIENDA SOCIO-SANITARIA TERRITORIALE (ASST) SANTI PAOLO E CARLO, FORNITURA DI DERRATE ALIMENTARI OCCORRENTI ALLA MENSA DIPENDENTI DEL PRESIDIO SAN CARLO DELLA A.S.S.T. SANTI PAOLO E CARLO. [anac:A0414ECCCB](https://dettaglio-cig.anticorruzione.it/cig/A0414ECCCB)
- **Saw** 2023-11-11: UNIVERSITA' DEGLI STUDI DI PAVIA, SERVIZIO ASSICURATIVO RIMBORSO SPESE MEDICHE OSPEDALIERE RSMO [S0290] (S80007270186202400012). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=88061)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2024-11-10.  
  **Happened** 2024-09-12, 306 days later: UNIVERSITA' DEGLI STUDI DI PAVIA, PROCEDURA APERTA PER L'AFFIDAMENTO DEL SERVIZIO DI COPERTURA ASSICURATIVA PER IL RIMBORSO DELLE SPESE MEDICHE OSPEDALIERE A FAVORE DEL PERSONALE DELL'UNIVERSITÀ DEGLI STUDI DI PAVIA. [anac:B3019BE0C2](https://dettaglio-cig.anticorruzione.it/cig/B3019BE0C2)
- **Saw** 2024-07-18: COMUNE DI RAVENNA, Servizio Educativo Territoriale (S00354730392202400033). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100449)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-07-18.  
  **Happened** 2024-12-02, 137 days later: COMUNE DI RAVENNA, AFFIDAMENTO SERVIZIO DI ACCOMPAGNAMENTO SOCIO EDUCATIVO DOMICILIARE E TERRITORIALE RIVOLTO AD ADULTI E AI RELATIVI NUCLEI FAMIGLIARI IN CONDIZIONE DI FRAGILITA' RESIDENTI NELLE ZONE CORRISPONDENTI ALLE AREE TERRITORIALI PIU' COLPITE DALL'ALLUVIONE DEL 16 MAGGIO 2023. [anac:B48D6357DE](https://dettaglio-cig.anticorruzione.it/cig/B48D6357DE)
- **Saw** 2024-12-23: AZIENDA VENEZIANA DELLA MOBILITA' S.P.A., Servizio di vigilanza approdi (S03096680271202400021). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=106878)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-12-23.  
  **Happened** 2025-01-14, 22 days later: AZIENDA VENEZIANA DELLA MOBILITA' S.P.A., SERVIZIO DI VIGILANZA PER IL CONTROLLO DEI FLUSSI PRESSO GLI APPRODI OPERATIVI IN GESTIONE AL GRUPPO AVM. [anac:B529F2F3EB](https://dettaglio-cig.anticorruzione.it/cig/B529F2F3EB)

Signals with no tender (false alarms): 2023-07-10 COMUNE DI VIGUZZOLO (F00430330068202200002); 2024-02-28 COMUNE DI BUDRIO (F00469720379202400002); 2024-05-23 ICE-AGENZIA PER LA PROMOZIONE ALL'ESTERO E L'INTERNAZIONALIZZAZIONE DELLE IMPRESE (S12020391004202400008).
Tenders with no signal (misses): [anac:BD9A2590CC](https://dettaglio-cig.anticorruzione.it/cig/BD9A2590CC) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-purchases.jsonl (147387 tenders). Thresholds: lab/bench.py, top of file.
