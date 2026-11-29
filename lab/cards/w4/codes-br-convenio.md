# PROVEN: Brazil: federal transfer agreement number, then a tender of the grantee under the same number

**Idea.** Every federal transfer to a municipality or body gets an agreement number published in the official gazette; the grantee must register each tender it runs with that money under the same number.
**Rule.** If a federal convenio or contrato de repasse is published under a number in Transferegov, expect a tender of the grantee registered under that number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Transferegov (SICONV) open data, table siconv_convenio

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 47812 in the file, 43992 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 29046 of 43992 (95% interval 66% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 96%; n=20663) |
| Baseline 2: matched organisations without the signal | 54% (85 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.04 (95% interval 1.04 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.78 (95% interval 1.77 to 1.80) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 883 of 34397 codes ever seen in a notice |
| Lead time (signal to tender) | median 289.0 days; middle half 151.0 to 472.0; 97% at least 30 days ahead (n=29046) |
| Real tenders in scope | 92285; caught 46080 (50%); missed 46205 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 47812 | 41% (19434) | 30% (27699 of 92285) | 1.09 |
| balanced | 730 | 43992 | 66% (29046) | 50% (46080 of 92285) | 1.04 |
| wide | 1095 | 30238 | 75% (22738) | 56% (52054 of 92285) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43992 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 66% to 66% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 883 of 34397 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.05) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 289.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-11-24: before 68% (21004 of 30834), after 61% (8042 of 13158)

## Leakage
- Signals with any linked tender: 34397. Tender on or before the signal (and none after): 371. Same procedure as the signal: 0. Share not ahead: 1.1%.
- Hits inside 7 days: 101 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 34397; already in a notice on or before the signal date: 883; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-11-24: before 68% (21004 of 30834), after 61% (8042 of 13158). Holds.

## Organisations
- 8761 organisations in the signals, 6690 found as buyers in the corpus (6149 exact name, 238 by name inside name, 303 by key words, 0 by national id); 2071 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-01-04: MUNICIPIO DE PARANHOS, AQUISIÇÃO DE UMA PATRULHA MECANIZADA, PARA ATENDER PEQUENOS PRODUTORES RURAIS, NO MUNICÍPIO DE PARANHOS - MS (BR-CONV-871513). [source](https://portaldatransparencia.gov.br/convenios/871513)  
  **Predicted** If a federal convenio or contrato de repasse is published under a number in Transferegov, expect a tender of the grantee registered under that number within 730 days. Window closes 2021-01-03.  
  **Happened** 2019-03-14, 69 days later: MUNICIPIO DE PARANHOS, Tomada de Preços 162019 (processo 485219). [siconv-lic:669259](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=669259)
- **Saw** 2019-12-23: MUNICIPIO DE MONSENHOR HIPOLITO, Pavimentação em paralelepípedo de vias públicas no município de Monsenhor Hipólito - PI (BR-CONV-884895). [source](https://portaldatransparencia.gov.br/convenios/884895)  
  **Predicted** If a federal convenio or contrato de repasse is published under a number in Transferegov, expect a tender of the grantee registered under that number within 730 days. Window closes 2021-12-22.  
  **Happened** 2021-08-16, 602 days later: MUNICIPIO DE MONSENHOR HIPOLITO, Convite 052021 (processo 962021). [siconv-lic:781209](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=781209)
- **Saw** 2020-01-17: MUNICIPIO DE SERRINHA DOS PINTOS, Implantação de Pavimentação de vias publicas urbanas com construção de guias, sarjetas, calçadas e sinalização de ruas na cidade e distritos de Serrinha dos Pintos - RN. (BR-CONV-896164). [source](https://portaldatransparencia.gov.br/convenios/896164)  
  **Predicted** If a federal convenio or contrato de repasse is published under a number in Transferegov, expect a tender of the grantee registered under that number within 730 days. Window closes 2022-01-16.  
  **Happened** 2020-06-16, 151 days later: MUNICIPIO DE SERRINHA DOS PINTOS, Tomada de Preços 003 (processo 003). [siconv-lic:729887](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=729887)
- **Saw** 2021-01-18: MUNICIPIO DE POCO DAS ANTAS, AQUISIÇÃO DE CAMINHÃO. (BR-CONV-901203). [source](https://portaldatransparencia.gov.br/convenios/901203)  
  **Predicted** If a federal convenio or contrato de repasse is published under a number in Transferegov, expect a tender of the grantee registered under that number within 730 days. Window closes 2023-01-18.  
  **Happened** 2021-11-03, 289 days later: MUNICIPIO DE POCO DAS ANTAS, Pregão 42021/2021 (processo 162176). [siconv-lic:789027](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=789027)
- **Saw** 2022-01-11: MUNICIPIO DE GOIANAPOLIS, Pavimentação em vias públicas no município de Goianápolis-Go. (BR-CONV-923174). [source](https://portaldatransparencia.gov.br/convenios/923174)  
  **Predicted** If a federal convenio or contrato de repasse is published under a number in Transferegov, expect a tender of the grantee registered under that number within 730 days. Window closes 2024-01-11.  
  **Happened** 2023-04-28, 472 days later: MUNICIPIO DE GOIANAPOLIS, Tomada de Preços 004/2023 (processo 27492023). [siconv-lic:889804](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=889804)

Signals with no tender (false alarms): 2019-01-02 MUNICIPIO DE SAO JOAO DO SABUGI (BR-CONV-864952); 2020-09-22 INSTITUTO FOMENTANDO REDES E EMPREENDEDORISMO SOCIAL (BR-CONV-897733); 2021-12-01 MUNICIPIO DE DIVINO DE SAO LOURENCO (BR-CONV-912228).
Tenders with no signal (misses): [siconv-lic:988555](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=988555) 2024-11-12; [siconv-lic:989084](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=989084) 2024-11-12; [siconv-lic:988105](https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip#ID_LICITACAO=988105) 2024-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-01-01 to 2024-11-14; plus lab/corpus_extra/w4ca-br-convenio.jsonl (115466 tenders). Thresholds: lab/bench.py, top of file.
