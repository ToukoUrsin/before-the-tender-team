# PROVEN: Review body rules that the call itself was unlawful (four countries pooled)

**Idea.** When a review body annuls the tender documents or orders a new competition, the buyer still needs the thing and has to publish the call again.
**Rule.** If a procurement review body (Finland, Denmark, Norway, Spain) rules that the tender documents or the call were unlawful, expect the same buyer to publish a call for the same object 30 to 365 days later.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Procurement review bodies of four countries: Market Court (Finland), Klagenaevnet for Udbud (Denmark), KOFA (Norway), regional review tribunals of Spain (TARCJA, TACP Madrid, TCCSP)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 645 in the file, 472 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 171 of 472 (95% interval 32% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 36%; n=472) |
| Baseline 2: matched organisations without the signal | 1.5% (972 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 2.07 (95% interval 1.65 to 2.61) |
| Lift over matched organisations | 22.87 (95% interval 11.13 to 46.98) |
| Lead time (signal to tender) | median 144.0 days; middle half 81.0 to 195.0; 100% at least 30 days ahead (n=171) |
| Real tenders in scope | 85620; caught 373 (0.4%); missed 85247 |
| Of those in Viran's dataset | 1237 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 533 | 24% (126) | 0.3% (227 of 85620) | 2.38 |
| balanced | 365 | 472 | 36% (171) | 0.4% (373 of 85620) | 2.07 |
| wide | 540 | 414 | 37% (155) | 0.5% (426 of 85620) | 1.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 472 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 32% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.07 (95% interval 1.65 to 2.61) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 22.87 (95% interval 11.13 to 46.98) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 144.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-24: before 35% (114 of 330), after 40% (57 of 142)

## Leakage
- Signals with any linked tender: 201. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-24: before 35% (114 of 330), after 40% (57 of 142). Holds.

## Organisations
- 506 organisations in the signals, 456 found as buyers in the corpus (109 exact name, 89 by name inside name, 29 by key words, 229 by national id); 50 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-04: Agencia Pública Andaluza de Educación, Gerencia Provincial de Huelva, appeal against the tender documents upheld (documents annulled in whole or in part): Servicio de transporte escolar en los centros docentes públicos de la provincia de Huelva dependientes de la Consejería de Educación y Deporte de la Junta de Andalucía (TARCJA 26/2021). [source](https://www.juntadeandalucia.es/sites/default/files/2021-02/Resolucion26.pdf)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) rules that the tender documents or the call were unlawful, expect the same buyer to publish a call for the same object 30 to 365 days later. Window closes 2022-02-04.  
  **Happened** 2021-06-28, 144 days later: Agencia Pública Andaluza de Educación, Servicio de acompañantes de transporte escolar en los centros docentes públicos dependientes de la Consejería de Educación y Deporte de la Junta de Andalucía. [ted:323850-2021](https://ted.europa.eu/en/notice/-/detail/323850-2021)
- **Saw** 2021-02-09: Kouvolan kaupunki, court orders a new competition (defect in the call documents): liikennemerkkien ja niihin liittyvien tarvikkeiden yhden toimittajan puitejärjestelyn hankinnasta (MAO:49/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/49)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) rules that the tender documents or the call were unlawful, expect the same buyer to publish a call for the same object 30 to 365 days later. Window closes 2022-02-09.  
  **Happened** 2021-04-01, 51 days later: Kouvolan kaupunki, Kouvolan kaupungin liikennemerkkien hankinta 2021-2023. [hilma:first-O50883-69556](https://www.hankintailmoitukset.fi/fi/public/procurement/50883/notice/69556/overview)
- **Saw** 2021-08-10: Kajaanin kaupunki / Kainuun kuntien hankintarengas, court orders a new competition (defect in the call documents): kuntien vesilaitosten, ympäristöterveydenhuollon ja uimahallien laboratorionäytteiden analysointipalveluhankinnasta (MAO:196/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/196)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) rules that the tender documents or the call were unlawful, expect the same buyer to publish a call for the same object 30 to 365 days later. Window closes 2022-08-10.  
  **Happened** 2021-10-30, 81 days later: Kajaanin kaupunki, Laboratorionäytteiden analyysipalvelut vuosille 2022 - 2025. [hilma:first-O57226-85063](https://www.hankintailmoitukset.fi/fi/public/procurement/57226/notice/85063/overview)
- **Saw** 2024-11-20: Consejería de Salud y Consumo, appeal against the tender documents upheld (documents annulled in whole or in part): «Prestación del servicio de Atención Temprana en la provincia de Sevilla, (TARCJA 519/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-12/Resolucion_519_24_Recurso_442_24.pdf)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) rules that the tender documents or the call were unlawful, expect the same buyer to publish a call for the same object 30 to 365 days later. Window closes 2025-11-20.  
  **Happened** 2025-06-03, 195 days later: Consejería de Salud y Consumo, Concierto Social para el servicio de Atención Temprana en la provincia de Huelva. [ted:355692-2025](https://ted.europa.eu/en/notice/-/detail/355692-2025)
- **Saw** 2024-11-20: Kangasalan kaupunki, court orders a new competition (defect in the call documents): Kangasalan kaupungin rakennusautomaatiotöitä koskevasta rakennusurakasta (MAO:656/2024). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/656)  
  **Predicted** If a procurement review body (Finland, Denmark, Norway, Spain) rules that the tender documents or the call were unlawful, expect the same buyer to publish a call for the same object 30 to 365 days later. Window closes 2025-11-20.  
  **Happened** 2025-09-02, 286 days later: Kangasalan kaupunki, Kirkkoharjun koulun peruskorjaushankkeen lämmitys-, vesi-, viemäri-, ilmanvaihto-, jäähdytys- ja automaatiojärjestelmien suunnittelu. [ted:572307-2025](https://ted.europa.eu/en/notice/-/detail/572307-2025)

Signals with no tender (false alarms): 2025-03-24 Lapin hyvinvointialue (MAO:161/2025); 2024-11-05 Forsvarets Logistikkorganisasjon (FLO) (KOFA:2024/1372); 2023-04-13 AJUNTAMENT DE LA RÀPITA (TCCSP 248/2023).
Tenders with no signal (misses): [doffin:2026-118464](https://www.doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118473](https://www.doffin.no/notices/2026-118473) 2026-11-28; [doffin:2026-118475](https://www.doffin.no/notices/2026-118475) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-no-calls.jsonl (132882 tenders). Thresholds: lab/bench.py, top of file.
