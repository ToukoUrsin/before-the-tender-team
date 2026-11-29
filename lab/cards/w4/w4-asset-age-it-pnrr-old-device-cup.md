# PARTIAL: Italy: project code registered to replace a large hospital device more than 5 years old (PNRR M6C2 1.1.2 wave, early 2022)

**Idea.** In early 2022 every Italian health body had to register one project code per scanner, angiograph, mammograph or linear accelerator more than 5 years old that the recovery plan would replace. The code is public months before the purchase and the purchase must quote it.
**Rule.** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a tender lot under a non-direct procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: hit rate (8.6%, 95% interval 7.4% to 10.0% (lower end must reach 10%)); fails: the code is not in tenders before the signal (48 of 350 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.79 (95% interval 1.70 to 1.88) over a baseline of 49%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 1856 in the file, 1856 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.6%: 160 of 1856 (95% interval 7.4% to 10.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 49% (organisation level; after the signal: 87%; n=1830) |
| Baseline 2: matched organisations without the signal | 68% (290 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 1.79 (95% interval 1.70 to 1.88) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.28 (95% interval 1.23 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 127 of 1487 codes ever seen in a notice |
| Lead time (signal to tender) | median 226.0 days; middle half 80.0 to 411.5; 92% at least 30 days ahead (n=160) |
| Real tenders in scope | 8966; caught 54 (0.6%); missed 8912 |
| Of those in Viran's dataset | 125 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1856 | 5.8% (107) | 0.2% (22 of 8966) | 1.64 |
| balanced | 540 | 1856 | 8.6% (160) | 0.6% (54 of 8966) | 1.79 |
| wide | 1095 | 1789 | 15% (272) | 1.0% (91 of 8966) | 1.66 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1856 scoreable signals (need 30)
- FAIL **hit rate**: 8.6%, 95% interval 7.4% to 10.0% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 48 of 350 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.79 (95% interval 1.70 to 1.88) over a baseline of 49%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 14 of 1856 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 226.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-20: before 8.6% (153 of 1775), after 8.6% (7 of 81)

## Leakage
- Signals with any linked tender: 350. Tender on or before the signal (and none after): 44. Same procedure as the signal: 0. Share not ahead: 13%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 14. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1487; already in a notice on or before the signal date: 127; only ever in awards, direct awards or prior notices (no call): 1137.

## Out of time
- cut 2022-05-20: before 8.6% (153 of 1775), after 8.6% (7 of 81). Holds.

## Organisations
- 181 organisations in the signals, 178 found as buyers in the corpus (10 exact name, 11 by name inside name, 2 by key words, 155 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: AZIENDA OSPEDALIERA G. BROTZU, AZIENDA DI RILIEVO NAZIONALE ED ALTA SPECIALIZZAIZONE G. BROTZU: OSPEDALE ONCOLOGICO BUSINCO*VIA YENNER*ACCELERATORI LINEARI [LINAC] (C24E22000500006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C24E22000500006)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a tender lot under a non-direct procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-12-30, 224 days later: AZIENDA OSPEDALIERA G BROTZU, PROCEDURA NEGOZIATA SENZA PREVIA PUBBLICAZIONE DEL BANDO DI GARA, EX ART. N. 63, COMMA 2 LETT. B) DEL D. LGS. N. 50/2016, PER LA FORNITURA E POSA IN OPERA, CHIAVI IN MANO, DI UN SISTEMA DI RADIOCHIRURGIA E RADIOTERAPIA STEREOTASSICA DA DESTINARE ALLA S.C. RADIOTERAPIA ONCOLOGICA DEL P.O. BUSINCO DELL'ARNAS G. BROZTU. PNRR - M6.C2 1.1.2 - AMMODERNAMENTO DEL PARCO TECNOLOGICO E DIGITALE OSPEDALIERO - GRANDI APPARECCHIATURE SANITARIE E COFINANZIAMENTO REGIONALE DI CUI ALLA DGR N. 12/16 DEL 07.04.2022.. [anac:9572642A12:C24E22000500006](https://dettaglio-cig.anticorruzione.it/cig/9572642A12)
- **Saw** 2022-05-20: AZIENDA POLICLINICO UMBERTO I - ROMA, AZIENDA POLICLINICO UMBERTO I DI ROMA*VIALE DEL POLICLINICO 155*APPARECCHIATURE DI DIAGNOSTICA PER IMMAGINI /PNRR - ANGIOGRAFI CARDIOLOGICI 2 DI 2 [ANGIO] (E89J21020260006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E89J21020260006)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a tender lot under a non-direct procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-08-02, 74 days later: AZIENDA POLICLINICO UMBERTO I, PROC. 992_ACCESSORI ANGIOGRAFO CARDIOLOGICO IV CHIRURGICA PNRR . [anac:A05B8CB9E0:E89J21020260006](https://dettaglio-cig.anticorruzione.it/cig/A05B8CB9E0)
- **Saw** 2022-05-20: AZIENDA UNITA' SANITARIA LOCALE DI PIACENZA, AZIENDA USL DI PIACENZA*VIA ANGUISSOLA 15*AMMODERNAMENTO TECNOLOGICO - ALTA E MEDIA TECNOLOGIA: SOSTITUZIONE TAC - CSG [CT] (B39J22002140006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B39J22002140006)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a tender lot under a non-direct procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-07-08, 49 days later: Intercent-ER – Agenzia regionale per lo sviluppo dei mercati telematici, Procedura aperta per l’affidamento della fornitura in in acquisto di tomografi computerizzati 128 slice per le Aziende Sanitarie della Regione Emilia-Romagna per l’intervento relativo al PNRR M6C2 1.1. [ted:367721-2022](https://ted.europa.eu/en/notice/-/detail/367721-2022)
- **Saw** 2022-05-20: AZIENDA ULSS N.6 EUGANEA, P.O. MONTAGNANA*VIA OSPEDALE*POLIFUNZIONALE PER RADIOLOGIA DIGITALE DIRETTA (DR)(PER ESAMI DI PS) - LOTTO 2 [XRAY] (I49J22000990006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I49J22000990006)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a tender lot under a non-direct procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-10-20, 518 days later: AZIENDA ULSS N. 6 EUGANEA, PNRR M6C2 - RADIOLOGICO N. 1 MONTAGNANA_ACCESSORI. [anac:A0201AB53A:I49J22000990006](https://dettaglio-cig.anticorruzione.it/cig/A0201AB53A)
- **Saw** 2024-02-14: FONDAZIONE IRCCS - CÀ GRANDA OSPEDALE MAGGIORE POLICLINICO, 8) PNRR - M6C2 1.1 ACQUISIZIONE N° 1 ANGIOGRAFO - RADIOLOGIA INTERVENTISTICA*VIA FRANCESCO SFORZA 35*8) PNRR - M6C2 1.1 ACQUISIZIONE N° 1 ANGIOGRAFO - RADIOLOGIA INTERVENTISTICA [ANGIO] (C46G22001420002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C46G22001420002)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a tender lot under a non-direct procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-03-31, 411 days later: FONDAZIONE IRCCS CA GRANDA OSPEDALE MAGGIORE POLICLINICO, IC - ACQUISIZIONE DI ACCESSORI VARI PER UN ANGIOGRAFO AZURION 7M20 PNRR. [anac:B649DDC07F:C46G22001420002](https://dettaglio-cig.anticorruzione.it/cig/B649DDC07F)

Signals with no tender (false alarms): 2024-02-14 AZIENDA OSPEDALIERA PAPARDO (H49J21013440001); 2022-05-20 A.S.L. 4 CHIAVARESE (I69J22001360007); 2022-05-20 AZIENDA SANITARIA LOCALE AVELLINO (H99I22000030001).
Tenders with no signal (misses): [ted:570185-2026](https://ted.europa.eu/en/notice/-/detail/570185-2026) 2026-08-18; [ted:570569-2026](https://ted.europa.eu/en/notice/-/detail/570569-2026) 2026-08-18; [ted:571015-2026](https://ted.europa.eu/en/notice/-/detail/571015-2026) 2026-08-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-09-28 to 2026-08-18; plus lab/corpus_extra/w4-asset-age-it-anac-cig-pnrr-devices.jsonl (2859 tenders). Thresholds: lab/bench.py, top of file.
