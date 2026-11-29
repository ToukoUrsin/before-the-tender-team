# DEAD: Italy: project code to buy ambulances -> any vehicle purchase lot quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 74% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 45 in the file, 45 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 6 of 45 (95% interval 6.3% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 91%; n=43) |
| Baseline 2: matched organisations without the signal | 80% (112 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.74 (95% interval 1.29 to 2.36) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.13 (95% interval 0.94 to 1.35) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 19 of 23 codes ever seen in a notice |
| Lead time (signal to tender) | median 174.5 days; middle half 83.2 to 245.5; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 2211; caught 4 (0.2%); missed 2207 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 45 | 11% (5) | 0.2% (4 of 2211) | 1.89 |
| balanced | 540 | 45 | 13% (6) | 0.2% (4 of 2211) | 1.74 |
| wide | 1095 | 2 | 0% (0) | 0.2% (4 of 2211) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 6.3% to 26% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 19 of 23 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.74 (95% interval 1.29 to 2.36) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 74% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 174.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-14: before 13% (6 of 45), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 23. Tender on or before the signal (and none after): 17. Same procedure as the signal: 0. Share not ahead: 74%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 45. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 23; already in a notice on or before the signal date: 19; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-02-14: before 13% (6 of 45), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 28 organisations in the signals, 27 found as buyers in the corpus (4 exact name, 1 by name inside name, 1 by key words, 21 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-14: AUSL MODENA, AZIENDA USL DI MODENA*VIA PRESIDI OSPEDALIERI E TERRITORIALI AUSL DI MODENA*ACQUISTO MEZZI DI SOCCORSO [ambulance] (J44E23000320002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J44E23000320002)  
  **Predicted** If a public body or transport company registers a project code to buy ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-06-13, 120 days later: AZIENDA UNITA SANITARIA LOCALE DI MODENA, TRATTATIVA DIRETTA AI SENSI DELL'ART. 50 COMMA 1 LETTERA B) DEL D.LGS. 36/2023, PER LA FORNITURA DI N. 1 AMBULANZA FIAT DUCATO 180 CV 2.2 MULTIJET SERIE 9; IMPORTO COMPLESSIVO STIMATO A BASE D'ASTA NON SUPERABILE € 125.000,00 IVA ESCLUSA. CUP J44E23000320002. [anac:B21108454C:J44E23000320002](https://dettaglio-cig.anticorruzione.it/cig/B21108454C)
- **Saw** 2024-02-14: AZIENDA REGIONALE EMERGENZA SANITARIA- ARES 118, REINTERNALIZZAZIONE DEL SERVIZIO DI SOCCORSO DI EMERGENZA/URGENZA IN AREA EXTRAOSPEDALIERA - ANNUALITÀ 2022*VIA PORTUENSE 240*AMBULANZE E AUTOMEDICHE [ambulance] (J89I19000250002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J89I19000250002)  
  **Predicted** If a public body or transport company registers a project code to buy ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-04-25, 71 days later: AZIENDA REGIONALE PER L EMERGENZA SANITARIA ARES 118, AUTOMEDICHE. [anac:B16B18F4B2:J89I19000250002](https://dettaglio-cig.anticorruzione.it/cig/B16B18F4B2)
- **Saw** 2024-02-14: AZIENDA USL DELLA ROMAGNA, AMMODERNAMENTO MEZZI DI SOCCORSO*VIA DE GASPERI 8 - 48121 RAVENNA*MEZZI PER L'EMERGENZA URGENZA [ambulance] (G64E23000210002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G64E23000210002)  
  **Predicted** If a public body or transport company registers a project code to buy ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-09-30, 229 days later: AZIENDA USL DELLA ROMAGNA, CA1 DITTA SAFETY LOTTO 1 - AQ MEZZI DI SOCCORSO. [anac:A0627CC455:G64E23000210002](https://dettaglio-cig.anticorruzione.it/cig/A0627CC455)
- **Saw** 2024-02-14: AZIENDA REGIONALE EMERGENZA SANITARIA- ARES 118, ACQUISTO DI MEZZI DI SOCCORSO PER TRASPORTO SANITARIO*VIA PORTUENSE 240*AMBULANZE E AUTOMEDICHE [ambulance] (J89I19000190002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J89I19000190002)  
  **Predicted** If a public body or transport company registers a project code to buy ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-04-25, 71 days later: AZIENDA REGIONALE PER L EMERGENZA SANITARIA ARES 118, AUTOMEDICHE. [anac:B16B18E3DF:J89I19000190002](https://dettaglio-cig.anticorruzione.it/cig/B16B18E3DF)
- **Saw** 2024-02-14: AZIENDA SANITARIA UNIVERSITARIA GIULIANO ISONTINA - ASU GI, SEDI OSPEDALIERE E TERRITORIALI DELL'AREA GIULIANA*VARIE STRUTTURE OSPEDALIERE E TERRITORIALI AREA GIULIANA*BENI MOBILI, AUTOMEZZI, AMBULANZE, ARREDI ED ATTREZZATURE SANITARIE E NON SANITARIE [ambulance] (G79I22002440002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G79I22002440002)  
  **Predicted** If a public body or transport company registers a project code to buy ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-10-22, 251 days later: AZIENDA SANITARIA UNIVERSITARIA GIULIANO ISONTINA, FORNITURA AMBULANZA. [anac:B3EA4F3D94:G79I22002440002](https://dettaglio-cig.anticorruzione.it/cig/B3EA4F3D94)

Signals with no tender (false alarms): 2024-02-14 AZIENDA SANITARIA PROVINCIALE DI COSENZA (B59I23001790002); 2024-02-14 AZIENDA SANITARIA PROVINCIALE DI CROTONE (E79I23000700006); 2024-02-14 COMMISSARIO DELEGATO STRAORDINARIO EMERGENZA COVID-19 REGIONE SICILIANA (G79J21018490001).
Tenders with no signal (misses): [ted:746666-2026](https://ted.europa.eu/en/notice/-/detail/746666-2026) 2026-10-28; [ted:748407-2026](https://ted.europa.eu/en/notice/-/detail/748407-2026) 2026-10-28; [ted:743485-2026](https://ted.europa.eu/en/notice/-/detail/743485-2026) 2026-10-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.
