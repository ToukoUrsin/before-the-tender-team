# PROVEN: TED next-notice field (day, month or quarter stated), buyers in PRT

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 87 in the file, 80 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 40 of 80 (95% interval 39% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 50%; n=80) |
| Baseline 2: matched organisations without the signal | 9.2% (134 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 2.65 (95% interval 1.61 to 4.39) |
| Lift over matched organisations | 5.13 (95% interval 2.55 to 10.30) |
| Lead time (signal to tender) | median 694.0 days; middle half 355.5 to 1013.2; 98% at least 30 days ahead (n=40) |
| Real tenders in scope | 1652; caught 43 (2.6%); missed 1609 |
| Of those in Viran's dataset | 22 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 83 | 37% (31) | 1.9% (31 of 1652) | 3.03 |
| balanced | 90 | 80 | 50% (40) | 2.6% (43 of 1652) | 2.65 |
| wide | 270 | 73 | 60% (44) | 3.5% (58 of 1652) | 1.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 80 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 39% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.65 (95% interval 1.61 to 4.39) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.13 (95% interval 2.55 to 10.30) over a baseline of 9.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 694.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-05: before 48% (27 of 56), after 54% (13 of 24)

## Leakage
- Signals with any linked tender: 57. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 87.

## Out of time
- cut 2023-06-05: before 48% (27 of 56), after 54% (13 of 24). Holds.

## Organisations
- 38 organisations in the signals, 38 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 33 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-15: Universidade do Porto, Aquisição de serviços de limpeza e higienização para as instalações da Faculdade de Desporto da Universidade do Porto | Estimated timing for further notices: Previsivelmente janeiro de 2024. | parsed window 2024-01-01..2024-01-31 (month) (18533-2021). [source](https://ted.europa.eu/en/notice/-/detail/18533-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-04-15.  
  **Happened** 2023-10-24, 1012 days later: Universidade do Porto, Serviços de limpeza e higiene, para várias entidades da Universidade do Porto. [ted:644856-2023](https://ted.europa.eu/en/notice/-/detail/644856-2023)
- **Saw** 2021-11-09: Centro Hospitalar do Tâmega e Sousa, E. P. E., Prestação de Serviços de Seguros de Acidentes de Trabalho ao CHTS, EPE | Estimated timing for further notices: 01/11/2022 | parsed window 2022-11-01..2022-11-01 (date) (571385-2021). [source](https://ted.europa.eu/en/notice/-/detail/571385-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-01-30.  
  **Happened** 2022-10-26, 351 days later: Centro Hospitalar do Tâmega e Sousa, E. P. E., Prestação de Serviços de Seguros de Acidentes de Trabalho. [ted:591086-2022](https://ted.europa.eu/en/notice/-/detail/591086-2022)
- **Saw** 2022-01-24: Serviços Municipalizados de Electricidade Águas e Saneamento Câmara Municipal da Maia, PRESTACÃO DE SERVIÇOS DE COBRANÇA ATRAVÉS DE MULTIBANCO (SIBS), PELO PERÍODO DE 3 ANOS | Estimated timing for further notices: 19-01-2025 | parsed window 2025-01-19..2025-01-19 (date) (38407-2022). [source](https://ted.europa.eu/en/notice/-/detail/38407-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-04-19.  
  **Happened** 2025-02-03, 1106 days later: Serviços Municipalizados de Electricidade Águas e Saneamento Câmara Municipal da Maia, PRESTACÃO DE SERVIÇOS DE COBRANÇAS DE FATURAS DE ÁGUA, POR DÉBITO DIRETO E MULTIBANCO, PELO PERÍODO DE 3 ANOS,. [ted:73218-2025](https://ted.europa.eu/en/notice/-/detail/73218-2025)
- **Saw** 2022-02-25: Serviços Municipalizados de Electricidade Águas e Saneamento Câmara Municipal da Maia, FORNECIMENTO DE ENERGIA ELÉTRICA ÀS INSTALAÇÕES EM MÉDIA TENSÃO E BAIXA TENSÃO ESPECIAL E DE GÁS NATURAL AO REFEITÓRIO, PELO PRAZO DE 6 MESES | Estimated timing for further notices: 18-08-2022 | parsed window 2022-08-18..2022-08-18 (date) (100665-2022). [source](https://ted.europa.eu/en/notice/-/detail/100665-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-11-16.  
  **Happened** 2022-09-16, 203 days later: Serviços Municipalizados de Electricidade Águas e Saneamento Câmara Municipal da Maia, FORNECIMENTO DE ENERGIA ELÉTRICA ÀS INSTALAÇÕES EM MÉDIA TENSÃO E BAIXA TENSÃO ESPECIAL E DE GÁS NATURAL AO REFEITÓRIO, PELO PRAZO DE 12 MESES. [ted:504126-2022](https://ted.europa.eu/en/notice/-/detail/504126-2022)
- **Saw** 2023-07-17: Município de Estremoz, Fornecimento de Refeições Escolares a Alunos do Pré-Escolar e das Escolas do Ensino Básico (1º, 2º e 3º Ciclo) e Secundário durante os Anos Letivos de | Estimated timing for further notices: Julho de 2025 | parsed window 2025-07-01..2025-07-31 (month) (431252-2023). [source](https://ted.europa.eu/en/notice/-/detail/431252-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-05-19, 672 days later: Município de Estremoz, Fornecimento de Refeições Escolares a Alunos do Pré-Escolar e das Escolas do Ensino Básico (1º, 2º e 3º Ciclo) e Secundário durante os Anos Letivos de 2025/2026 e 2026/2027. [ted:319658-2025](https://ted.europa.eu/en/notice/-/detail/319658-2025)

Signals with no tender (false alarms): 2023-01-24 Centro Hospitalar do Tâmega e Sousa, E. P. E. (47626-2023); 2023-10-27 INESC - Instituto de Engenharia de Sistemas e Computadores (656288-2023); 2022-03-23 Serviços Municipalizados de Electricidade Águas e Saneamento Câmara Municipal da Maia (152375-2022).
Tenders with no signal (misses): [ted:825383-2026](https://ted.europa.eu/en/notice/-/detail/825383-2026) 2026-11-27; [ted:821023-2026](https://ted.europa.eu/en/notice/-/detail/821023-2026) 2026-11-26; [ted:818738-2026](https://ted.europa.eu/en/notice/-/detail/818738-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
