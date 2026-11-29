# PROVEN: Italy: project code registered to replace a large hospital device more than 5 years old -> any purchase lot quoting the code (framework call-offs and direct awards included)

**Idea.** In early 2022 every Italian health body had to register one project code per scanner, angiograph, mammograph or linear accelerator more than 5 years old that the recovery plan would replace. The code is public months before the purchase and the purchase must quote it.
**Rule.** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a purchase lot of any procedure (mostly a call-off from a national or regional framework agreement) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1856 in the file, 1856 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 1173 of 1856 (95% interval 61% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 50% (organisation level; after the signal: 89%; n=1830) |
| Baseline 2: matched organisations without the signal | 70% (291 control organisations) |
| Same organisations, same length of time just before the signal | 84% |
| Lift over random days | 1.77 (95% interval 1.69 to 1.86) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.27 (95% interval 1.23 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 127 of 1487 codes ever seen in a notice |
| Lead time (signal to tender) | median 265.0 days; middle half 195.0 to 392.0; 99% at least 30 days ahead (n=1173) |
| Real tenders in scope | 9891; caught 598 (6.0%); missed 9293 |
| Of those in Viran's dataset | 125 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1856 | 40% (751) | 3.5% (344 of 9891) | 1.65 |
| balanced | 540 | 1856 | 63% (1173) | 6.0% (598 of 9891) | 1.77 |
| wide | 1095 | 1789 | 75% (1338) | 9.3% (919 of 9891) | 1.62 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1856 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 61% to 65% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 127 of 1487 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.77 (95% interval 1.69 to 1.86) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 14 of 1856 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 6.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 265.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-20: before 65% (1145 of 1775), after 35% (28 of 81)

## Leakage
- Signals with any linked tender: 1487. Tender on or before the signal (and none after): 95. Same procedure as the signal: 0. Share not ahead: 6.4%.
- Hits inside 7 days: 1 (0.1%). Signals dated by an archive copy or an estimate: 14. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1487; already in a notice on or before the signal date: 127; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-05-20: before 65% (1145 of 1775), after 35% (28 of 81). Holds.

## Organisations
- 181 organisations in the signals, 178 found as buyers in the corpus (10 exact name, 11 by name inside name, 2 by key words, 155 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: AZIENDA SOCIO SANITARIA TERRITORIALE MELEGNANO E DELLA MARTESANA, FORNITURA DI DIAGNOSTICA E RELATIVI LAVORI PRESSO IL PO DI VIZZOLO PREDABISSI*VIA PANDINA, 1*TELECOMANDATO RADIOLOGICO [XRAY] (F39J22001580006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F39J22001580006)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a purchase lot of any procedure (mostly a call-off from a national or regional framework agreement) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-02-09, 265 days later: ASST MELEGNANO E DELLA MARTESANA, AQ ACQUISTO TELECOMANDATO PNRR VIZZOLO. [anac:9593988959:F39J22001580006](https://dettaglio-cig.anticorruzione.it/cig/9593988959)
- **Saw** 2022-05-20: AZIENDA UNITA' SANITARIA LOCALE ROMA F, ASL ROMA 4 - OSPEDALE DI BRACCIANO*VIA SANTA LUCIA*N. 1 TAC 128 SLICES [CT] (H29J22001140006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H29J22001140006)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a purchase lot of any procedure (mostly a call-off from a national or regional framework agreement) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-12-01, 195 days later: AZIENDA USL RMF, PNRR - AMMODERNAMENTO DEL PARCO TECNOLOGICO E DIGITALE OSPEDALIERO FORNITURA DI TC 128. [anac:9488713DAA:H29J22001140006](https://dettaglio-cig.anticorruzione.it/cig/9488713DAA)
- **Saw** 2022-05-20: AZIENDA UNITÀ SANITARIA LOCALE BRINDISI/1 - BRINDISI, PRESIDIO OSPEDALIERO CAMBERLINGO DI FRANCAVILLA FONTANA*VIA VIALE M. DELLE GRAZIE*TOMOGRAFI A RISONANZA MAGNETICA (MRI) - 1,5 TESLA [MRI] (J69J22001330006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J69J22001330006)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a purchase lot of any procedure (mostly a call-off from a national or regional framework agreement) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-06-16, 392 days later: AZIENDA SANITARIA LOCALE BR, RMN PNRR. [anac:9879181E0D:J69J22001330006](https://dettaglio-cig.anticorruzione.it/cig/9879181E0D)
- **Saw** 2022-05-20: AZIENDA SOCIO SANITARIA TERRITORIALE LARIANA, ASST LARIANA - PRESIDIO OSPEDALIERO SANT'ANNA DI SAN FERMO (CO)*VIA RAVONA 20*ANGIOGRAFO 2 [ANGIO] (F69J22001460002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F69J22001460002)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a purchase lot of any procedure (mostly a call-off from a national or regional framework agreement) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-10-06, 139 days later: AZIENDA SOCIO SANITARIA TERRITORIALE (ASST) LARIANA, ACQUISTO ANGIOGRAFO VASCOLARE PNRR 2. [anac:94206641DE:F69J22001460002](https://dettaglio-cig.anticorruzione.it/cig/94206641DE)
- **Saw** 2022-05-20: AZIENDA SOCIO SANITARIA TERRITORIALE DELLA VALLE OLONA - BUSTO ARSIZIO, AZIENDA SOCIO SANITARIA TERRITORIALE VALLE OLONA - PRESIDIO OSPEDALIERO BUSTO ARSIZIO - RADIOLOGIA*VIA ARNALDO DA BRESCIA, 1*SISTEMI POLIFUNZIONALI PER RADIOLOGIA DIGITALE DIRETTA (DR) [XRAY] (B49J22001740001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B49J22001740001)  
  **Predicted** If a health body registers a project code to buy a large imaging or radiotherapy device (replacement of a device more than 5 years old), expect a purchase lot of any procedure (mostly a call-off from a national or regional framework agreement) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-07-21, 427 days later: AZIENDA SOCIO SANITARIA TERRITORIALE (ASST) DELLA VALLE OLONA, ADESIONE ALL'AQ PER LA FORNITURA DI APPARECCHIATURE DI RADIOLOGIA - TELECOMANDATI E POLIFUNZIONALI - LOTTO 3 (SISTEMI POLIFUNZIONALI PER RADIOLOGIA DIGITALE DIRETTA (DR)- PP.OO. BUSTO A. E GALLARATE- FONDI PNRR. [anac:98638724AD:B49J22001740001](https://dettaglio-cig.anticorruzione.it/cig/98638724AD)

Signals with no tender (false alarms): 2024-02-14 AZIENDA OSPEDALIERA PAPARDO (H49J21013440001); 2022-05-20 A.S.L. 02 LANCIANO-VASTO-CHIETI (H79J22001210001); 2022-05-20 AZIENDA SANITARIA LOCALE SALERNO (C99I22000090006).
Tenders with no signal (misses): [ted:570185-2026](https://ted.europa.eu/en/notice/-/detail/570185-2026) 2026-08-18; [ted:570569-2026](https://ted.europa.eu/en/notice/-/detail/570569-2026) 2026-08-18; [ted:571015-2026](https://ted.europa.eu/en/notice/-/detail/571015-2026) 2026-08-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-09-28 to 2026-08-18; plus lab/corpus_extra/w4-asset-age-it-anac-cig-pnrr-devices.jsonl (2859 tenders). Thresholds: lab/bench.py, top of file.
