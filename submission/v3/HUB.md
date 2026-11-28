# Hub submission draft (Viran): NOT submitted

Hub limits: description 5,000 characters of plain text (blank line = paragraph, "- " = bullet), up to 5 screenshots with captions, links (Demo, Repo, Video, Slides, Other).

**Project name:** Tender Watch

**One-line pitch:** Two ways to find the public traces a purchase leaves before its tender, one test bench for every idea, and an agent that runs the survivors every day.

**Links:** Demo: https://api.maritime.sh/a/076286a2-b813-43a5-add9-098b3b0bf173 · Video: the three-minute film, to be linked · Slides or Other: the full report (v3/WRITEUP.pdf, also WRITEUP.html) and v3/proof_table.csv, to be hosted

**Screenshots:** files in v3/fig/, in this order
1. shot1.png, "A public purchase is decided long before its tender. Each of the first four steps leaves a public trace."
2. shot2.png, "The method: two ways to find a trace, and one bench that asks every idea the same five questions."
3. shot3.png, "Route A, a real pair: the same code in Italy's project register and in the tender published 239 days later."
4. shot4.png, "Each trace by how early it comes and how often a tender follows, with the bench's baseline beside it."
5. shot5.png, "Seen from orbit: forest, bare soil 18 days later, then the hospital. Its MRI and CT tenders came 28 months after the ground was cleared."

**Description (4682 characters):**

The problem
A public tender gives a supplier about 30 days, on a wish list someone else already wrote. The purchase was decided long before: someone needed it, someone found the money, someone approved it, someone put it in a plan. Each step leaves a public trace with a date. Viran asked for those traces, with proof, found by a method it can trust.

The method
Two ways to find a trace, and one bench that tests every idea.
- Route A, follow the code. Some countries give each funded project a code that later documents must quote, the tender included. A short script reads tender notices, keeps everything shaped like a code and counts the shapes. A shape that repeats thousands of times is a register. It found registers in nine countries without being told about any of them.
- Route B, who must say yes. Where there is no code we ask one question per country: who has to say yes before this purchase, and do they publish it? In Czechia it is a ministry commission, in Japan the city council.
- The bench. Every idea is a dated list of traces, scored against 2.1 million calls for tenders under one definition of a hit: a later call, in a different document, tied by the exact code or by the same organisation and a written rule. Two baselines: the same organisations on random days, and similar organisations with no trace. Six fixed pass marks.
110 ideas scored: 9 proven, 76 partial, 25 dead. The dead ones stay on the list.

Proven (median days early, share followed by a tender)
- Italy, project codes for building works: 202 days, 19% of 2,901 codes.
- Italy, lines in buyers' purchase programmes: 152 days, 15%.
- United Kingdom, pipeline notices: 142 days, 14%.
- The buyer states when its next tender comes: 357 days, 66% against 41% on random days.
- A market consultation: 86.5 days, 65% against 40%.

Viran's own ideas on the bench
- A contract's end date, as first written: 71% against 60% on random days. Weak. Tightened to the same object and to contracts that cannot be renewed: 32% against 21%, proven. The knob is the window: narrow gives 1.71 times the random days, wide gives 1.34.
- A donation or grant, matched by buyer: dead, 98% against 98%. Money works as a trace when it carries a code.
- Cancelled tenders, asked for on the call: 32% are back within 180 days, against 10%. Partial, because the median warning is 25 days.

Strong, with one pass mark missed
- Spain, research equipment grants: 58% of the 2021 list, 340 days.
- Czechia, ministry device commission: 50% within a year, against 39% on random days and 5% at similar hospitals.
- Japan, city hospital budgets: 58% against 11%. Draft specifications: 90%.

We audited ourselves
Before the bench, a third run was told to break our numbers. It opened both ends of 80 random pairs again: 54 hold, 25 fail. It killed the cyber attack trace. Of 2,577 rows in the proof table, 1,897 pass a strict test on both ends. The rows that fail are marked in the table, not removed.

Finland: every trace against every tender
Seven kinds of trace, scored against all 95,465 tenders on the national portal. Together they announce 18.1% of the tenders since 2025, a median 194 days ahead. For medical supplies and devices it is 37.9%.

Construction is next
One new building sets off a chain of tenders. The building clock puts every public step on one time line, from the loan decision to the last furniture tender. A free yearly air photo, read by a vision model, gives the stage of the building. At 5 hospitals, 32 of 32 imaging tenders came after the frame was up. A photo showing a frame or a closed roof was followed by a tender naming the building within a year in 11 of 15 cases, against 1 of 19 for an untouched plot. The tender to build is the clearer first sign. The picture is a free progress clock.

On Viran's own data
Of 8,615 tenders, 545 came with a prior notice. Our rules flag 607 more, a median 111 days early. 206 of those come from a register outside the tender portal, a median 468 days early. 376 come only from the buyer's own failed tender.

What a supplier gets
Tender Watch, an agent on Maritime, holds 5,281 open predictions and checks six tender portals every day. Each row names the buyer, the thing, the trace, its hit rate and the source link. A new idea can be put on the bench with one command.

What is AI about it
AI coding agents (Claude Code) did the research, the scraping and the measuring, and a second and a third run checked them. No model decides a prediction: a rule fires when a register gains a line.

What is next
Forward hits. Every prediction was registered on 28 November 2026. Tenders that appear after that date are counted apart from the tests on the past.
