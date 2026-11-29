# PROVEN: Portugal: hospital entity listed in a recovery-plan heavy-equipment notice (replace and reinforce old scanners, linear accelerators, angiographs) -> its own tender for that device type

**Idea.** Portugal's recovery plan pays the public hospitals to replace an obsolete stock of heavy medical devices; the invitation notice names each hospital entity, the device type, how many and the money. Each entity then has to tender for the device itself.
**Rule.** If a hospital entity is listed in annex II of a recovery-plan heavy-equipment notice for a device type, expect its own call for tenders on TED (CPV 331) naming that device type within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Recuperar Portugal (recovery plan mission unit) and ACSS: invitation notice for investment RE-C01-i10, technology modernisation of the national health service, 12 Feb 2024, annex II

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 112 in the file, 112 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 73%: 82 of 112 (95% interval 64% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.3% (organisation level; after the signal: 73%; n=112) |
| Baseline 2: matched organisations without the signal | 5.4% (44 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 15.41 (95% interval 6.69 to 35.50) |
| Lift over matched organisations | 12.69 (95% interval 5.97 to 27.00) |
| Lead time (signal to tender) | median 170.0 days; middle half 100.0 to 245.0; 93% at least 30 days ahead (n=82) |
| Real tenders in scope | 1847; caught 167 (9.0%); missed 1680 |
| Of those in Viran's dataset | 49 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 112 | 39% (44) | 4.0% (74 of 1847) | 5.04 |
| balanced | 365 | 112 | 73% (82) | 9.0% (167 of 1847) | 15.41 |
| wide | 730 | 49 | 84% (41) | 11% (201 of 1847) | 12.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 112 scoreable signals (need 30)
- PASS **hit rate**: 73%, 95% interval 64% to 81% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 15.41 (95% interval 6.69 to 35.50) over a baseline of 4.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.69 (95% interval 5.97 to 27.00) over a baseline of 5.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 170.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-01: before 67% (33 of 49), after 78% (49 of 63)

## Leakage
- Signals with any linked tender: 91. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 49. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-01: before 67% (33 of 49), after 78% (49 of 63). Holds.

## Organisations
- 40 organisations in the signals, 40 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-15: Instituto Português Oncologia Francisco Gentil - Porto, listed in annex II of the recovery-plan invitation notice of 12 Feb 2024 to buy 1 MRI scanner (EUR 2,527,034). [source](https://web.archive.org/web/20240715210013/https://recuperarportugal.gov.pt/wp-content/uploads/2024/02/Aviso_PMTSNS_i010_12.02.2024_final_pdf.pdf)  
  **Predicted** If a hospital entity is listed in annex II of a recovery-plan heavy-equipment notice for a device type, expect its own call for tenders on TED (CPV 331) naming that device type within 365 days. Window closes 2025-07-15.  
  **Happened** 2024-12-30, 168 days later: Instituto Português de Oncologia do Porto Francisco Gentil, E.P.E., CPI 3118/24 - Aquisição de Ressonância Magnética 1,5 Tesla. [ted:798455-2024](https://ted.europa.eu/en/notice/-/detail/798455-2024)
- **Saw** 2024-07-15: Unidade Local de Saúde do Norte Alentejano, listed in annex II of the recovery-plan invitation notice of 12 Feb 2024 to buy 1 CT scanner (EUR 1,085,233). [source](https://web.archive.org/web/20240715210013/https://recuperarportugal.gov.pt/wp-content/uploads/2024/02/Aviso_PMTSNS_i010_12.02.2024_final_pdf.pdf)  
  **Predicted** If a hospital entity is listed in annex II of a recovery-plan heavy-equipment notice for a device type, expect its own call for tenders on TED (CPV 331) naming that device type within 365 days. Window closes 2025-07-15.  
  **Happened** 2024-10-23, 100 days later: Unidade Local de Saúde do Alto Alentejo, E. P. E., Aquisição e Instalação de Tomografia Computorizada para a Unidade Local de Saúde do Alto Alentejo, EPE. [ted:641395-2024](https://ted.europa.eu/en/notice/-/detail/641395-2024)
- **Saw** 2025-05-19: Unidade Local de Saúde de Tâmega e Sousa, listed in annex II of the recovery-plan invitation notice of 16 May 2025 (no. 3) to buy 1 MRI scanner (EUR 2,214,000). [source](https://www.acss.min-saude.pt/wp-content/uploads/2021/07/Aviso_2_i10_Pesados_rev_EMRP.pdf)  
  **Predicted** If a hospital entity is listed in annex II of a recovery-plan heavy-equipment notice for a device type, expect its own call for tenders on TED (CPV 331) naming that device type within 365 days. Window closes 2026-05-19.  
  **Happened** 2026-01-16, 242 days later: Unidade Local de Saúde do Tâmega e Sousa, EPE, Aquisição de Equipamentos e Obra: Ressonância Magnética e 4 Tomografias Computorizadas. [ted:31137-2026](https://ted.europa.eu/en/notice/-/detail/31137-2026)
- **Saw** 2025-05-19: Instituto Português de Oncologia de Coimbra Francisco Gentil, listed in annex II of the recovery-plan invitation notice of 16 May 2025 (no. 3) to buy 1 CT scanner (EUR 1,199,004). [source](https://www.acss.min-saude.pt/wp-content/uploads/2021/07/Aviso_2_i10_Pesados_rev_EMRP.pdf)  
  **Predicted** If a hospital entity is listed in annex II of a recovery-plan heavy-equipment notice for a device type, expect its own call for tenders on TED (CPV 331) naming that device type within 365 days. Window closes 2026-05-19.  
  **Happened** 2025-07-03, 45 days later: Instituto Português de Oncologia de Coimbra Francisco Gentil, E. P. E., EQUIPAMENTO MÉDICO PESADO IMAGIOLOGIA RM E TC. [ted:431898-2025](https://ted.europa.eu/en/notice/-/detail/431898-2025)
- **Saw** 2025-05-19: Instituto Português de Oncologia de Coimbra Francisco Gentil, listed in annex II of the recovery-plan invitation notice of 16 May 2025 (no. 3) to buy 1 surgical robot (EUR 2,750,000). [source](https://www.acss.min-saude.pt/wp-content/uploads/2021/07/Aviso_2_i10_Pesados_rev_EMRP.pdf)  
  **Predicted** If a hospital entity is listed in annex II of a recovery-plan heavy-equipment notice for a device type, expect its own call for tenders on TED (CPV 331) naming that device type within 365 days. Window closes 2026-05-19.  
  **Happened** 2026-03-06, 291 days later: Instituto Português de Oncologia de Coimbra Francisco Gentil, EPE, I.D. 10 SISTEMA CIRURGICO ROBOTICO (PRR). [ted:159415-2026](https://ted.europa.eu/en/notice/-/detail/159415-2026)

Signals with no tender (false alarms): 2024-07-15 Unidade Local de Saúde de Trás-os-Montes e Alto Douro; 2024-07-15 Unidade Local de Saúde da Região de Leiria; 2025-05-19 Unidade Local de Saúde de Gaia/Espinho.
Tenders with no signal (misses): [ted:827964-2026](https://ted.europa.eu/en/notice/-/detail/827964-2026) 2026-11-27; [ted:822674-2026](https://ted.europa.eu/en/notice/-/detail/822674-2026) 2026-11-26; [ted:823114-2026](https://ted.europa.eu/en/notice/-/detail/823114-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
