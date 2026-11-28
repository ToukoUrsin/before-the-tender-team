# Signal Lab status

## The page: URL parameters (work since 17:00 UTC, 28 Nov)

Page file: `hackathon/lab/site/index.html` (one self-contained file; fonts and data inside; rebuild with `python3 lab/build_site.py`).

- `?embed=1`: no own header, no "how the bench decides" block, no footer. Only the filter row and the cards. For an iframe in the Stage.
- `?card=<trace id>`: shows only that card, opened, with its tuning slider. The trace id is the file name in `lab/cards/` without `.json`, for example `?card=winners-curse-no-winner`. Several ids separated by commas show several cards; the first is opened.
- `?knob=cautious|balanced|wide`: with `?card=`, puts that card's slider on the setting. `?proof=0` leaves the proof section closed.
- `?idea=<key>`: one fresh idea: a banner with what the bench found, then its cards in order. Keys: `contract-end`, `donation-grant`, `market-consultation`, `four-year`, `hospital-works`, `cancelled`, `prior-notice` (file `lab/fresh_ideas.json`).
- `?verdict=PROVEN|PARTIAL|DEAD|fresh`, `?demand=retender|new`, `?sort=verdict|lead|hit|lift`: preset the filter row.
- They combine: `index.html?embed=1&card=cancelled-tenders-same-object&knob=cautious`, `index.html?embed=1&idea=contract-end`.

## What exists

| Piece | Where | Run |
|---|---|---|
| The bench | `lab/bench.py` (thresholds at the top) | `python3 lab/bench.py SIGNAL.json` |
| All signal files | `lab/signals/existing/` (traces), `lab/signals/fresh/` (fresh ideas), format in `lab/SCHEMA.md` | `bash lab/run_all.sh 2` scores the stale ones |
| Verdict cards | `lab/cards/<id>.json` and `.md`, one line each in `lab/cards/_summary.txt` | |
| Differences from earlier figures | `lab/DIFFS.md` | `python3 lab/report.py` |
| Plain-language page for the report | `signals/proof/w3-signal-lab.md` | `python3 lab/report.py` |
| The page | `lab/site/index.html`, screenshots in `lab/shots/` | `python3 lab/build_site.py` |
| The finder | `lab/find.py` (code shapes; who must approve), notes in `lab/notes/find.md` | `python3 lab/find.py shapes --country ITA` |
| Test one idea | `lab/test_idea.py` (the chat command "test: IDEA") | `python3 lab/test_idea.py "sentence" list.csv` |
| How to add it to Tender Watch | `lab/INTEGRATE.md` (nothing deployed) | |

## Log

- 16:25 UTC, 28 Nov: first cards out of the bench (cyber attacks, Spain 2024 grant list, Italy project codes). Deadline for first cards was 19:30.
- 16:30 UTC: tender corpus extended back to January 2021 (4,720,359 notices, 2,120,847 calls), so the Spain 2021 list and four-year cycles can be scored.
- 16:36 UTC: first full batch over 74 existing traces and 8 fresh grant files.
- 16:50 UTC: bench tightened after the first batch (baselines leave out the signal's own notice and procedure; code joins are checked against earlier tender calls only; DEAD needs at least 10 scoreable signals).
- 17:00 UTC: page, report generator and proof file exist and are rebuilt from the cards. Estimated dates are now scored at their latest possible day.
- 17:20 UTC: batch 4 done at 2 jobs x 8 threads. lab/find.py and 42 converted traces delivered by the two helper agents. Cancelled tenders (Viran's ask on the call) and prior information notices added as fresh ideas.
- 17:35 UTC: bench change, applied to every card: a random day is used for the baseline only if its window lies outside the signal's own window. Reason: the construction chain (36-month window in a 6-year tender history) showed that overlapping random windows count the very tender the signal predicts, so the lift was capped near 1 by construction. Effects seen on the test cards: cancelled tenders, same object, lift 2.5 to 3.3; market consultation 1.44 to 1.62; hospital works then imaging 1.04 to 1.11; a window too long to compare now gets "no baseline" and cannot pass. Contract-end files rebuilt to keep only awards whose own call is identifiable, so the original call is never counted as the re-tender. Full re-run started 17:37.
- 17:35 UTC: Finnish construction chain (the construction lane's list of named buildings, all Hilma calls from 2021 as the tender side) scored as `fi-construction-chain-fit-out`.
- 18:02 UTC: full re-run done, no failures. 110 traces and fresh-idea files under the single definition: 9 proven, 76 partial, 25 dead (cyber attacks dead, as the audit found). Seven fresh ideas: market consultation and prior information notices proven; contract end dates partial as first written, proven when tightened to the same object near a stated end date without renewals (lift 1.52, tuning table 1.71 / 1.52 / 1.34); cancelled tenders partial (lift 3.33, fails only the 30-day lead); hospital works then imaging partial; donations and grants dead; four-year cycle dead.
- 18:06 UTC: page, proof file (`signals/proof/w3-signal-lab.md`), DIFFS.md rebuilt from the final cards; five screenshots in `lab/shots/`. Final.
