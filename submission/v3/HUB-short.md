# Short hub entry for the Viran write-up (draft, NOT submitted)

Hub form, read live on 29 Nov 2026 12:06 EET (prompthack.aaltoes.com/hackathon-05/team/project):
- Each challenge has its own write-up (or one shared, a switch). The Viran one is empty. The Atenos one has the title "Foresight Atenos" and a Repo link.
- Project name: 80 characters. One-line pitch: 140. Description: 5,000, plain text, blank line = paragraph, "- " = bullet.
- The hub's outline: the problem, what you built, how it works and what's AI about it, what's next.
- Team photo. Up to 5 screenshots, the first is the cover, a one-line caption each.
- Links: Demo, Video, Slides, Other, Repo (label 40 characters). No file hosting: slides must be a link.
- Maritime: a separate note on My team, 1,500 characters. Timing request: 500.
- Editable after submitting; partners see the 15:00 version. Public on the hub by default.

**Project name:** Tender Watch

**One-line pitch (118 of 140):** We read what a buyer publishes before the tender. 1,633 signals took one test, 382 passed, and the forecast is sealed.

**Description (3687 of 5,000):**

The problem
A tender gives a supplier about 30 days. The purchase started years earlier and left public records with dates. Nobody reads them as a warning.

What we built
A way to find those records, and one test each of them has to pass. 1,633 signals tested: 382 pass, 982 pass partly, 269 are dead.

The one you had not seen: the project code
Italy gives every funded project a code in an open register, and the tender has to quote it.
- 20 February 2026: code C14D25002890007 shows in the register. Furniture for a school in Leverano.
- 9 October 2026: the tender, TED 698049-2026. Its title ends "CUP: C14D25002890007". 231 days later.

For large building works a tender followed 19% of 2,901 codes, a median 202 days early. A 15-character code does not match by chance. We did not know Italy had this. A script that looks for code shapes repeating across tender notices found it. The same script, plus one agent reading national portals, found such registers in 9 countries.

Four more that passed
- Poland, the health ministry's funding list: 37% of listed hospital projects were tendered within a year. Similar hospitals not on the list: 12%.
- Finland, a design tender for a named building: the building tender followed 25% of the time, 8.6% by chance, a median 326 days early.
- Spain, a tribunal strikes down the tender documents: 33% tender again, 11% by chance, 145 days early.
- Council meetings on video, 8 countries: 68% of purchases announced in a meeting were followed by the tender (32 of 47 sampled), 0.8% by chance.

The test you asked for on our call: a cancelled tender comes back within 180 days 29% of the time, 9% by chance. It gives only 25 days of warning, so we mark it partial.

How it works, and what is AI about it
A signal is one plain rule in one country: when this register gains a line, expect that tender. Each rule ran against 2.1 million tenders (all of TED since 2021 plus your dataset) and against the same buyers on random days. To pass, the tender must follow at least 1.5 times as often as on random days, come at least 30 days after the signal, and the rule must keep working on data after a cut date. The pass marks were fixed before any rule was scored. Each rule has one setting to turn for fewer false alarms or fewer misses. A new idea takes the same test: one sentence and a list of dates in, a verdict out.

No model decides a prediction. We built all of it this weekend: Claude Code agents did the research and the measuring, and other agents checked them.

Proof
- Three dated cases under each headline signal, both documents linked.
- No hindsight: we rebuilt the US list of open predictions from records dated up to 28 November 2025 only, then checked the next twelve months. 7 of 8 kinds of signal held.
- Your dataset: the buyer announced 545 of the 8,615 tenders itself. We would have flagged 607 more, 206 of them from an outside register more than a year early.

What failed
The 269 dead signals stay on the list. Our favourite was the cyber attack: 13 of 16 bodies tendered IT in the year after, and 14 of 16 in the year before. An agent told to play a hostile judge found 2 of our 15 showcase cases wrong and 4 weak. We replaced all 6.

What is next
- For Monday: each working signal as one sentence a developer can build, and a file of Finland's 4,128 flagged medical, laboratory and construction tenders.
- Today's forecast is sealed with a hash: 485,798 flags, each with its rule and a date window. Most are unlikely and marked so. We expect about 1 in 10 to become a tender. Check us in 90 days.

Sealed file: forecast_sealed_20261129T003241Z.csv, SHA-256 04228677266a1970e263663816b8f6b4db9870252cdeeb6cd91a6508732fba20

**Maritime note (556 of 1,500):**

Tender Watch runs on Maritime. Every morning it checks six tender portals for the tenders our signals predicted, and it keeps its own ledger: 5,276 open predictions, each with the buyer, the thing, the signal and how often that signal was right. It has run on its own since 28 November. Its score is public on the agent's page, hits and misses both. So far 0 predictions have come true, because they are one day old. Maritime is what lets it keep counting after the hackathon, which is the point: the forecast is only worth something if somebody checks it.
