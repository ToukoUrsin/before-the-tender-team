# Things to pick up

None of this blocks the submission. Each one makes it stronger or makes us better at answering questions. Take what fits your time, write your name next to it in a commit so two of us do not do the same one.

Setup for anything that runs code is in the [README](README.md#test-an-idea-yourself).

## 1. Benchmark your own algorithm (dang)

Export what your algorithm flags as a CSV (date, org, country, url; every signal, also the misses) and run it through the bench, as in the README. One card per rule. If it comes out PROVEN or PARTIAL with a real lift, it is a new row on our list from a second, independent method, which is a good thing to be able to say.

Done when: the card is in `lab/cards/`, the signal file in `lab/signals/team/`, RESULTS.md rebuilt.

## 2. Know the project well enough to answer for it

Read the README list in order, then `deck/QA.md` twice. Then write into `team/questions.md` every question you would ask as a judge that the files do not answer. Those are the gaps.

Done when: you can explain Route A, Route B and the bench without notes, and `team/questions.md` holds your open questions.

## 3. Check proof pairs by hand

Proof is 10 of the 30 points, and judges will open links. `submission/v3/proof_table.csv` has 2,577 pairs (signal, then tender). Our own audit opened 80 at random: 23 held exactly, 31 had a wrong detail, 25 failed. A human opening the links is the best check we have.

Start with the pairs named in `deck/NOTES.md` (they are on screen), then rows with `strict_pass` = yes for families that are in the deck. For each: does the signal link open, is its date right, does the tender link open, is its date right, is it the same purchase? Write one line per pair in `team/checks.csv`.

Done when: every pair shown in the deck has a line, plus as many others as you have time for. Tell Touko at once if a pair on screen fails.

## 4. Add a country to the code finder (Route A)

Viran loved the code. "Does it work in country X?" is the obvious next question. The finder has run for Italy, Spain, Finland and Sweden (`lab/candidates/shapes-*.json`).

```bash
python3 lab/find.py shapes --country NLD --top 15      # any ISO code: FRA DEU POL NLD NOR DNK BEL AUT PRT ROU ...
```

It prints the code shapes that repeat across that country's notices, with example codes and links. The script cannot do the human part: open the examples, work out who issues the code (a grant register? an investment register? only the buyer's own file number?) and whether that register is public **before** the tender. Good signs in the table: many buyers, high `ahead`, low `early`. When a shape looks real:

```bash
python3 lab/find.py shapes --country NLD --emit '<shape or prefix>'
python3 lab/bench.py lab/signals/candidates/<the file it names>.json
```

Write what you found in `team/countries.md`: country, shape, who issues it, register link, verdict. "This shape is only the buyer's own numbering" is also a result: write it down.

## 5. Fill a gap in "who must say yes" (Route B)

```bash
python3 lab/find.py approvals --list                       # coverage per country and step
python3 lab/find.py approvals --country NLD --buyer hospital
```

Most cells are "not checked" or "generic: not verified for this country". Pick a country whose language you read and one buyer type. Find the real body that funds, approves or plans a purchase before the tender, and the public page where its decisions appear with dates. Note it in `team/approvals.md` with the link. If the page lists dated decisions, turn 30 or more of them into a CSV and test it (README).

## 6. Test one idea from the catalogue

`SIGNALS.md` lists several hundred ideas from the first day. Only those marked **[case]** have one real dated pair, and most were never put through the bench. First see what is already scored:

```bash
python3 lab/test_idea.py --find "incumbent bankruptcy"
```

Then pick one where a public list of dated events exists (a register, a court list, a regulator's decisions), collect the full list, and test it. A clean DEAD is as useful to us as a PROVEN: it shows the bench is honest.

## Already done or in hand, no need to repeat

Contract end dates, cancelled tenders, tenders with no winner, prior information notices, market consultations, donations and grants, four-year cycles, Italian and Spanish codes, the construction chain in Finland. See RESULTS.md.
