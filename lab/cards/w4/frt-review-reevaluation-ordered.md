# DEAD: Review body orders a new evaluation only (four countries pooled, control class)

**Idea.** Control: the review body found a fault in how tenders were scored or excluded; the buyer re-evaluates the same tenders, no new call is needed.
**Rule.** If a procurement review body (Finland, Denmark, Norway, Spain) only orders a new evaluation or annuls an award or exclusion, a new call from the same buyer for the same object 30 to 365 days later is not required (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Procurement review bodies of four countries: Market Court (Finland), Klagenaevnet for Udbud (Denmark), KOFA (Norway), regional review tribunals of Spain (TARCJA, TACP Madrid, TCCSP)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.88, interval 0.66 to 1.16, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 980 in the file, 696 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 80 of 696 (95% interval 9.3% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 11%; n=696) |
| Baseline 2: matched organisations without the signal | 0.8% (1043 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 0.88 (95% interval 0.66 to 1.16) |
| Lift over matched organisations | 12.78 (95% interval 5.72 to 28.55) |
| Lead time (signal to tender) | median 110.5 days; middle half 62.5 to 213.8; 100% at least 30 days ahead (n=80) |
| Real tenders in scope | 81916; caught 200 (0.2%); missed 81716 |
| Of those in Viran's dataset | 1074 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 792 | 7.4% (59) | 0.1% (110 of 81916) | 1.10 |
| balanced | 365 | 696 | 11% (80) | 0.2% (200 of 81916) | 0.88 |
| wide | 540 | 620 | 14% (87) | 0.3% (274 of 81916) | 0.76 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 696 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.3% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.88 (95% interval 0.66 to 1.16) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.78 (95% interval 5.72 to 28.55) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 110.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-29: before 12% (59 of 487), after 10% (21 of 209)

## Leakage
- Signals with any linked tender: 128. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-29: before 12% (59 of 487), after 10% (21 of 209). Does not hold.

## Organisations
- 711 organisations in the signals, 626 found as buyers in the corpus (125 exact name, 150 by name inside name, 53 by key words, 298 by national id); 85 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: Asker kommune, breach found in the evaluation or rejection: inngåelse av rammeavtale om leasing av biler med biladministrasjon (KOFA:2022/169). [source](https://www.klagenemndssekretariatet.no/sak/2022-169)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) only orders a new evaluation or annuls an award or exclusion, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2023-03-24.  
  **Happened** 2022-05-08, 45 days later: Asker kommune, Leasing av biler med biladministrasjon. [doffin:2022-348103](https://www.doffin.no/notices/2022-348103)
- **Saw** 2023-11-29: Laboratori de Referència de Catalunya, SA, appeal against the award or an exclusion upheld (re-evaluation): l’homologació de proveïdors per al subministrament d’equipament auxiliar de laboratori necessari per a l’activitat diagnòstica dels centres de la xarxa del Laboratori de Referència de Catalunya (TCCSP 636/2023). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-636-2023-de-29-de-novembre)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) only orders a new evaluation or annuls an award or exclusion, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2024-11-28.  
  **Happened** 2024-01-29, 61 days later: Laboratori de Referència de Catalunya,SA, Acuerdo marco, para la homologación de proveedores para el suministro de equipamiento auxiliar de laboratorio necesario para la actividad diagnóstica de los centros de la red de LRC. [ted:56079-2024](https://ted.europa.eu/en/notice/-/detail/56079-2024)
- **Saw** 2024-12-30: Agencia Pública Andaluza de Educación, agencia administrativa adscrita a la Consejería de Consejería de Desa- rrollo Educativo y Formación Profesional, appeal against the award or an exclusion upheld (re-evaluation): Suministro de equipa- miento para aulas digitales en el marco del plan de Recuperación, Transformación y Resiliencia financiado con cargo a fondos Next Generation de la Unión Europea (TARCJA 667/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2025-01/Resolucion_667_24_Recurso_604_24.pdf)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) only orders a new evaluation or annuls an award or exclusion, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2025-12-30.  
  **Happened** 2025-04-14, 105 days later: Agencia Pública Andaluza de Educación, SUMINISTRO DE EQUIPAMIENTO PARA AULAS DIGITALES EN EL MARCO DEL PLAN DE RECUPERACIÓN, TRANSFORMACIÓN Y RESILIENCIA, FINANCIADO CON CARGO A FONDOS NEXT GENERATION DE LA UNIÓN EUROPEA (00033/ISE/2025/SC). [ted:242950-2025](https://ted.europa.eu/en/notice/-/detail/242950-2025)
- **Saw** 2025-06-25: Fimlab Laboratoriot Oy, court orders a new evaluation of the same tenders: asiakaskokemusta mittaavan ohjelmiston palveluhankinnasta (MAO:339/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao339-2025/)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) only orders a new evaluation or annuls an award or exclusion, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2026-06-25.  
  **Happened** 2026-04-09, 288 days later: Fimlab Laboratoriot Oy, Asiakaspalautteiden käsittelyn ja asiakastyytyväisyysmittauksen mahdollistava ohjelmisto. [ted:240934-2026](https://ted.europa.eu/en/notice/-/detail/240934-2026)
- **Saw** 2025-08-19: Åsnes kommune, breach found in the evaluation or rejection: anskaffelse av tjenester relatert til sommervedlikehold av kommunale veier, grøntområder og plasser mm (KOFA:2025/0819). [source](https://www.klagenemndssekretariatet.no/sak/2025-0819)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) only orders a new evaluation or annuls an award or exclusion, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2026-08-19.  
  **Happened** 2026-03-20, 213 days later: Åsnes kommune, ÅS-26-01 Avtale sommerdrift av veier og plasser. [doffin:2026-105440](https://www.doffin.no/notices/2026-105440)

Signals with no tender (false alarms): 2025-02-27 Kurikan kaupunki (MAO:111/2025); 2022-03-11 Ayuntamiento de Albox (TARCJA 165/2022); 2024-03-14 Consejería de Familia, Juventud y Asuntos Sociales (TACP MADRID 112/2024).
Tenders with no signal (misses): [doffin:2026-118461](https://www.doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118464](https://www.doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118468](https://www.doffin.no/notices/2026-118468) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-no-calls.jsonl (132882 tenders). Thresholds: lab/bench.py, top of file.
