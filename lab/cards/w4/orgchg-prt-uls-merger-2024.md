# DEAD: Portugal: hospitals and health centres merged into 39 local health units on 1 January 2024

**Idea.** When hospitals and primary care are merged into one body, the new body re-tenders the merged contracts in a wave.
**Rule.** If the government approves merging a hospital into a new local health unit, expect a call for tenders from that body in each purchasing category within 12 months of the merger day.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Portuguese Government, communique of the Council of Ministers of 14 September 2023 (decree-law later published as Decreto-Lei 102/2023)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.99, interval 0.82 to 1.19, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 434 in the file, 434 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 149 of 434 (95% interval 30% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 34%; n=434) |
| Baseline 2: matched organisations without the signal | 41% (88 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 0.99 (95% interval 0.82 to 1.19) |
| Lift over matched organisations | 0.85 (95% interval 0.71 to 1.00) |
| Lead time (signal to tender) | median 123.0 days; middle half 49.0 to 204.0; 87% at least 30 days ahead (n=149) |
| Real tenders in scope | 3466; caught 818 (24%); missed 2648 |
| Of those in Viran's dataset | 70 in scope, 3 caught |

## What to tune: how long we wait after the government decision (merger day is day 109)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 290 | 434 | 30% (132) | 15% (529 of 3466) | 1.10 |
| balanced | 474 | 434 | 34% (149) | 24% (818 of 3466) | 0.99 |
| wide | 840 | 434 | 47% (203) | 52% (1808 of 3466) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 434 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 30% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.82 to 1.19) over a baseline of 35%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.85 (95% interval 0.71 to 1.00) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-14: before 34% (149 of 434), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 259. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-14: before 34% (149 of 434), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 31 organisations in the signals, 31 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 25 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-14: Unidade Local de Saúde do Baixo Mondego, EPE, Council of Ministers approves the decree-law merging hospitals, hospital centres and health-centre groups into local health units (ULS) from 1 January 2024; category: cleaning and waste (506361527-90). [source](https://portugal.gov.pt/gc23/governo/comunicados-do-conselho-de-ministros/575)  
  **Predicted** If the government approves merging a hospital into a new local health unit, expect a call for tenders from that body in each purchasing category within 12 months of the merger day. Window closes 2024-12-31.  
  **Happened** 2024-01-15, 123 days later: Unidade Local de Saúde do Baixo Mondego, EPE, Serviços de Higiene e Limpeza. [ted:24263-2024](https://ted.europa.eu/en/notice/-/detail/24263-2024)
- **Saw** 2023-09-14: Unidade Local de Saúde do Algarve, EPE, Council of Ministers approves the decree-law merging hospitals, hospital centres and health-centre groups into local health units (ULS) from 1 January 2024; category: medical equipment and supplies (510745997-33). [source](https://portugal.gov.pt/gc23/governo/comunicados-do-conselho-de-ministros/575)  
  **Predicted** If the government approves merging a hospital into a new local health unit, expect a call for tenders from that body in each purchasing category within 12 months of the merger day. Window closes 2024-12-31.  
  **Happened** 2023-11-02, 49 days later: Unidade Local de Saúde do Algarve, EPE, Aquisição de Contentores. [v:base_pt:PT:417019423](https://dre.pt/application/file/223702057) (in Viran's dataset)
- **Saw** 2023-09-14: Unidade Local de Saúde de Coimbra, EPE, Council of Ministers approves the decree-law merging hospitals, hospital centres and health-centre groups into local health units (ULS) from 1 January 2024; category: software (510103448-48). [source](https://portugal.gov.pt/gc23/governo/comunicados-do-conselho-de-ministros/575)  
  **Predicted** If the government approves merging a hospital into a new local health unit, expect a call for tenders from that body in each purchasing category within 12 months of the merger day. Window closes 2024-12-31.  
  **Happened** 2024-04-05, 204 days later: SPMS - Serviços Partilhados do Ministério da Saúde, E. P. E., LOT-0001. [ted:201316-2024](https://ted.europa.eu/en/notice/-/detail/201316-2024)
- **Saw** 2023-09-14: Unidade Local de Saúde do Médio Ave, EPE, Council of Ministers approves the decree-law merging hospitals, hospital centres and health-centre groups into local health units (ULS) from 1 January 2024; category: health services (508093937-85). [source](https://portugal.gov.pt/gc23/governo/comunicados-do-conselho-de-ministros/575)  
  **Predicted** If the government approves merging a hospital into a new local health unit, expect a call for tenders from that body in each purchasing category within 12 months of the merger day. Window closes 2024-12-31.  
  **Happened** 2023-10-04, 20 days later: Centro Hospitalar do Médio Ave, E. P. E., Prestação de serviços médicos de imagiologia. [ted:598672-2023](https://ted.europa.eu/en/notice/-/detail/598672-2023)
- **Saw** 2023-09-14: Unidade Local de Saúde do Algarve, EPE, Council of Ministers approves the decree-law merging hospitals, hospital centres and health-centre groups into local health units (ULS) from 1 January 2024; category: vehicles (510745997-34). [source](https://portugal.gov.pt/gc23/governo/comunicados-do-conselho-de-ministros/575)  
  **Predicted** If the government approves merging a hospital into a new local health unit, expect a call for tenders from that body in each purchasing category within 12 months of the merger day. Window closes 2024-12-31.  
  **Happened** 2024-08-06, 327 days later: Unidade Local de Saúde do Algarve, E. P. E., CONCURSO PÚBLICO INTERNACIONAL N.º 18/2622/2024 - PRESTAÇÃO DE SERVIÇOS DE TRANSPORTE DE DOENTES EM AMBULÂNCIA (AVENÇA). [ted:473693-2024](https://ted.europa.eu/en/notice/-/detail/473693-2024)

Signals with no tender (false alarms): 2023-09-14 Unidade Local de Saúde da Lezíria, EPE (506361462-38); 2023-09-14 Unidade Local de Saúde do Médio Tejo, EPE (506361608-09); 2023-09-14 Unidade Local de Saúde de Viseu Dão-Lafões, EPE (509822940-85).
Tenders with no signal (misses): [ted:826582-2026](https://ted.europa.eu/en/notice/-/detail/826582-2026) 2026-11-27; [ted:827180-2026](https://ted.europa.eu/en/notice/-/detail/827180-2026) 2026-11-27; [ted:827326-2026](https://ted.europa.eu/en/notice/-/detail/827326-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
