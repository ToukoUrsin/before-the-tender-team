# PARTIAL: Portugal: the buyer closes a works contract (empreitada) in BASE as terminated

**Idea.** When a buyer terminates a contract before it is performed, the need is still there and the buyer must buy the same object again.
**Rule.** If a Portuguese buyer closes a works contract (empreitada) in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same works within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Portal BASE (IMPIC), open data 'Contratos de 2012 a 2026', field tipoFimContrato = 'Resolução do Contrato' or 'Revogação do Contrato', with dataFechoContrato

**Verdict: PARTIAL.** fails: signal dates are public dates (125 of 125 dates are estimates and the file does not say how late the real public day can be (limit 10%)); fails: holds after the cut date (cut 2025-03-31: before 57% (23 of 40), after 47% (8 of 17))

| | |
|---|---|
| Signals | 125 in the file, 57 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 31 of 57 (95% interval 42% to 67%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 54%; n=57) |
| Baseline 2: matched organisations without the signal | 1.1% (264 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 2.09 (95% interval 1.28 to 3.43) |
| Lift over matched organisations | 28.64 (95% interval 4.43 to 185.05) |
| Lead time (signal to tender) | median 126.0 days; middle half 46.5 to 191.5; 77% at least 30 days ahead (n=31) |
| Real tenders in scope | 23030; caught 58 (0.2%); missed 22972 |
| Of those in Viran's dataset | 78 in scope, 0 caught |

## What to tune: how the contract ended and how it was first awarded
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["termination, contract first awarded by open competition"] | 52 | 58% (30) | 0.2% (56 of 23030) | 2.02 |
| balanced | ["termination, contract first awarded by open competition", "termination, other procedure (framework call-off, direct award)"] | 57 | 54% (31) | 0.2% (58 of 23030) | 2.09 |
| wide | ["termination, contract first awarded by open competition", "termination, other procedure (framework call-off, direct award)", "ended by mutual agreement (revoga\u00e7\u00e3o)"] | 95 | 47% (45) | 0.4% (86 of 23030) | 1.83 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 57 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 42% to 67% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.09 (95% interval 1.28 to 3.43) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 28.64 (95% interval 4.43 to 185.05) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- FAIL **signal dates are public dates**: 125 of 125 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-03-31: before 57% (23 of 40), after 47% (8 of 17)

## Leakage
- Signals with any linked tender: 50. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.2%). Signals dated by an archive copy or an estimate: 125. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-31: before 57% (23 of 40), after 47% (8 of 17). Does not hold.

