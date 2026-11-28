# incumbent-distress-bankruptcy
- Events: /bulk2/runs/prompthack-viran/work/incumbent-distress/fi_pairs.csv (243 award/winner pairs, built by signals/proof/incumbent-distress/analyse_fi.py from PRH all_companies_20261127.zip and Finnish TED result notices), rows with event=KONK, grouped by award notice and entry date.
- Date = PRH registration date of the bankruptcy entry. event.id = TED number of the award notice whose contract is at risk (context, not the signal itself).
- Earlier claim: no lift. 45% followed vs 62% for the same test a year earlier (n=60); the earlier window was -30..+180 days and required a full window.
- Skeptic: most events are one of many winners in multi-supplier frameworks (Kela rehabilitation, transport pools); only 7 sole-winner bankruptcies had a full window. Replacements often go below the EU threshold. The knob turns on the number of winners.
- Winner names are left out on purpose (some small firms carry a person's name); the business ID is in event.text and the URL.
- Norway (Brønnøysund, 16 companies) is not converted: only already-matched cases from Viran's sample exist, no forward list.
- Bench (card written 16:55 UTC on 2026-11-28): PARTIAL. 18 of 119 signals scoreable; a matching tender followed 67% (12/18); same organisations on random days 47%; lift 1.40 (0.78 to 2.49); median lead 80.0 days. Difference from the earlier claim: earlier 45% vs 62% placebo (no effect); bench 67% (12/18) vs 47% on random days at the balanced setting (sole or 2-3 winners), lift 1.40 with an interval that includes 1; too few signals.
