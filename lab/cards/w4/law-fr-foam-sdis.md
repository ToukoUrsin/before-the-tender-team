# DEAD: France: fire services and the PFHxA foam ban of 10 Apr 2026 (Regulation (EU) 2024/2462)

**Idea.** From 10 Apr 2026 public fire services may no longer use foams with PFHxA, so a fire service that has not bought foam concentrate for two years should tender for fluorine-free foam before that date.
**Rule.** If a French fire and rescue service has published no foam-concentrate call in the 24 months to 10 Apr 2025, expect one within 365 days (by the PFHxA ban of 10 Apr 2026).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** OFGL accounts of the SDIS (list of fire and rescue services) + Regulation (EU) 2024/2462

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.26, interval 0.10 to 0.70, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 91 in the file, 91 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.4%: 4 of 91 (95% interval 1.7% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 4.4%; n=91) |
| Baseline 2: matched organisations without the signal | 14% (17 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 0.26 (95% interval 0.10 to 0.70) |
| Lift over matched organisations | 0.33 (95% interval 0.12 to 0.93) |
| Lead time (signal to tender) | median 186.0 days; middle half 152.0 to 233.5; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 8; caught 5 (62%); missed 3 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 181 | 91 | 2.2% (2) | 38% (3 of 8) | 0.31 |
| balanced | 365 | 91 | 4.4% (4) | 62% (5 of 8) | 0.26 |
| wide | 590 | 0 | n/a (0) | 100% (8 of 8) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 91 scoreable signals (need 30)
- FAIL **hit rate**: 4.4%, 95% interval 1.7% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.26 (95% interval 0.10 to 0.70) over a baseline of 19%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.33 (95% interval 0.12 to 0.93) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 91 of 91 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 186.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-10: before 4.4% (4 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 6. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 91. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-10: before 4.4% (4 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 91 organisations in the signals, 91 found as buyers in the corpus (76 exact name, 11 by name inside name, 0 by key words, 4 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-10: SDIS ARDENNES, Fire and rescue service of Ardennes; no foam-concentrate call on BOAMP in the 24 months to 10 Apr 2025 (SIREN:280800012). [source](https://www.data.gouv.fr/datasets/comptes-des-sdis-2012-2025)  
  **Predicted** If a French fire and rescue service has published no foam-concentrate call in the 24 months to 10 Apr 2025, expect one within 365 days (by the PFHxA ban of 10 Apr 2026). Window closes 2026-04-10.  
  **Happened** 2025-10-06, 179 days later: S.D.I.S.08, Prestation de traitement d'émulseur fluoré pour les besoins du S.D.I.S.08. [BOAMP-25-110767](https://www.boamp.fr/pages/avis/?q=idweb:25-110767)
- **Saw** 2025-04-10: SDIS GARD, Fire and rescue service of Gard; no foam-concentrate call on BOAMP in the 24 months to 10 Apr 2025 (SIREN:283000016). [source](https://www.data.gouv.fr/datasets/comptes-des-sdis-2012-2025)  
  **Predicted** If a French fire and rescue service has published no foam-concentrate call in the 24 months to 10 Apr 2025, expect one within 365 days (by the PFHxA ban of 10 Apr 2026). Window closes 2026-04-10.  
  **Happened** 2025-06-20, 71 days later: SDIS du Gard (30), FOURNITURE D'ADDITIFS CHIMIQUES D'EXTINCTION ET D'ACCESSOIRES POUR LE SDIS 30. [ted:399684-2025](https://ted.europa.eu/en/notice/-/detail/399684-2025)
- **Saw** 2025-04-10: SDIS SARTHE, Fire and rescue service of Sarthe; no foam-concentrate call on BOAMP in the 24 months to 10 Apr 2025 (SIREN:287200265). [source](https://www.data.gouv.fr/datasets/comptes-des-sdis-2012-2025)  
  **Predicted** If a French fire and rescue service has published no foam-concentrate call in the 24 months to 10 Apr 2025, expect one within 365 days (by the PFHxA ban of 10 Apr 2026). Window closes 2026-04-10.  
  **Happened** 2025-10-20, 193 days later: Sdis de la Sarthe, Fourniture d'émulseurs synthétiques sans fluor et de mouillants moussants. [BOAMP-25-116573](https://www.boamp.fr/pages/avis/?q=idweb:25-116573)
- **Saw** 2025-04-10: SDIS MARNE, Fire and rescue service of Marne; no foam-concentrate call on BOAMP in the 24 months to 10 Apr 2025 (SIREN:285100012). [source](https://www.data.gouv.fr/datasets/comptes-des-sdis-2012-2025)  
  **Predicted** If a French fire and rescue service has published no foam-concentrate call in the 24 months to 10 Apr 2025, expect one within 365 days (by the PFHxA ban of 10 Apr 2026). Window closes 2026-04-10.  
  **Happened** 2026-03-31, 355 days later: SDIS51, PRESTATION DE TRAITEMENT D'EMULSEURS FLUORÉS. [BOAMP-26-33175](https://www.boamp.fr/pages/avis/?q=idweb:26-33175)

Signals with no tender (false alarms): 2025-04-10 SDIS AIN (SIREN:280112004); 2025-04-10 SDIS GERS (SIREN:283200012); 2025-04-10 SDIS PYRENEES-ORIENTALES (SIREN:286600010).
Tenders with no signal (misses): [ted:668439-2026](https://ted.europa.eu/en/notice/-/detail/668439-2026) 2026-09-29; [BOAMP-26-93281](https://www.boamp.fr/pages/avis/?q=idweb:26-93281) 2026-09-29; [BOAMP-26-87951](https://www.boamp.fr/pages/avis/?q=idweb:26-87951) 2026-09-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-06 to 2026-10-12; plus lab/corpus_extra/w4-law-fr-boamp-emulseur.jsonl (140 tenders). Thresholds: lab/bench.py, top of file.
