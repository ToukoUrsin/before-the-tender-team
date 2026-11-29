# PARTIAL: EU: shore power in TEN-T sea ports by 31 Dec 2029 (AFIR art. 9), port bodies named by the TEN-T list

**Idea.** The EU law that orders shore power at berth names the ports through the TEN-T list; each port body on the list must buy a shore-power system before the end of 2029, so call the ones that have not tendered yet.
**Rule.** If a port body manages a TEN-T maritime port, expect its call for shore-side electricity (onshore power supply) within 730 days of the day the law and the list named the port (22 Sep 2023, or 28 Jun 2024 for ports new on the list).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Regulation (EU) 2023/1804 (AFIR) art. 9, OJ L 234 of 22 Sep 2023; ports named in TEN-T Annex II (Reg. (EU) No 1315/2013, replaced by Reg. (EU) 2024/1679 of 28 Jun 2024)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.38 (95% interval 0.85 to 2.22) over a baseline of 16%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.47 (95% interval 0.33 to 0.65) over a baseline of 48%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-09-22: before 23% (35 of 154), after 12% (1 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 261 in the file, 162 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 36 of 162 (95% interval 17% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 22%; n=147) |
| Baseline 2: matched organisations without the signal | 48% (133 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 1.38 (95% interval 0.85 to 2.22) |
| Lift over matched organisations | 0.47 (95% interval 0.33 to 0.65) |
| Lead time (signal to tender) | median 327.5 days; middle half 132.0 to 525.8; 86% at least 30 days ahead (n=36) |
| Real tenders in scope | 128; caught 81 (63%); missed 47 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long after the regulation we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 162 | 12% (19) | 29% (37 of 128) | 1.18 |
| balanced | 730 | 162 | 22% (36) | 63% (81 of 128) | 1.38 |
| wide | 1095 | 154 | 28% (43) | 92% (118 of 128) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 162 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 17% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 0.85 to 2.22) over a baseline of 16%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.47 (95% interval 0.33 to 0.65) over a baseline of 48%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 327.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-22: before 23% (35 of 154), after 12% (1 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 45. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-22: before 23% (35 of 154), after 12% (1 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 261 organisations in the signals, 162 found as buyers in the corpus (161 exact name, 0 by name inside name, 1 by key words, 0 by national id); 99 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-22: Autorità di Sistema Portuale del Mare Adriatico Meridionale, TEN-T maritime port(s): Bari (core), Brindisi (comprehensive). AFIR art. 9: shore-side electricity for container and passenger ships by 31 Dec 2029.. [source](https://eur-lex.europa.eu/eli/reg/2023/1804/oj)  
  **Predicted** If a port body manages a TEN-T maritime port, expect its call for shore-side electricity (onshore power supply) within 730 days of the day the law and the list named the port (22 Sep 2023, or 28 Jun 2024 for ports new on the list). Window closes 2025-09-21.  
  **Happened** 2024-07-09, 291 days later: Autorità di Sistema Portuale del Mare Adriatico Meridionale, LAVORI DI REALIZZAZIONE DEI SISTEMI DI COLD IRONING NEI PORTI DI BARI E DI BRINDISI [CUP B81B20001390005].. [ted:409025-2024](https://ted.europa.eu/en/notice/-/detail/409025-2024)
- **Saw** 2023-09-22: APS - Administração dos Portos de Sines e do Algarve, S. A., TEN-T maritime port(s): Sines (core), Portimão (comprehensive). AFIR art. 9: shore-side electricity for container and passenger ships by 31 Dec 2029.. [source](https://eur-lex.europa.eu/eli/reg/2023/1804/oj)  
  **Predicted** If a port body manages a TEN-T maritime port, expect its call for shore-side electricity (onshore power supply) within 730 days of the day the law and the list named the port (22 Sep 2023, or 28 Jun 2024 for ports new on the list). Window closes 2025-09-21.  
  **Happened** 2024-01-08, 108 days later: APS - Administração dos Portos de Sines e do Algarve, S. A., PORTO DE SERVIÇOS - Reforço do Fornecimento de Eletricidade (OPS - Onshore Power Supply) e Carregamento de Lanchas Elétricas. [ted:9418-2024](https://ted.europa.eu/en/notice/-/detail/9418-2024)
- **Saw** 2023-09-22: North Sea Port Flanders nv van publiek recht, TEN-T maritime port(s): Gent (core). AFIR art. 9: shore-side electricity for container and passenger ships by 31 Dec 2029.. [source](https://eur-lex.europa.eu/eli/reg/2023/1804/oj)  
  **Predicted** If a port body manages a TEN-T maritime port, expect its call for shore-side electricity (onshore power supply) within 730 days of the day the law and the list named the port (22 Sep 2023, or 28 Jun 2024 for ports new on the list). Window closes 2025-09-21.  
  **Happened** 2025-02-21, 518 days later: North Sea Port Flanders nv van publiek recht, Technische studie voor de integratie van walstroom ten behoeve van de zeevaart geïntegreerd in een energiemanagementsysteem aan North Sea Port Terminals. [ted:116775-2025](https://ted.europa.eu/en/notice/-/detail/116775-2025)
- **Saw** 2023-09-22: Autorità di Sistema Portuale del Mare Adriatico Orientale, TEN-T maritime port(s): Trieste (core), Monfalcone (comprehensive). AFIR art. 9: shore-side electricity for container and passenger ships by 31 Dec 2029.. [source](https://eur-lex.europa.eu/eli/reg/2023/1804/oj)  
  **Predicted** If a port body manages a TEN-T maritime port, expect its call for shore-side electricity (onshore power supply) within 730 days of the day the law and the list named the port (22 Sep 2023, or 28 Jun 2024 for ports new on the list). Window closes 2025-09-21.  
  **Happened** 2023-09-29, 7 days later: Autorità di Sistema Portuale del Mare Adriatico Orientale, Servizio di progettazione esecutiva e successiva realizzazione dei Lavori di elettrificazione delle banchine del porto di Monfalcone, progetto n. 1938. [ted:586201-2023](https://ted.europa.eu/en/notice/-/detail/586201-2023)
- **Saw** 2023-09-22: Presidencia de la Autoridad Portuaria de A Coruña, TEN-T maritime port(s): A Coruña (core). AFIR art. 9: shore-side electricity for container and passenger ships by 31 Dec 2029.. [source](https://eur-lex.europa.eu/eli/reg/2023/1804/oj)  
  **Predicted** If a port body manages a TEN-T maritime port, expect its call for shore-side electricity (onshore power supply) within 730 days of the day the law and the list named the port (22 Sep 2023, or 28 Jun 2024 for ports new on the list). Window closes 2025-09-21.  
  **Happened** 2025-06-19, 636 days later: Presidencia de la Autoridad Portuaria de A Coruña, Concurso público para el otorgamiento de una concesión demanial para "Construcción y explotación de la infraestructura e instalaciones de suministro de energía eléctrica a buques de pasaje (OPS) y prestación del servicio comercial de suministro de energía eléctrica a buques de pasaje en el Puerto Interior de A Coruña, así como la prestación de otros servicios complementarios”.. [ted:396682-2025](https://ted.europa.eu/en/notice/-/detail/396682-2025)

Signals with no tender (false alarms): 2023-09-22 Haven Oostende; 2023-09-22 Consejo de Administración de la Autoridad Portuaria de Santa Cruz de Tenerife; 2023-09-22 Autorità di Sistema Portuale del Mar Tirreno Settentrionale.
Tenders with no signal (misses): [ted:817721-2026](https://ted.europa.eu/en/notice/-/detail/817721-2026) 2026-11-25; [ted:797261-2026](https://ted.europa.eu/en/notice/-/detail/797261-2026) 2026-11-17; [ted:798538-2026](https://ted.europa.eu/en/notice/-/detail/798538-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
