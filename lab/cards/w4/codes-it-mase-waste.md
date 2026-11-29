# PARTIAL: Italy: environment ministry waste-investment proposal IDs (MTE11A, MTE11B, MTE11C)

**Idea.** The environment ministry ranked every proposal for recovery-plan waste investments under an ID; municipalities and waste authorities quote the ID in the tenders they pay from the grant (bins, smart collection points, collection centres, treatment plants).
**Rule.** If the Italian environment ministry lists a waste-management proposal ID (MTE11A, MTE11B, MTE11C) in a published ranking of the recovery-plan Investment 1.1, expect a tender notice quoting that ID within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero dell'Ambiente e della Sicurezza Energetica: rankings of recovery-plan Investment 1.1 (decrees no. 22 of 19 Jan 2023, no. 198 of 2 Dec 2022, no. 206 of 21 Dec 2022)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (2.1%, 95% interval 1.7% to 2.6% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-01-20: before 2.1% (73 of 3504), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 3504 in the file, 3504 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.1%: 73 of 3504 (95% interval 1.7% to 2.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 160 codes ever seen in a notice |
| Lead time (signal to tender) | median 329.0 days; middle half 294.0 to 423.0; 100% at least 30 days ahead (n=73) |
| Real tenders in scope | 65809; caught 105 (0.2%); missed 65704 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3504 | 1.2% (43) | 0.1% (48 of 65809) | n/a |
| balanced | 730 | 3504 | 2.1% (73) | 0.2% (105 of 65809) | n/a |
| wide | 1095 | 3504 | 2.4% (84) | 0.2% (132 of 65809) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 3504 scoreable signals (need 30)
- FAIL **hit rate**: 2.1%, 95% interval 1.7% to 2.6% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 85 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 329.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-20: before 2.1% (73 of 3504), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 160; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 75.

