# PROVEN: Italy: purchase programme lines for laboratory and measuring instruments, first year, not yet tendered, programme year 2025 (second year of data, buyers with a laboratory line the year before)

**Idea.** Italian public buyers must list every purchase of goods or services of EUR 140,000 or more in a three-year purchase programme before they tender it; each line has a code (CUI), a CPV code, an amount and a planned year, and the tender lot is supposed to quote the code.
**Rule.** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti di beni e servizi (public REST API, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 803 in the file, 718 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 155 of 718 (95% interval 19% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 100%; n=718) |
| Baseline 2: matched organisations without the signal | 88% (220 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.01 (95% interval 1.00 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.13 (95% interval 1.10 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 180 codes ever seen in a notice |
| Lead time (signal to tender) | median 112.0 days; middle half 50.0 to 203.0; 82% at least 30 days ahead (n=155) |
| Real tenders in scope | 17079; caught 277 (1.6%); missed 16802 |
| Of those in Viran's dataset | 38 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 802 | 14% (116) | 1.2% (203 of 17079) | 1.03 |
| balanced | 365 | 718 | 22% (155) | 1.6% (277 of 17079) | 1.01 |
| wide | 540 | 546 | 23% (123) | 1.7% (295 of 17079) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 718 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 19% to 25% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 178 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.00 to 1.02) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 112.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-15: before 20% (105 of 514), after 25% (50 of 204)

## Leakage
- Signals with any linked tender: 178. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 180; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2025-04-15: before 20% (105 of 514), after 25% (50 of 204). Holds.

## Organisations
- 128 organisations in the signals, 128 found as buyers in the corpus (33 exact name, 0 by name inside name, 0 by key words, 95 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-06: UNIVERSITA DEGLI STUDI DI PADOVA, Microscopio a scansione con hardware per imaging e fotostimolazione
 (F80006480281202300346). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=109513)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2026-02-06.  
  **Happened** 2025-08-28, 203 days later: UNIVERSITA DEGLI STUDI DI PADOVA, PROCEDURA NEGOZIATA EX ART. 76, COMMA 2, LETT. B), PUNTO 2) DEL D.LGS. 36/2023 PER L'AFFIDAMENTO EX ART. 76, COMMA 2, LETT. B), PUNTO 2) DEL D.LGS. 36/2023 DELLA FORNITURA DI UN MICROSCOPIO A SCANSIONE MULTIFOTONE PER IL DIPARTIMENTO DI SCIENZE BIOMEDICHE DELL'UNIVERSITÀ DEGLI STUDI DI PADOVA - PROG. [anac:B80EE4DADF](https://dettaglio-cig.anticorruzione.it/cig/B80EE4DADF)
- **Saw** 2025-04-09: A.O.U. SAN LUIGI DI ORBASSANO, SISTEMA COMPLETO DIFETTI TALASSEMICI ED EMOCROMATOSI
 (F95501020010202400035). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=113060)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2026-04-09.  
  **Happened** 2025-07-30, 112 days later: A.O.U. SAN LUIGI DI ORBASSANO, SISTEMA COMPLETO PER LA DIAGNOSI MOLECOLARE DI TALASSEMIA_2. [anac:B7D4561EBC](https://dettaglio-cig.anticorruzione.it/cig/B7D4561EBC)
- **Saw** 2025-05-06: ISTITUTO NAZIONALE DI ASTROFISICA, EXTENSION HEADS PER BANCO MISURA A MICROONDE
 (F97220210583202300184). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=113958)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2026-05-06.  
  **Happened** 2025-06-25, 50 days later: ISTITUTO NAZIONALE DI ASTROFISICA, FORNITURA KIT DI ESTENSIONI IN FREQUENZA A MICROONDE PER ANALIZZATORE VETTORIALE DI RETI . [anac:B764406245](https://dettaglio-cig.anticorruzione.it/cig/B764406245)
- **Saw** 2025-08-29: AGENZIA REGIONALE PER LA PROTEZIONE AMBIENTALE DELLE MARCHE, PROCEDURA APERTA SOPRA SOGLIA COMUNITARIA - SUAM - PER L'AFFIDAMENTO DELLA FORNITURA DI STRUMENTAZIONE TECNICO-SCIENTIFICA DESTINATA ALLA RETE DI MONITORAGGIO DELLA QUALITA' DELL'ARIA (RRQA) - SUDDIVISA IN LOTTI (F01588450427202500006). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=118618)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2026-08-29.  
  **Happened** 2026-07-03, 308 days later: AGENZIA REGIONALE PER LA PROTEZIONE AMBIENTALE DELLE MARCHE, N. 1 CALIBRATORE PRIMARIO DI OZONO (O3). [anac:BC42BB704D](https://dettaglio-cig.anticorruzione.it/cig/BC42BB704D)
- **Saw** 2025-10-20: UNIVERSITA' DEL SALENTO, Attrezzature per l’Imaging preclinico  (F80008870752202500004). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=120910)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2026-10-20.  
  **Happened** 2025-11-04, 15 days later: UNIVERSITA' DEL SALENTO, FORNITURA IN UNICO LOTTO DI UN SISTEMA DI IMAGING PRECLINICO COMPOSTO DA UN SISTEMA DI MICROCT PER PICCOLI ANIMALI, UN SISTEMA AD ULTRASUONI E SISTEMA DI IMAGING OTTICO 2D E 3D IN BIOLUMINESCENZA E FLUORESCENZA. [anac:B8E7D277A1](https://dettaglio-cig.anticorruzione.it/cig/B8E7D277A1)

Signals with no tender (false alarms): 2024-10-22 AZIENDA SANITARIA LOCALE ROMA 1 (F13664791004202300050); 2025-02-12 UNIVERSITA DEGLI STUDI DI SASSARI (F00196350904202400014); 2025-04-02 COMANDO GENERALE ARMA CARABINIERI CENTRO UNICO CONTRATTUALE (F97906210584202500030).
Tenders with no signal (misses): [ted:753157-2026](https://ted.europa.eu/en/notice/-/detail/753157-2026) 2026-10-30; [ted:753170-2026](https://ted.europa.eu/en/notice/-/detail/753170-2026) 2026-10-30; [ted:753698-2026](https://ted.europa.eu/en/notice/-/detail/753698-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4pe-it-anac-purchases-lab-2025.jsonl (39648 tenders). Thresholds: lab/bench.py, top of file.
