# PROVEN: Italy: purchase programme lines for laboratory and measuring instruments, first year, not yet tendered

**Idea.** Italian public buyers must list every purchase of goods or services of EUR 140,000 or more in a three-year purchase programme before they tender it; each line has a code (CUI), a CPV code, an amount and a planned year, and the tender lot is supposed to quote the code.
**Rule.** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti di beni e servizi (public REST API, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1236 in the file, 1235 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 310 of 1235 (95% interval 23% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 100%; n=1227) |
| Baseline 2: matched organisations without the signal | 91% (395 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.10 (95% interval 1.08 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 368 codes ever seen in a notice |
| Lead time (signal to tender) | median 118.0 days; middle half 55.0 to 203.2; 88% at least 30 days ahead (n=310) |
| Real tenders in scope | 38395; caught 508 (1.3%); missed 37887 |
| Of those in Viran's dataset | 58 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1236 | 18% (218) | 0.9% (344 of 38395) | 1.03 |
| balanced | 365 | 1235 | 25% (310) | 1.3% (508 of 38395) | 1.01 |
| wide | 540 | 1219 | 27% (334) | 1.4% (540 of 38395) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1235 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 23% to 28% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 362 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.02) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-24: before 23% (197 of 865), after 31% (113 of 370)

## Leakage
- Signals with any linked tender: 362. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.3%.
- Hits inside 7 days: 6 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 368; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2024-06-24: before 23% (197 of 865), after 31% (113 of 370). Holds.

## Organisations
- 187 organisations in the signals, 185 found as buyers in the corpus (47 exact name, 0 by name inside name, 0 by key words, 138 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-08: POLITECNICO DI MILANO, Adeguamento impianto gas puri e speciali
 (F80057930150202400050). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=91366)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-01-07.  
  **Happened** 2024-07-24, 198 days later: POLITECNICO DI MILANO, FORNITURA DELL'AMPLIAMENTO DEGLI IMPIANTI DI GAS PURI E SPECIALI PRESENTI A POLIFAB. [anac:B2939ABB31](https://dettaglio-cig.anticorruzione.it/cig/B2939ABB31)
- **Saw** 2024-01-08: POLITECNICO DI MILANO, "Fornitura di un sistema diffrattometrico cabinato per l'analisi delle tensioni residue con tavola di misura automatizzata"
 (F80057930150202400045). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=91366)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-01-07.  
  **Happened** 2024-10-11, 277 days later: POLITECNICO DI MILANO, GARA EUROPEA A PROCEDURA TELEMATICA APERTA PER L'AFFIDAMENTO DELLA FORNITURA DI UN SISTEMA DIFFRATTOMETRICO CABINATO PER L'ANALISI DELLE TENSIONI RESIDUE CON TAVOLA DI MISURA AUTOMATIZZATA. [anac:B362FB19CD](https://dettaglio-cig.anticorruzione.it/cig/B362FB19CD)
- **Saw** 2024-04-18: IST.ZOOPROFILATTICO SP.DEL P.TE LIGURIA V.AOSTA, Gascromatografo Massa/Massa metodo pesticidi (F05160100011202400029). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=97218)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-04-18.  
  **Happened** 2024-06-12, 55 days later: IST.ZOOPROFILATTICO SP.DEL P.TE LIGURIA V.AOSTA, FORNITURA DI N. 1 GASCROMATOGRAFO CON RILEVAZIONE IN SPETTROMETRIA DI MASSA TRIPLO QUADRUPOLO (GC-MS/MS) COMPRENSIVO DI GARANZIA PER 48 MESI PER LA S.S. GENOVA E PORTUALITÀ MARITTIMA. . [anac:B20CA2FB18](https://dettaglio-cig.anticorruzione.it/cig/B20CA2FB18)
- **Saw** 2024-07-19: FONDAZIONE BRUNO KESSLER, Sistema di plasma asher a microonde per la rimozione di photoresist (F02003000227202400043). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100495)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-07-19.  
  **Happened** 2024-08-14, 26 days later: FONDAZIONE BRUNO KESSLER, LOTTO 4 - SISTEMA DI PLASMA ASHER A MICROONDE PER LA RIMOZIONE DI PHOTORESIST. [anac:B2C6100674](https://dettaglio-cig.anticorruzione.it/cig/B2C6100674)
- **Saw** 2024-08-07: ISTITUTO NAZIONALE PERL ASSICURAZIONE CONTRO GLI INFORTUNI SUL LAVORO, Fornitura di un microscopio elettronico a trasmissione (F01165400589202400002). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=101095)  
  **Predicted** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-08-07.  
  **Happened** 2024-12-03, 118 days later: ISTITUTO NAZIONALE PERL ASSICURAZIONE CONTRO GLI INFORTUNI SUL LAVORO, FORNITURA DI UN MICROSCOPIO ELETTRONICO A TRASMISSIONE AD ALTA RISOLUZIONE (HRTEM) E A SCANSIONE (HRSTEM) PER IL CENTRO DI RICERCA DI MONTE PORZIO CATONE. [anac:B48B5FE23C](https://dettaglio-cig.anticorruzione.it/cig/B48B5FE23C)

Signals with no tender (false alarms): 2023-10-03 AMGAS SPA (F02361300714202400001); 2024-02-21 ISTITUTO NAZIONALE DI GEOFISICA E VULCANOLOGIA (F06838821004202400011); 2024-05-31 FONDAZIONE HUMAN TECHNOPOLE (F97821360159202400033).
Tenders with no signal (misses): [ted:753157-2026](https://ted.europa.eu/en/notice/-/detail/753157-2026) 2026-10-30; [ted:753170-2026](https://ted.europa.eu/en/notice/-/detail/753170-2026) 2026-10-30; [ted:753698-2026](https://ted.europa.eu/en/notice/-/detail/753698-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-purchases.jsonl (147387 tenders). Thresholds: lab/bench.py, top of file.
