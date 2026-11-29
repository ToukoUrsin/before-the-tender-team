# PARTIAL: Portugal: public consultation on the environmental conformity of the execution project (RECAPE) of a public body

**Idea.** An environmental permission step is a dated public record that comes before the works tender of the same project.
**Rule.** If the execution project of a Portuguese public body goes to RECAPE public consultation on participa.pt, expect its works tender naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** participa.pt, consultations of type "Avaliação de Impacte Ambiental", sub-type "Conformidade Ambiental do Projecto de Execução"

**Verdict: PARTIAL.** fails: enough signals (27 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.45 (95% interval 0.54 to 3.89) over a baseline of 17%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 15.00 (95% interval 0.90 to 250.25) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 29 in the file, 27 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 7 of 27 (95% interval 13% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 26%; n=27) |
| Baseline 2: matched organisations without the signal | 0% (40 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 1.45 (95% interval 0.54 to 3.89) |
| Lift over matched organisations | 15.00 (95% interval 0.90 to 250.25) |
| Lead time (signal to tender) | median 478.0 days; middle half 293.5 to 501.0; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 2219; caught 13 (0.6%); missed 2206 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 29 | 10% (3) | 0.2% (4 of 2219) | 1.31 |
| balanced | 730 | 27 | 26% (7) | 0.6% (13 of 2219) | 1.45 |
| wide | 1095 | 25 | 20% (5) | 0.8% (18 of 2219) | 0.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 27 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 13% to 45% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.45 (95% interval 0.54 to 3.89) over a baseline of 17%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 15.00 (95% interval 0.90 to 250.25) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 478.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-17: before 12% (2 of 17), after 50% (5 of 10)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-11-17: before 12% (2 of 17), after 50% (5 of 10). Holds.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-12-30: Infraestruturas de Portugal, SA, Sistema de Mobilidade do Mondego - Adaptação a uma solução BRT - Metrobus - Linha do Hospital. [source](https://participa.pt/pt/consulta/metro-mondego-adaptacao-a-uma-solucao-brt-metrobus-linha-do-hospital)  
  **Predicted** If the execution project of a Portuguese public body goes to RECAPE public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2021-12-29.  
  **Happened** 2021-06-02, 520 days later: Infraestruturas de Portugal, S. A., SMM: troço linha do Hospital, Aeminium-Hospital Pediátrico, incluindo a remodelação das redes de drenagem de águas residuais. [ted:275372-2021](https://ted.europa.eu/en/notice/-/detail/275372-2021)
- **Saw** 2022-07-27: Infraestruturas de Portugal, SA, Ligação entre o Interface Rodoferroviário /EN14 (Santana), incluindo Nova Ponte sobre o rio Ave. [source](https://participa.pt/pt/consulta/ligacao-entre-o-interface-rodoferroviario-en14-santana-incluindo-nova-ponte-sobre-o-rio-ave)  
  **Predicted** If the execution project of a Portuguese public body goes to RECAPE public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2024-07-26.  
  **Happened** 2023-05-08, 285 days later: Infraestruturas de Portugal, S. A., Empreitada "VARIANTE À EN14 LANÇO INTERFACE RODOFERROVIÁRIO / SANTANA (EN14), INCLUINDO NOVA PONTE SOBRE O RIO AVE". [ted:276101-2023](https://ted.europa.eu/en/notice/-/detail/276101-2023)
- **Saw** 2023-03-09: Comunidade Intermunicipal do Alto Alentejo, RECAPE do Projeto de Execução do Aproveitamento Hidráulico de Fins Múltiplos do Crato– Barragem do Pisão – Infraestruturas Primárias. [source](https://participa.pt/pt/consulta/recape-do-projeto-de-execucao-do-ahfm-do-crato-barragem-do-pisao-infraestruturas-primarias)  
  **Predicted** If the execution project of a Portuguese public body goes to RECAPE public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2025-03-08.  
  **Happened** 2023-08-21, 165 days later: Comunidade Intermunicipal do Alto Alentejo, Empreitada geral de construção das infraestruturas primárias de regularização de caudais do Aproveitamento Hidráulico de Fins Múltiplos do Crato - Barragem e Central Hidroelétrica do Pisão. [ted:504163-2023](https://ted.europa.eu/en/notice/-/detail/504163-2023)
- **Saw** 2024-05-16: Infraestruturas de Portugal, SA, EN 222 - Entre A32/IC2 (Nó de Canedo) / Serrinha. [source](https://participa.pt/pt/consulta/en-222-entre-a32-ic2-no-de-canedo-serrinha)  
  **Predicted** If the execution project of a Portuguese public body goes to RECAPE public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2026-05-16.  
  **Happened** 2025-09-10, 482 days later: Infraestruturas de Portugal, S. A., Empreitada EN222 - A32/IC2 (NÓ DE CANEDO) / SERRINHA - MELHORIA DAS ACESSIBILIDADES À ÁREA DE LOCALIZAÇÃO EMPRESARIAL DE LAVAGUEIRAS (CASTELO DE PAIVA). [ted:589751-2025](https://ted.europa.eu/en/notice/-/detail/589751-2025)
- **Saw** 2024-11-11: Infraestruturas de Portugal, SA, RECAPE – IC35 – Troço Rans / Entre-os-Rios. [source](https://participa.pt/pt/consulta/recape-ic35-troco-rans-entre-os-rios)  
  **Predicted** If the execution project of a Portuguese public body goes to RECAPE public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2026-11-11.  
  **Happened** 2026-03-04, 478 days later: Infraestruturas de Portugal, SA, Empreitada - IC35 - RANS-ENTRE-OS-RIOS. [ted:152034-2026](https://ted.europa.eu/en/notice/-/detail/152034-2026)

Signals with no tender (false alarms): 2019-04-01 APS - Administração dos Portos de Sines e do Algarve, SA; 2020-09-22 Agência Portuguesa do Ambiente, IP; 2022-02-14 Município de Lisboa.
Tenders with no signal (misses): [ted:802066-2026](https://ted.europa.eu/en/notice/-/detail/802066-2026) 2026-11-18; [ted:796636-2026](https://ted.europa.eu/en/notice/-/detail/796636-2026) 2026-11-17; [ted:799542-2026](https://ted.europa.eu/en/notice/-/detail/799542-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-01-05 to 2026-11-18; plus lab/corpus_extra/w4pi-pt-base-works.jsonl (6253 tenders). Thresholds: lab/bench.py, top of file.
