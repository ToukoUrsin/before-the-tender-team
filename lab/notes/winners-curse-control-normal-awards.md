# winners-curse-control-normal-awards
- Control arm of winners-curse-no-winner, not a signal. Events: linked.parquet rows with grp='normal'.
- How the control was drawn (signals/proof/winners-curse/features.py, link.py): from the same TED result notices of Viran's sample; a notice is 'normal' when no lot is without winner, no lot got a single tender, and winning price / estimate is 0.6 to 1.1. Not a random draw and not matched on CPV or country; it needs eForms bid counts and an estimate, so it skews to buyers who fill those fields.
- 660 notices, 362 by 2026-08-28. Earlier figure: 17/362 = 4.7% strict, 30.4% loose.
- Same rule fields as the signal file so the two cards are directly comparable.
- Bench (card written 16:59 UTC on 2026-11-28): PARTIAL. 353 of 660 signals scoreable; a matching tender followed 4.0% (14/353); same organisations on random days 3.7%; lift 1.06 (0.51 to 2.19); median lead 15.5 days. Difference from the earlier claim: this is the control group (earlier 17/362 = 4.7%); bench 4.0% (14/353) vs 3.7% on random days. Compare with winners-curse-no-winner, do not read it as a signal.