## Organisations
- 98 organisations in the signals, 91 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 79 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-08: Unidade Local de Saúde do Nordeste, EPE, BASE: Unidade Local de Saúde do Nordeste, EPE closed the contract "51210009 - Eficiência Energética na Unidade Hospitalar de Bragança e Unidade Hospitalar de Macedo de Cavaleiro" with NRG - Sistemas de Energias Renováveis (NIF 509220401) as 'Resolução do Contrato' on 2023-03-08 (contract value 27000 (BASE-8286374). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=8286374)  
  **Predicted** If a Portuguese buyer closes a works contract (empreitada) in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same works within 365 days. Window closes 2024-03-07.  
  **Happened** 2023-03-23, 15 days later: Unidade Local de Saúde do Nordeste, EPE, 58230004 - Empreitada de Eficiência Energética - Fornecimento e instalação de bombas circuladoras nas três Unidade Hospitalares da ULSNE. [basept:4644/2023](https://dre.pt/application/file/210546166)
- **Saw** 2024-08-21: Município de Montemor-o-Velho, BASE: Município de Montemor-o-Velho closed the contract "execução da empreitada “Reabilitação Urbana em ARU – Reabilitação do Edifício Letra – PARU 2”" with Cadimarte, S.A. (NIF 502341165) as 'Resolução do Contrato' on 2024-08-21 (contract value 673500 EUR, Concurso público, signed 2023-08-08); buye (BASE-10337409). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10337409)  
  **Predicted** If a Portuguese buyer closes a works contract (empreitada) in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same works within 365 days. Window closes 2025-08-21.  
  **Happened** 2024-10-01, 41 days later: Município de Montemor-o-Velho, Reabilitação Urbana em ARU - Reabilitação do Edifício Letra - PARU 2  Conclusão dos Trabalhos. [basept:20377/2024](https://files.diariodarepublica.pt/cp_hora/2024/10/190/418180478.pdf)
- **Saw** 2024-11-06: Município de Chaves, BASE: Município de Chaves closed the contract "Ampliação e Requalificação do Miradouro de São Lourenço" with Sigmacometa, Lda. (NIF 513337920) as 'Resolução do Contrato' on 2024-11-06 (contract value 145673 EUR, Concurso público, signed 2023-08-29); buyer's note: | Resolução do contrato (BASE-10212051). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10212051)  
  **Predicted** If a Portuguese buyer closes a works contract (empreitada) in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same works within 365 days. Window closes 2025-11-06.  
  **Happened** 2025-03-12, 126 days later: Município de Chaves, Ampliação e Requalificação do Miradouro de São Lourenço. [basept:6241/2025](https://files.diariodarepublica.pt/cp_hora/2025/03/050/418799773.pdf)
- **Saw** 2025-02-04: Associação Fomento Amarense, BASE: Associação Fomento Amarense closed the contract "Empreitada de Construção da Creche - AFA" with CRISMAGA, LDA (NIF 513745343) as 'Resolução do Contrato' on 2025-02-04 (contract value 1182230 EUR, Concurso público, signed 2023-04-12); buyer's note: | compatibilização de soluções técnicas em fas (BASE-9925589). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=9925589)  
  **Predicted** If a Portuguese buyer closes a works contract (empreitada) in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same works within 365 days. Window closes 2026-02-04.  
  **Happened** 2025-10-17, 255 days later: Associação Fomento Amarense, Conclusão da Empreitada de Construção da Creche da AFA. [basept:27436/2025](https://files.diariodarepublica.pt/cp_hora/2025/10/201/419671689.pdf)
- **Saw** 2025-08-26: Município de Marco de Canaveses, BASE: Município de Marco de Canaveses closed the contract "ADAPTAÇAO DE EDIFICIOS ESCOLARES PARA HABITAÇAO SOCIAL III" with CRISMAGA, S.A (NIF 513745343) as 'Resolução do Contrato' on 2025-08-26 (contract value 230255 EUR, Concurso público, signed 2024-10-10); buyer's note: Resolução Sancionatória | (BASE-10985563). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10985563)  
  **Predicted** If a Portuguese buyer closes a works contract (empreitada) in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same works within 365 days. Window closes 2026-08-26.  
  **Happened** 2026-02-25, 183 days later: Município de Marco de Canaveses, Adaptação de Edifícios Escolares para Habitação Social - Antiga Junta de Freguesia do Torrão e JI da Légua. [basept:4504/2026](https://files.diariodarepublica.pt/cp_hora/2026/02/039/419952121.pdf)

Signals with no tender (false alarms): 2023-03-28 Freguesia de Febres (BASE-7573405); 2023-12-22 Município de Vila Nova de Gaia (BASE-7759723); 2025-03-31 Secretaria-Geral do Ministério do Trabalho, Solidariedade e Segurança Social (BASE-10981127).
Tenders with no signal (misses): [basept:27719/2026](https://files.diariodarepublica.pt/cp_hora/2026/11/226/419978150.pdf) 2026-11-20; [basept:27749/2026](https://files.diariodarepublica.pt/cp_hora/2026/11/226/419978184.pdf) 2026-11-20; [basept:27734/2026](https://files.diariodarepublica.pt/cp_hora/2026/11/226/419978163.pdf) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-20; plus lab/corpus_extra/w4frt-pt-base-anuncios.jsonl (105055 tenders). Thresholds: lab/bench.py, top of file.
