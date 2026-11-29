# PARTIAL: France: a contract-register modification that gives the buyer's own reorganisation as the reason

**Idea.** The same sentence as in the TED bridge signal, looked for where French buyers record contract changes: the national contract register (DECP). A buyer that prolongs or tops up a contract 'because of' its merger, pooling or transfer of the task has told the market that the joint tender is still to come.
**Rule.** If a French buyer publishes a modification in the national contract register that prolongs or tops up a service or supply contract (not an IT system) and gives its own merger, pooling or transfer of the task as the reason, expect an open call from the same buyer or the successor named in the reason for the same object within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Données essentielles de la commande publique (DECP), consolidated files on data.gouv.fr: field objetModification of the contract modifications

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: enough signals (3 scoreable signals (need 30)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: holds after the cut date (cut 2022-09-29: before 50% (1 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 4 in the file, 3 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 2 of 3 (95% interval 21% to 94%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 356.0 days; middle half 187.5 to 524.5; 50% at least 30 days ahead (n=2) |
| Real tenders in scope | 477; caught 7 (1.5%); missed 470 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: what kind of contract was prolonged or topped up
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["service or maintenance contract"] | 1 | 100% (1) | 1.1% (5 of 477) | n/a |
| balanced | ["service or maintenance contract", "supply contract"] | 3 | 67% (2) | 1.5% (7 of 477) | n/a |
| wide | ["service or maintenance contract", "supply contract", "IT system"] | 4 | 75% (3) | 1.7% (8 of 477) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- FAIL **enough signals**: 3 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 21% to 94% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 356.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-09-29: before 50% (1 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-09-29: before 50% (1 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 4 organisations in the signals, 4 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 3 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-22: Commune Le Pradet, Contract modification in the DECP register justified by the buyer's own reorganisation: Food supplies for the municipal sites, lot 1 general groceries: first period prolonged from 12 to 17 months because the commune joins the inter-municipal purchasing syndicate (Fournitures de denrées alimentaires  (21830098600013/202114AO01/MODIFICATION-2022-08-22). [source](https://static.data.gouv.fr/resources/donnees-essentielles-de-la-commande-publique-fichiers-consolides/20260808-022147/decp-2019.json)  
  **Predicted** If a French buyer publishes a modification in the national contract register that prolongs or tops up a service or supply contract (not an IT system) and gives its own merger, pooling or transfer of the task as the reason, expect an open call from the same buyer or the successor named in the reason for the same object within 730 days. Window closes 2024-08-21.  
  **Happened** 2024-07-15, 693 days later: SIVAAD (83), FOURNITURES DE DENREES ALIMENTAIRES ISSUES DE L'AGRICULTURE CONVENTIONNELLE, BIOLOGIQUES, CIRCUITS COURTS ET DIRECTS PRODUCTEURS. [boamp:24-82880](https://www.boamp.fr/pages/avis/?q=idweb:%2224-82880%22)
- **Saw** 2024-01-30: Communauté de communes des Sources du Lac d'Annecy, Contract modification in the DECP register justified by the buyer's own reorganisation: Waste collection centre, transport and treatment of waste: services added while waiting for the inter-municipal syndicate to take over the task (« Déchèterie. Transport et traitement de déchets. ») (24740077300096/2023D3SDECL1/MODIFICATION-2024-01-30). [source](https://static.data.gouv.fr/resources/donnees-essentielles-de-la-commande-publique-fichiers-consolides/20260908-161119/decp-global.json)  
  **Predicted** If a French buyer publishes a modification in the national contract register that prolongs or tops up a service or supply contract (not an IT system) and gives its own merger, pooling or transfer of the task as the reason, expect an open call from the same buyer or the successor named in the reason for the same object within 730 days. Window closes 2026-01-29.  
  **Happened** 2024-02-18, 19 days later: Syndicat Mixte du Lac d'Annecy, Transport de déchets issus du territoire de la Communauté de Communes des Sources du Lac d'Annecy. [boamp:24-20168](https://www.boamp.fr/pages/avis/?q=idweb:%2224-20168%22)

Signals with no tender (false alarms): 2022-09-29 Allier Habitat (public housing office) (27030002300065/202201401/MODIFICATION-2022-09-29).
Tenders with no signal (misses): [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27; [ted:825588-2026](https://ted.europa.eu/en/notice/-/detail/825588-2026) 2026-11-27; [boamp:26-114730](https://www.boamp.fr/pages/avis/?q=idweb:%2226-114730%22) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4oc-fr-boamp-register-buyers.jsonl (585 tenders). Thresholds: lab/bench.py, top of file.
