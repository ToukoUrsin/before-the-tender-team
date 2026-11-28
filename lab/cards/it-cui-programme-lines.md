# PROVEN: Italy: purchase programme lines (CUI) for medical and lab equipment

**Idea.** When an Italian hospital or university puts a device line in its statutory purchase programme, the tender that quotes the same line code (CUI) follows within a year.
**Rule.** If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the same CUI within 365 days of the programme.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti (public REST API)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1984 in the file, 1984 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 295 of 1984 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 99%; n=1974) |
| Baseline 2: matched organisations without the signal | 88% (161 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.01 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.13 (95% interval 1.11 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 64 of 499 codes ever seen in a notice |
| Lead time (signal to tender) | median 152.0 days; middle half 77.5 to 225.0; 90% at least 30 days ahead (n=295) |
| Real tenders in scope | 23273; caught 1473 (6.3%); missed 21800 |
| Of those in Viran's dataset | 29 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1984 | 9.3% (184) | 2.8% (657 of 23273) | 0.99 |
| balanced | 365 | 1984 | 15% (295) | 6.3% (1473 of 23273) | 1.01 |
| wide | 730 | 1599 | 20% (314) | 9.9% (2314 of 23273) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1984 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 16% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 44 of 472 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.00 to 1.01) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 8.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 152.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-26: before 14% (193 of 1389), after 17% (102 of 595)

## Leakage
- Signals with any linked tender: 472. Tender on or before the signal (and none after): 42. Same procedure as the signal: 0. Share not ahead: 8.9%.
- Hits inside 7 days: 3 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 499; already in a notice on or before the signal date: 64; only ever in awards, direct awards or prior notices (no call): 27.

## Out of time
- cut 2024-07-26: before 14% (193 of 1389), after 17% (102 of 595). Holds.

## Organisations
- 137 organisations in the signals, 137 found as buyers in the corpus (32 exact name, 0 by name inside name, 0 by key words, 105 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-24: SANITAETSBETRIEB DER AUTONOMEN PROVINZ BOZEN, FORNITURA DI UN TAVOLO PER BIOPSIA - COMPRENSORIO DI MERANO - GG 2024 (F00773750211202400269). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=97627)  
  **Predicted** If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the same CUI within 365 days of the programme. Window closes 2025-04-24.  
  **Happened** 2024-12-05, 225 days later: SANITAETSBETRIEB DER AUTONOMEN PROVINZ BOZEN, FORNITURA DI UN LETTINO DA BIOPSIA MAMMARIA PRONA CON RELATIVI ACCESSORI E CONSUMABILI . [anac:B4A2E31548](https://dettaglio-cig.anticorruzione.it/cig/B4A2E31548)
- **Saw** 2024-06-06: AZIENDA SANITARIA TERRITORIALE DI FERMO, Sistemi infusionali oncologia (F02500660440202400017). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=99780)  
  **Predicted** If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the same CUI within 365 days of the programme. Window closes 2025-06-06.  
  **Happened** 2025-04-09, 307 days later: AZIENDA SANITARIA TERRITORIALE DI FERMO, GARA EUROPEA A PROCEDURA APERTA TELEMATICA AVENTE AD OGGETTO LA FORNITURA DI SISTEMI INFUSIONALI E RELATIVO MATERIALE DI CONSUMO PER LA SOMMINISTRAZIONE DI CHEMIOTERAPICI ANTIBLASTICI PER LE NECESSITA. [anac:B663A9DDFF](https://dettaglio-cig.anticorruzione.it/cig/B663A9DDFF)
- **Saw** 2024-06-14: AZIENDA SANITARIA LOCALE 1 DI AVEZZANO-SULMONA-L AQUILA, FORNITURA MATERIALI E SISTEMI PRESSIONE NEGATIVA INTERA ASL (F01792410662202400013). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=99418)  
  **Predicted** If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the same CUI within 365 days of the programme. Window closes 2025-06-14.  
  **Happened** 2024-07-17, 33 days later: AZIENDA SANITARIA LOCALE 1 DI AVEZZANO-SULMONA-L AQUILA, PROCEDURA DI GARA NEGOZIATA, INDETTA AI SENSI DELL'ART. 50, COMMA 1, LETT. E) D.LGS N. 36/2023, PER L'AFFIDAMENTO DELLA FORNITURA DI: SISTEMI A PRESSIONE NEGATIVA E RELATIVO MATERIALE DI CONSUMO, PER . [anac:B27BD4A528](https://dettaglio-cig.anticorruzione.it/cig/B27BD4A528)
- **Saw** 2024-06-27: FONDAZIONE IRCCS SAN GERARDO DEI TINTORI, Kit Spyglass per duttoscopia biliare (F12698710964202400021). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=99873)  
  **Predicted** If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the same CUI within 365 days of the programme. Window closes 2025-06-27.  
  **Happened** 2024-11-26, 152 days later: FONDAZIONE IRCCS SAN GERARDO DEI TINTORI, KIT PER DUTTOSCOPIA. [anac:B475BDDFC2](https://dettaglio-cig.anticorruzione.it/cig/B475BDDFC2)
- **Saw** 2024-11-20: CONSIGLIO NAZIONALE DELLE RICERCHE, FORNITURA, INSTALLAZIONE E RESA OPERATIVA DI UN MICROSCOPIO PER SPETTROSCOPIA E IMAGING RAMAN E FOTOLUMINESCENZA CONFOCALE (F80054330586202400082). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=104958)  
  **Predicted** If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the same CUI within 365 days of the programme. Window closes 2025-11-20.  
  **Happened** 2025-02-05, 77 days later: CONSIGLIO NAZIONALE DELLE RICERCHE, FORNITURA, INSTALLAZIONE E RESA OPERATIVA DI UN MICROSCOPIO PER SPETTROSCOPIA E IMAGING RAMAN E FOTOLUMINESCENZA CONFOCALE. [anac:B578BC2628](https://dettaglio-cig.anticorruzione.it/cig/B578BC2628)

Signals with no tender (false alarms): 2024-01-01 AZIENDA UNITA LOCALE SOCIO-SANITARIA N. 8 BERICA (F02441500242202400002); 2024-04-02 AZIENDA ULSS N. 2 MARCA TREVIGIANA (F03084880263202400057); 2024-06-24 ISTITUTO SUPERIORE DI SANITA (F80211730587202400020).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753501-2026](https://ted.europa.eu/en/notice/-/detail/753501-2026) 2026-10-30; [ted:754889-2026](https://ted.europa.eu/en/notice/-/detail/754889-2026) 2026-10-30.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md Measured numbers; signals_summary.csv row statutory-plans-europe; WRITEUP.md section 2 (Italy purchase programme)", "n_signals": 1984, "hit_rate": 0.15, "median_lead_days": 221, "baseline": null, "verdict": "PROVEN", "text": "lines first published in 2024: n=1,984; 433 (22%) later got a tender quoting the CUI (ANAC CIG or TED, direct awards included); 296 (15%) within 365 days; median lead 221 days, p25 113; 64 (3%) had a CUI tender dated before the first programme held"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/it-anac-cig-33-38.jsonl (98540 tenders). Thresholds: lab/bench.py, top of file.
