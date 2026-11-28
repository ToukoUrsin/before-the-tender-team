# care-queues-fi-supervisor-orders
- Events: the county sets ORDERED_2403 and FINED_2510 typed into /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/care-queues/rate_fi.py (the earlier rate test), with official county names added by me.
- Date = press date of the round (2024-03-20, 2025-10-09). event.url is the supervisor's site, not the single decision: the earlier run did not save a URL per county.
- Earlier claim: no lift. Fined vs not fined and after vs before showed the same share of counties with a care-purchase notice (rate_fi.py prints the counts; they are not in a saved file).
- Outcome uses the earlier script's care-wording regex on notices with CPV 851/852. Almost every county buys some care every year, so a high hit rate here is the base rate, not an effect; compare with the bench baseline.
- The 3 matched pairs of the proof table are in care-queues-pairs.
- Bench (card written 16:58 UTC on 2026-11-28): DEAD. 26 of 26 signals scoreable; a matching tender followed 96% (25/26); same organisations on random days 77%; lift 1.24 (0.98 to 1.56); median lead 48.0 days. Difference from the earlier claim: earlier 'no more after than before'; bench 96% (25/26) vs 77% on random days (lift 1.24): agrees, the base rate leaves no room for an effect.