## Out of time
- cut 2023-01-20: before 2.1% (73 of 3504), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 2151 organisations in the signals, 1107 found as buyers in the corpus (269 exact name, 332 by name inside name, 506 by key words, 0 by national id); 1044 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-20: Comune di Manfredonia, Investment 1.1 line A: proposal MTE11A_00000528 on the published ranking (ARO Foggia 1) (MTE11A_00000528). [source](https://www.mase.gov.it/sites/default/files/styles/media_home_559/public/archivio/allegati/PNRR/m_amte.MiTE.DISS%20REGISTRO%20DECRETI%28R%29.0000022.19-01-2023.pdf)  
  **Predicted** If the Italian environment ministry lists a waste-management proposal ID (MTE11A, MTE11B, MTE11C) in a published ranking of the recovery-plan Investment 1.1, expect a tender notice quoting that ID within 1095 days. Window closes 2025-01-19.  
  **Happened** 2023-12-15, 329 days later: CENTRALE UNICA DI COMMITTENZA DEL TAVOLIERE, PNRR - M2C1.1I1.1. LINEA A - ID MTE11A_00000528 - AFFIDAMENTO DELLA FORNITURA DI ISOLE ECOLOGICHE PER L'ARO FG/1. [anac:A03515B9DA](https://dettaglio-cig.anticorruzione.it/cig/A03515B9DA)
- **Saw** 2023-01-20: COMUNE DI PIETRAFITTA, Investment 1.1 line A: proposal MTE11A_00003720 on the published ranking (Pietrafitta) (MTE11A_00003720). [source](https://www.mase.gov.it/sites/default/files/styles/media_home_559/public/archivio/allegati/PNRR/m_amte.MiTE.DISS%20REGISTRO%20DECRETI%28R%29.0000022.19-01-2023.pdf)  
  **Predicted** If the Italian environment ministry lists a waste-management proposal ID (MTE11A, MTE11B, MTE11C) in a published ranking of the recovery-plan Investment 1.1, expect a tender notice quoting that ID within 1095 days. Window closes 2025-01-19.  
  **Happened** 2023-11-10, 294 days later: COMUNE DI PIETRAFITTA, PNRR - AVVISO M2C1.1.I1.1 -LINEA D'INTERVENTO A - ID PROPOSTA MTE11A_00003720. [anac:A029732A0D](https://dettaglio-cig.anticorruzione.it/cig/A029732A0D)
- **Saw** 2023-01-20: COMUNE DI CENTO, Investment 1.1 line A: proposal MTE11A_00000574 on the published ranking (AGENZIA TERRITORIALE DELL?EMILIA-ROMAGNA PER I SERVIZI IDRICI E RIFIUTI) (MTE11A_00000574). [source](https://www.mase.gov.it/sites/default/files/styles/media_home_559/public/archivio/allegati/PNRR/m_amte.MiTE.DISS%20REGISTRO%20DECRETI%28R%29.0000022.19-01-2023.pdf)  
  **Predicted** If the Italian environment ministry lists a waste-management proposal ID (MTE11A, MTE11B, MTE11C) in a published ranking of the recovery-plan Investment 1.1, expect a tender notice quoting that ID within 1095 days. Window closes 2025-01-19.  
  **Happened** 2024-03-18, 423 days later: SOELIA S.P.A., PNRR – MISURA: M2C.1.1 I 1.1 – LINEA D'INTERVENTO A (DECRETO DI AMMISSIONE A FINANZIAMENTO N. 128 DEL 30/03/2023) - CODICE DI PROGETTO MTE11A_00000574 DEL 08/02/2022 PROCEDURA TELEMATICA APERTA SOPRA SOGLIA COMUNITARIA PER LA FORNITURA, COMPRENSIVA DI MANUTENZIONE, DI CONTENITORI INFORMATIZZATI AD ACCESSO CONTROLLATO PER LA GESTIONE DELLA RACCOLTA DEI RIFIUTI. [anac:B0D3B09386](https://dettaglio-cig.anticorruzione.it/cig/B0D3B09386)
- **Saw** 2023-01-20: ETRA S.p.A., Investment 1.1 line A: proposal MTE11A_00004396 on the published ranking (Consiglio di Bacino Brenta per i rifiuti) (MTE11A_00004396). [source](https://www.mase.gov.it/sites/default/files/styles/media_home_559/public/archivio/allegati/PNRR/m_amte.MiTE.DISS%20REGISTRO%20DECRETI%28R%29.0000022.19-01-2023.pdf)  
  **Predicted** If the Italian environment ministry lists a waste-management proposal ID (MTE11A, MTE11B, MTE11C) in a published ranking of the recovery-plan Investment 1.1, expect a tender notice quoting that ID within 1095 days. Window closes 2025-01-19.  
  **Happened** 2023-06-30, 161 days later: ETRA S.p.A., Appalto n. 112/2023. Fornitura di campane stradali multiutenza atte al conferimento di imballaggi in vetro.. [ted:394358-2023](https://ted.europa.eu/en/notice/-/detail/394358-2023)
- **Saw** 2023-01-20: Alea Ambiente, Investment 1.1 line A: proposal MTE11A_00004617 on the published ranking (ATERSIR - AGENZIA TERRITORIALE DELL?EMILIA-ROMAGNA PER I SERVIZI IDRICI E RIFUTI) (MTE11A_00004617). [source](https://www.mase.gov.it/sites/default/files/styles/media_home_559/public/archivio/allegati/PNRR/m_amte.MiTE.DISS%20REGISTRO%20DECRETI%28R%29.0000022.19-01-2023.pdf)  
  **Predicted** If the Italian environment ministry lists a waste-management proposal ID (MTE11A, MTE11B, MTE11C) in a published ranking of the recovery-plan Investment 1.1, expect a tender notice quoting that ID within 1095 days. Window closes 2025-01-19.  
  **Happened** 2024-07-29, 556 days later: Alea Ambiente, PROCEDURA APERTA PER L'AFFIDAMENTO DI PROGETTAZIONE, FORNITURA E INSTALLAZIONE DI STAZIONI DI CONFERIMENTO AUTOMATIZZATE PRESSO LUOGHI A VOCAZIONE TURISTICA. [ted:453995-2024](https://ted.europa.eu/en/notice/-/detail/453995-2024)

Signals with no tender (false alarms): 2023-01-20 Paola (MTE11A_00004670); 2023-01-20 Siamaggiore (MTE11A_00005141); 2023-01-20 AGENZIA TERRITORIALE DELL?EMILIA-ROMAGNA PER I SERVIZI IDRICI E RIFIUTI (MTE11A_00003066).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-mase-waste.jsonl (280 tenders). Thresholds: lab/bench.py, top of file.
