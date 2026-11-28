# contract-end-date-award-notices
- Events: /tmp/viran-b-data/endrule.json (script /tmp/viran-b-scripts/endrule.py), buyer name, ID and main CPV added from the local TED copy by publication number.
- events_complete=false: 3 result pages of the API query, not the whole register. The lead is building a full contract-end signal separately; this file only preserves the earlier sample.
- Date = publication date of the award notice; expected_date = stated end date (2025-03 to 2025-06 by construction).
- Earlier claim: median 199 days before the end; 111 of 200 with a new call. The earlier match used the buyer ID and any of the notice's CPVs at 5 digits; here it is buyer name and the main CPV only.
- Skeptic: many award notices are lots of one procedure (same buyer, same day), so the 200 are fewer independent contracts; a buyer that tenders the same CPV every year is a hit by routine.
- Bench (card written 16:59 UTC on 2026-11-28): DEAD. 200 of 200 signals scoreable; a matching tender followed 70% (139/200); same organisations on random days 67%; lift 1.04 (0.91 to 1.18); median lead 64.0 days. Difference from the earlier claim: earlier 'median 199 days before the end', no base rate; bench 70% (139/200) vs 67% on random days: no lift, and a fifth of the linked signals are not ahead of the tender.
