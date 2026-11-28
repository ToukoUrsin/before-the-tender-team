# Read what comes before the tender

*Team report for the Viran challenge "Win before the tender drops", PromptHack 05, 28 and 29 November 2026. Our film tells this story in three minutes. This report is the long version, with every number and every link.*

## The idea in five sentences

1. A public tender is an open invitation to bid, and it gives a supplier about thirty days to answer requirements that were written without them.
2. The purchase was decided long before, in steps that each leave a public, dated trace: a need, the money, an approval, a plan.
3. The strongest trace is a code: in Italy and other countries a project gets an identifier when its money is approved, and the tender has to quote that same code months later.
4. We built two ways to find traces (follow the code, and ask who must say yes) and one test for every trace: how early it comes, how often a tender follows, and whether that beats what would have happened anyway.
5. One bench has put 110 ideas through that test so far: 9 are proven, 76 work in part and 25 are dead. The dead ones stay on the list, marked, and the traces that work run every day as a watch service.

## One picture: how a public purchase happens

![A public purchase in five steps. The first four each leave a public trace, months or years before the tender exists.](fig/shot1.png)

Read the picture from left to right.

- **Step 1. Someone needs something.** A hospital's scanner is old. A school is being built. A building fails.
- **Step 2. Someone finds the money.** A grant is awarded or a fund pays. The grant list is public.
- **Step 3. Someone approves it.** A ministry, a commission or a city council says yes. The decision is public.
- **Step 4. Someone puts it in a plan.** The buyer lists the purchase in its plan for the year. The plan is public.
- **Step 5. The tender is published.** Only now do most suppliers hear about it.

Everyone watches step 5. We read steps 1 to 4. The rest of this report is about which traces from those four steps can be trusted, and how much.

## Words we use

| Word | What we mean |
|---|---|
| Tender | A public body announces that it wants to buy something and invites companies to bid. |
| Buyer, supplier | The public body that buys. The company that wants to sell to it. |
| Trace | Anything public and dated that a purchase leaves behind before its tender. |
| Register | An official public list that is kept up to date, such as a list of funded projects. |
| Prior notice | An early announcement by the buyer itself that a tender is coming. It is optional, and most buyers skip it. |
| Direct award | A purchase handed to one supplier with no competition. Nobody else can bid. |
| Competitive procedure | Any purchase where more than one supplier may bid. A tender is the usual kind. |
| How early (lead time) | The number of days from the day a trace became public to the day the tender was published. |
| Median | The middle value. A median of 190 days means half the tenders came sooner and half came later. |
| How often right (hit rate) | Out of all traces of one kind, the share that were followed by a tender. |
| Baseline | How often such a tender shows up anyway, without the trace. A hit rate means most when it is set against its baseline. |
| Placebo | A fake version of a rule, used as a check. If the rule says "expect the next tender 12 months after the last one", the placebo says "expect it 18 months after". If the placebo is right as often as the rule, the rule tells you nothing about timing. |
| Counted forwards, counted backwards | Forwards: start from the traces and count how many got a tender. That gives the hit rate. Backwards: start from the tenders and count how many had a trace. That shows the trace exists, and says nothing about false alarms. |
| False alarm | A trace that no tender followed. |
| Miss | A tender that came with no trace before it. |
| Agent | An AI program that carries out a task we give it, such as "collect this register and match it to tenders". Section 19 says how we used them. |
| Card | The write-up of one kind of trace in this report. Every card has the same lines, so cards can be compared. |
| Open prediction | A trace we have seen, with no tender yet. Many cards end with a count of them, such as "333 are open now". |
| Kind of trace | One row of our test list (section 20). Most rows are one trace in one country. A few hold several countries or two related traces, because that is how the research was split. |
| Pair | One trace and the tender that followed it, each with a date and a link. |
| TED | The European Union's official tender journal. Every large tender in the EU is published there with a number, such as TED 698049-2026. |

## The result in numbers

- One bench scored **110** ideas against 2.1 million tenders, all under one definition of a hit: **9** are proven, **76** are partial and **25** are dead. The dead ones stay on the list (section 1).
- Before the bench existed we kept a test list of **60** rows with our own verdicts: 14 proven, 41 partial, 4 dead, and one row for a tool. The bench is harder. Section 20 shows every row with both verdicts, and this report uses the bench's.
- The traces that have their own card in this report cover **16** countries: Finland, Sweden, Ireland, the United Kingdom, the Netherlands, Poland, Czechia, Slovakia, Italy, Spain, Greece, Japan, Taiwan, China, Colombia and Canada. One more card covers the countries that borrow from the World Bank. A card for one German state, Thüringen, was added on Saturday afternoon and is not in the 16.
- On Saturday evening we went wider: more countries, more sectors, and every public step we could find in Finland and the United States. That was our third round of research, so those results are marked **wave 3** where they appear. They are counted as of 28 November, about 17:20 UTC. They are not among the 60 rows, and our audit has not re-opened them.
- **2,577** rows in the proof table. Each row is a pair. **1,897** of them pass a strict test: the trace has a date and a link, it comes first, and a second check found the tender again. The rows that fail are marked in the table, not removed (section 2).
- On the challenge's own data set of 8,615 tenders, **545** came with a prior notice. The rules we built from our traces flag **607** other tenders, a median of **111 days** before the tender. **206** of those are flagged by an outside source, meaning a register, a plan or a grant list, a median **468 days** before. The other 401 are flagged by the buyer's own earlier tender for the same thing. In 376 cases that tender had ended with no winner. In the rest, the buyer had stated when the next one would come.
- **5,281** open predictions sit in a live agent that checks six tender portals every day.
- Viran asked us to test **cancelled tenders**. On the bench, 32% are followed within 180 days by a new tender for the same thing, against 10% on random days. It misses "proven" on one pass mark: the median warning is 25 days (section 8).
- Viran's own first idea, **a contract's end date**, is weak as first written: 71% against 60% on random days. Tightened to the same object and to contracts that cannot be renewed, it is proven: 32% against 21% (section 9).
- In **Finland**, seven kinds of trace were scored against all 95,465 tenders on the national portal. Together they announce 18.1% of the tenders since 2025, a median of 194 days ahead. For medical supplies and devices it is 37.9% (section 13).
- We began with **medical and laboratory equipment**. **Construction** is next: one new building sets off a chain of tenders, and each step is public (section 15). After that, every sector.
- A building's stage says which tender is next. At 5 hospitals, **32 of 32** tenders for imaging equipment came after the frame of the building was up. A free air photo that showed a frame or a closed roof was followed by a tender naming the building within a year in **11 of 15** cases, against 1 of 19 for an untouched plot (section 15).

## 1. The method, and why it can be trusted

Viran, the company that set this challenge, told the teams that a good way of finding and testing traces is worth more than one well-proven trace, as long as the way can be trusted. So the method comes first. It has two parts. Two routes find ideas. One bench tests every idea in the same way, and the bench gives the verdict. We do not.

![Two ways to find a trace, and one bench that tests every one.](fig/shot2.png)

### Two ways to find a trace

**Route A: follow the code.** Some countries give every funded project a code and require later documents to quote it. A script finds these codes. Nobody has told it anything about any country. Section 3 explains it.

**Route B: who must say yes.** Where there is no code, we ask one question for each country: who has to say yes before this purchase can happen, and what do they publish? It may be the decision itself, or the plan a buyer publishes once it has its yes. Section 4 explains it.

Ideas can also come from anywhere else: words spoken in a council meeting, a satellite image, a cancelled tender. Sections 5 to 8 cover those. Wherever an idea comes from, it goes through the same bench.

### One bench that tests every idea

The bench is one program. An agent built it on Saturday 28 November, after our audit (section 2) had shown that our earlier tests were not all counted the same way. Every figure in this report that says "on the bench" comes from it.

![The bench: what goes in, what counts as a hit, the two baselines, the pass marks and the verdicts.](fig/bench.png)

**What goes in.** A list of dated events and one sentence. Each event has a date, an organisation, a link, and a code if there is one. The sentence is the rule: "if we see this, expect that kind of tender within so many days". Nothing else goes in.

**What it is tested against.** 4,720,359 notices published from January 2021 to 27 November 2026: all of TED, plus the challenge's own data set. 2,120,847 of them are tenders.

**What counts as a hit.** There is one definition, and it is the same for every idea. A hit is a tender for which all four of these hold:

1. It was published after the event. The same day does not count.
2. It came inside the number of days the rule states. We call that the window.
3. It is a different document from the event, and it does not belong to the same purchase procedure.
4. It is tied to the event by the exact code. Where there is no code, it must come from the same organisation and be the kind of purchase the rule names.

A notice that says a contract was awarded never counts. By then a supplier can no longer bid.

**The two baselines.** A rule such as "this hospital will tender a scanner" is often right for a dull reason: a big hospital tenders scanners all the time. So the bench asks two more questions about every rule.

- *The same organisations on random days.* For each event the bench draws 20 random days for the same organisation. It counts how often the same kind of tender follows a random day inside the same window. A random day is left out if its window overlaps the window of the event, because it would count the very tender the rule predicts.
- *Similar organisations on the same days.* For each event the bench picks five organisations that had no such event. They are from the same country, of the same kind where we can tell, and they tender such things about as often. It counts how often they tender inside the same window.

A rule must beat both. A rule that matches by code gets a different question in place of the first one, because a code has no random days: of the codes that appear in a tender, how many were in a tender on or before the day the code became public? If more than one in ten were, the code does not come first.

**The pass marks.** They are written at the top of the program, and no idea got its own. An idea is **proven** when it passes all six:

1. At least 30 events are old enough to score, and the list is complete. A list of pairs that somebody already matched cannot pass.
2. The hit rate is 10% or more, even at the low end of its margin of error.
3. The hit rate is at least 1.5 times each baseline, and at least 1.2 times at the low end of the margin of error.
4. In at most one case in ten, the tender was out before the event.
5. The median warning is 30 days or more.
6. It holds on later data. The events are split at a cut date, and the later events must keep at least half the hit rate of the earlier ones.

An idea is **dead** when one of three things is true, on at least 10 events. Its hit rate is clearly no better than on random days. Or the same organisations publish such a tender after two random days in three, so the event cannot add anything. Or the tender came first for more than half of the matched events.

Everything else is **partial**: there is something, and at least one pass mark is missed. The card says which one.

So "proven" means four things: counted on a complete list, ahead of the tender, clearly better than chance, and still true on later data. It does not mean a high hit rate. A proven trace can be right one time in seven.

### The verdicts

By 18:05 UTC on 28 November the bench had scored **110 ideas: 9 proven, 76 partial and 25 dead.** 87 of them are the lists behind the traces in this report. The other 23 are fresh ideas. Two of those come from Viran's brief, and one is a test Viran asked for on a call.

The nine proven ones:

| Idea | Tender followed | Baseline | Median warning |
|---|---|---|---|
| Italy's project code, for building works of EUR 5.4 million or more (Route A, card A1) | 19% (562 of 2,901) | 8% of the codes were in a tender first (63 of 751) | 202 days |
| Italy's project code, for building works of EUR 2.2 to 5.4 million (card A1) | 14% (809 of 5,762) | 8% (91 of 1,175) | 231 days |
| Italy: a line in a buyer's purchase programme, for medical and laboratory equipment (card A2) | 15% (295 of 1,984) | 9% (44 of 472) | 152 days |
| United Kingdom: pipeline notices, all sectors (card A8) | 14% (739 of 5,210) | 2% (27 of 1,341) | 142 days |
| United Kingdom: pipeline notices, medical and laboratory (card A8) | 18% (57 of 324) | 0 of 108 | 181 days |
| The buyer states when its next tender comes (card S2) | 66% (549 of 835) | 41% on random days | 357 days |
| A contract's end date, tightened to the same object (Viran's first idea, section 9) | 32% (360 of 1,119) | 21% on random days | 258 days |
| The buyer asks the market first (a market consultation notice) | 65% (492 of 753) | 40% on random days | 86 days |
| The buyer's own prior notice, all sectors | 74% (4,450 of 6,000) | 42% on random days | 42 days |

The first five match by code, so their baseline is the share of codes that were in a tender before the code was public. Their hit rates are low because most codes never reach a tender we can see. What makes them proven is that the match is exact and the code comes first.

### Viran's own ideas on the bench

| Idea | Tender followed, against random days | Verdict |
|---|---|---|
| A contract's end date, as first written: the same buyer tenders in the same product category around that date | 71% against 60%. Most buyers tender in the same category every year anyway | Partial |
| The same, tightened: the contract says it cannot be renewed, and the new tender has the same title | 32% against 21%, which is 1.52 times | **Proven** |
| A contract's end date when the contract has option years | 39% against 37% | Dead |
| A large grant or donation to a university, then a laboratory tender | 98% against 98%. Large universities tender laboratory equipment all the time | Dead |
| A cancelled tender comes back (Viran asked for this test on a call; section 8) | 32% against 10% | Partial: the median warning is 25 days, and the pass mark is 30 |
| The buyer asks the market first | 65% against 40% | **Proven** |
| The buyer's own prior notice, all sectors | 74% against 42% | **Proven** |
| The buyer's own prior notice, medical and laboratory equipment | 84% against 65%. Those buyers tender in their category so often that the notice adds less. Median warning 24 days | Partial |
| Service contracts come back every four years | 37% against 40% | Dead |
| A tender to build a hospital, then a tender for imaging equipment by the same buyer | 31% against 28% | Partial. Section 15 has the sharper version, which names the building |

### One knob on every card

Viran asked how a rule can be tuned: fewer false alarms, or fewer misses. Every card on the bench has one knob with three settings. *Cautious* makes fewer predictions and a larger share of them comes true. *Wide* catches more tenders and leaves more predictions open. The contract end date is an example. The knob is how far from the end date a tender may fall. From four months before to one month after, the hit rate is 1.71 times the random days. From six months before to two months after, it is 1.52 times. From twelve months before to three months after, it is 1.34 times, on more tenders. Section 10 gives the knob for each main trace.

### Why bench figures differ from our earlier ones

Before the bench existed, each agent counted its own trace in its own way. The bench is stricter in five ways:

1. Only a tender counts. An award or a direct award does not.
2. The tender must come after the event, and it must not be the event's own procedure.
3. An event is scored only when its window has closed.
4. The baseline is the same organisations on random days. That is harder to beat than all organisations.
5. A date that is an estimate is scored at the latest day it can have become public.

Where the bench and an earlier figure differ, this report uses the bench figure, and the card says in one line why. Our own earlier verdicts on the 60 rows of section 20 were 14 proven, 41 partial and 4 dead. The bench is harder: of our 14, it keeps three as proven and a fourth in part (Italy's project code, for building works). It lowered nine. The last one tests what a trace says, not when the tender comes, so it has not been on the bench. Section 20 shows both verdicts for every row.

### Why the bench can be trusted

- **One definition of a hit.** It is the same for a satellite image and for a grant list.
- **The pass marks are fixed.** They were written before the ideas were scored and are the same for every idea.
- **The rule is never fitted to the result.** The rule and its knob are read from the file. The random days come from a fixed seed, so the same file always gives the same card.
- **Only complete lists get a hit rate.** A list of examples that somebody picked is marked as such and cannot pass.
- **It says when it cannot judge.** Some windows are so long that no random day fits beside them in six years of tenders. Such a rule gets no baseline and cannot pass.
- **It kills our own claims.** 25 of the 110 came out dead. One of them is a rule that our film quotes, the cyber attack. Nine of our earlier "proven" verdicts were lowered.
- **A second agent re-checks the tenders.** In our proof table it found the tender on the stated date in 2,347 of 2,577 rows. Nine rows failed and stay in the table, marked. 221 could not be reached, 139 of them on Taiwan's portal, which now refuses foreign addresses.
- **A third agent attacked our claims.** It re-opened the trace and the tender of 80 sampled pairs and corrected seven of our statements (section 2).
- **Failures are kept.** Section 17 lists what failed and why. The table in section 20 shows all 60 rows.
- **Every number has a file.** Each idea has a card in the folder lab/cards, with its events, its checks and five examples with both links. The bench has a page, lab/site/index.html, with a slider for the knob on each card.

One limit is known. Random days come from other years than the event. A buyer that publishes more each year gets a baseline that is too low. That is why the second baseline, similar organisations on the same days, exists, and why a rule must beat both.

### Test your own idea

The bench takes any idea. Write one sentence and a list of dates, organisations and links. The command `python3 lab/test_idea.py "If a university gets a grant, expect a laboratory tender within 12 months" events.csv` returns the card: hit rate, both baselines, warning time, the knob and a verdict. A second tool, `lab/find.py`, proposes ideas by both routes: it finds codes that repeat in tender texts, and it holds a list of 757 bodies in 18 countries that must fund, approve or schedule a purchase.

### How it carries to a new country

The method needs no knowledge of the country. For Route A we run the code-finding script on that country's tender notices and look up who issues each repeating code. For Route B we ask the "who must say yes" question. Then the bench. On Saturday afternoon we pointed Route A at Germany, where we had not yet looked for codes. A few hours later it had found a project number used by the state of Thüringen and measured it (card A12). Viran also said that proof from one country is enough if the method carries. Section 13 goes deep on Finland, and section 14 is honest about the United States.

## 2. We audited ourselves

Before submitting, we set a third agent against our own report. Its only task was to break our numbers before a judge does. It recomputed the headline figures from the raw files, and it opened both ends of sampled pairs again on the live web. It finished on 28 November at 16:12 UTC. This report uses its figures everywhere.

### What it changed

| We used to say | The audit found | The bench then measured (the figure this report uses) |
|---|---|---|
| Italy's project code: "about half lead to a tender" | 53% get a purchase of some kind (2,019 of 3,804). Only 1,251 of those, 33% of all codes, reach a competitive procedure | 21% are followed by a tender that quotes the code (785 of 3,804), a median 58 days after the code is public. The audit's 33% counts a tender at any date. The bench counts only tenders that came after the code was public |
| Spain's equipment grants: "68%, eleven months out" | The 68% counted award notices as tenders, and the eleven months came from a different round of grants | 2021 round: 58% reach a tender (125 of 217), a median 340 days after the list. The audit's 59% and 371 days also count prior notices |
| "12 of 16 attacked bodies went to tender" | 14 of the 16 ran an open IT tender in the 12 months before the attack, and 13 in the 12 months after | Dead. 12 of the 14 bodies the bench could score tendered IT in the year after the attack, and the same bodies do so after 73% of random days |
| "2,577 pairs, nine in ten confirmed" | The second agent checked that the tender exists. It did not open the trace again | Not a bench figure. We say: 2,577 rows, of which 1,897 pass a strict test |
| "Our rules flag 607 more tenders" | 376 of the 607 are flagged only because the buyer's previous tender had no winner, a median 40 days ahead | Not a bench figure. We say: 607 in all. 206 of them are flagged by an outside source, a median 468 days ahead |
| One Spanish example: 151 days | The list we link to is dated 14 July 2026, not 17 April | Not a bench figure. We say: 63 days |
| On the challenge's data, medical tenders that our rules flagged early: Finland 24, Sweden 20 | The wrong column had been copied | Not a bench figure. We say: Finland 18 of 267, Sweden 19 of 166 |

### The random sample

The audit drew 80 rows at random from the proof table, at least one from every kind of trace. For each row it opened the trace and the tender and compared them with what the row says.

- **23** hold exactly as written.
- **31** hold, with one detail wrong, such as a date that is a few days off.
- **25** fail. Either the trace was not public before the tender, or the two documents are not about the same purchase.
- **1** could not be reached.

So 54 of the 80 hold, about two in three. The sample is not a fair picture of the table, though. It took at least one row from every kind of trace, so the small, weak kinds have a bigger share of the sample than of the table. Corrected for that, our estimate is that about three in four rows of the table hold. The pairs matched by an exact code hold. Most failures are pairs that were matched by reading: same buyer, same kind of device.

### The strict test, row by row

A row passes when the second agent found the tender, the trace has a link and a full date, and the trace comes strictly before the tender.

| Filter | Rows left |
|---|---|
| All rows | 2,577 |
| Pass the strict test | 1,897 |
| Of those, rows where the trace is something other than the buyer's own prior notice | 1,497 |
| Of those, rows that also pass two harder checks (explained below) | 1,304 |

The step from 1,897 to 1,497 drops 400 rows. In those 400 the trace is the buyer's own prior notice. A prior notice is a true early warning, so our agents had stored these as pairs. But Viran already has prior notices, so they do not count as something we add.

The last step keeps a row only if it passes two harder checks. The match must be stronger than "same buyer, same kind of device". And the trace page must still have opened when we fetched it again.

Nothing is removed. The file [proof_table.csv](proof_table.csv) keeps all 2,577 rows. One column says whether the row passes the strict test, and another says why not. The 80 re-opened rows also carry the audit's verdict. The full audit is in the file AUDIT.md.

### What held in the audit, and what the bench then made of it

- The scope held: about sixty kinds of trace, in sixteen countries.
- The Italian example and its 239 days held (section 3).
- Czechia held in the audit: 47% of hospitals tender after a yes, against 26% for a different device. The bench finds the same hit rate, 50% (226 of 456). Its baseline is harder, the same hospital and device on random days, and that gives 39%. So the bench calls it partial (card B1).
- Japan held in the audit on a small sample. The bench scores 14 of 24 budget lines (58%). That is under its pass mark of 30 events, so partial (card B2).
- A tender with no winner held: 28% of buyers tender again, against 4.7% after a normal award. The bench counts 30% (119 of 395) against 8% on random days. The median warning is 29 days and the pass mark is 30, so partial (card S1).
- Every count on the challenge's own data set held (section 12).

### After the audit, the bench

The audit showed that our agents had not all counted in the same way. One counted award notices as tenders. Another compared against all buyers, a third against the same buyer a year earlier. So on Saturday one agent rebuilt the test as a single program with one definition of a hit, two baselines and fixed pass marks. That is the bench of section 1. It scored every list again, and where it differs from the audit this report uses the bench. The table above gives both figures, so a reader can see what moved.

## 3. Route A: follow the code

Italy gives every public project a code. It has fifteen characters and is issued when the money is approved. The code sits in an open register that anyone can search. By law, later documents about the project must quote it, and that includes the tender. So a new entry in the register is an early sign of a purchase. When a tender follows, a script can match it to the entry exactly, with no guessing. Not every code leads to a tender. On our bench about one code in five does. For building works, the code is one of the nine proven traces (card A1).

Here is a real one. On the left is the register entry. On the right is the tender that came 239 days later. The same code is highlighted in both.

![The same code in Italy's project register and in the tender published 239 days later.](fig/shot3.png)

Other countries have their own identifiers of this kind: a grant code, a project number, a request number. We call all of them codes. They share two things: the identifier is published before the tender, and the tender must quote it. Most sit in a register. Some sit in a plan, or in a notice the buyer must publish months ahead (the United Kingdom, card A8). Each card says which one.

### How we found codes we did not know existed

We did not start by knowing about Italy's code. We wrote a short script and let it look.

1. It reads tender notices and keeps every piece of text that looks like a code: at least seven characters, at least four of them digits.
2. It reduces each one to its shape. Every letter becomes A and every digit becomes 9. So C14D25002890007 becomes A99A99999999999.
3. It counts the shapes for each country. A shape that repeats thousands of times points to a register.
4. We look up who issues that shape, and where the list is published with dates.

The script uses no AI and knows nothing about any country. Its first run sampled up to 500 notices per country in 22 countries. It returned Italy's project code without being told about it, and repeating shapes in 12 more countries. Not every shape led to a usable register. On Saturday it ran again over all 3.3 million notices in our copy of TED.[^threemillion]

![How the script finds codes: read the notice, keep the shape, count the shapes.](fig/code-finder.png)

Chasing those shapes to their issuers gave us registers inside the EU. For countries that do not publish on TED, an agent read the country's own tender portal with one question in mind: is there an identifier that tenders quote, and who issues it? The script and the question together gave nine countries with a usable register (Italy, Spain, Czechia, Poland, Slovakia, Greece, the United Kingdom, Taiwan and Colombia) and one international body, the World Bank. The German state of Thüringen was added on Saturday (card A12). Each one has a card below. Every card has the same lines, so they can be compared.

### A1. Italy: the project code

- **What it is.** Every public investment in Italy gets a 15-character project code on the day its money is approved. Later documents must quote it, the tender included.
- **Where it is public.** Italy's open project register, called OpenCUP (opencup.gov.it). Free, searchable, with the buyer, the purpose and the amount.
- **Real example.**
    - *What we saw:* 12 February 2026: code [C14D25002890007](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C14D25002890007) is created for the town of Leverano, paid from a national school fund. The register shows it about 8 days later.
    - *What it predicted:* Leverano will buy under this code. Of all codes for supplies (goods, as opposed to building works or services), about one in five is followed by a tender that quotes it.
    - *What happened:* 9 October 2026: a tender for furniture for a new nursery and preschool, [TED 698049-2026](https://ted.europa.eu/en/notice/-/detail/698049-2026), quoting the same code. **239 days.**[^leverano]
- **How early.** On the bench, the tender for supplies comes a median 58 days after the code is public. Half come between 11 and 234 days after it. For building works the warning is longer: a median 202 days for large works and 231 days for mid-sized works.
- **How often right.** On the bench, 21% for supplies. We followed 3,804 codes created from January 2024 to April 2025. 785 of them were followed within 540 days by a tender of EUR 40,000 or more that quotes the code.
    - For building works of EUR 5.4 million or more: 19% (562 of 2,901).
    - For building works of EUR 2.2 to 5.4 million: 14% (809 of 5,762).
    - For services: 8% (1,777 of 21,262).
    - Our audit counted 33% for supplies, because it counted a tender at any date. The bench counts only tenders that came after the code was public, and it stops at 540 days.
    - More codes than that end in a purchase. 53% of the supplies codes got a purchase of some kind (2,019 of 3,804), but for 768 of them every purchase was a direct award.
- **Baseline.** A code has no random days, so the bench asks whether the code comes first. For building works it does: of the codes that appear in a tender, 8% were in one before the register showed the code (63 of 751 for large works, 91 of 1,175 for mid-sized works). For supplies it often does not: 461 of 1,272, which is 36%. The limit is one in ten. A new code shows up in the public register about 8 days after it is created, and small purchases can be faster than that.
- **Tuning.** The knob is the size of the tender you count. Any size: 21% (808 of 3,804). EUR 40,000 or more: 21% (785). EUR 216,000 or more, the EU threshold: 12% (442), with a median warning of 144.5 days. The amount in the register is a poor guide to the size of the tender: the typical tender is worth about a fifth of it.
- **Tomorrow morning.** Search new codes for the words that describe what you sell. Each hit names the buyer and the budget. Call them while the requirements are still open. Many codes for supplies end in a direct award, so there may be no tender to wait for. 333 predictions are open now: the code is public and no tender has come yet.
- **Verdict.** On the bench: **proven** for building works, both sizes. **Partial** for supplies and for services. Supplies miss one pass mark: too many of the codes were already in a tender when the register showed them. Before the bench we called all of it proven.

### A2. Italy: lines in the purchase programme

- **What it is.** Every Italian public buyer must publish a programme of the purchases it plans. Each line has its own code, and the tender quotes that code.
- **Where it is public.** The transport ministry's open service for public contracts (serviziocontrattipubblici.it). We read 78,674 lines from 240 buyers.
- **Real example.**
    - *What we saw:* 8 August 2025: the national research council adds line [F80054330586202500023](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=117949) to its programme.
    - *What it predicted:* A tender quoting this line code. About one equipment line in seven gets one within a year, a median 152 days later.
    - *What happened:* 2 December 2025: a tender for a 600 MHz magnetic resonance spectrometer, [TED 797961-2025](https://ted.europa.eu/en/notice/-/detail/797961-2025), quoting the same code. **116 days.**
- **How early.** On the bench, a median 152 days for medical and laboratory equipment. Half come between 78 and 225 days. Lines added in a mid-year update come sooner: a median 109 days in our own count, and a quarter of those within 52 days.
- **How often right.** On the bench, 15%: 295 of 1,984 lines for medical and laboratory equipment worth EUR 140,000 or more, first published in 2024, were followed within a year by a tender that quotes the line code. Given two years, it is 20% (314 of 1,599).
- **Baseline.** The code comes first. Of the 472 line codes that appear in a tender, 44 were in one before the programme was published. That is 9%, under the limit of one in ten.
- **Tuning.** This is a wide net: about six lines in seven do not turn into a tender we can see within a year. The knob is how long you wait: six months gives 9% (184 of 1,984), a year 15%, two years 20%. For fewer false alarms, keep only lines added mid-year, which are fresher. The planned date in the line slips by a median of two months, so keep the window open for three months after it.
- **Tomorrow morning.** Filter the lines by category and buyer. Treat the result as a long list to sort, not as a calendar of sure dates. 2,287 are open now.
- **Verdict.** **Proven** on the bench. The hit rate is low, and it held on later data: 14% for the earlier lines and 17% for the later ones.

### A3. Spain: research equipment grants

- **What it is.** Spain's state research agency pays for scientific equipment. Each grant has a code, and the tender that spends the grant quotes it.
- **Where it is public.** The agency's grant lists, published as PDF, first as a provisional list and then as a final one.
- **Real example.**
    - *What we saw:* 7 November 2024: grant EQC2024-008613-P for the Centre for Genomic Regulation appears on the [provisional list](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf).
    - *What it predicted:* A tender from that centre quoting the grant code, in about a year. Its value will be close to the grant with the 21% value added tax (VAT) taken out.
    - *What happened:* 18 September 2025: a tender for a gene sequencer, [TED 608954-2025](https://ted.europa.eu/en/notice/-/detail/608954-2025), quoting the same code. **315 days.**
- **How early.** On the bench, a median 340 days for the 2021 round of grants. Half come between 249 and 466 days after the list.
- **How often right.** On the bench, 58% for the 2021 round, the latest one old enough to have run its course: 125 of 217 grants were followed within two years by a tender that quotes the grant code. The 2024 round stands at 19% so far (60 of 315), with a median of 329 days. The audit's figures for 2021 were 59% and 371 days, because it also counted prior notices.
- **Baseline.** The bench checks that the code comes first, and it does: of the 131 grant codes that appear in a tender, one was in a tender on or before the day of the list. In our own check of dated tenders, all 205 came after the list.
- **Tuning.** The first knob is how long you wait: 48% of the 2021 grants had a tender within 18 months (104 of 217), 58% within two years and 60% within five (131). The second is size: keep grants of EUR 221,000 or more, because smaller ones are bought without an EU-wide tender. The grant also tells you the budget. On 121 pairs the tender value was the grant with the VAT taken out, that is the grant divided by 1.21.
- **Tomorrow morning.** Take the newest list. Each line is a named laboratory, a named instrument and a budget, about a year before the tender. 258 are open now.
- **Verdict.** **Partial** on the bench, for one reason. Each round is one list with one date, so the bench cannot split it into earlier and later events, and the sixth pass mark stays open. It passes the other five. The next list will settle it. Before the bench we called it proven.

### A4. Czechia: the monthly list of EU-funded projects

- **What it is.** Every project in Czechia that receives EU money gets a registration number. Tenders paid from that money quote the number.
- **Where it is public.** A spreadsheet published every month by the Czech authority for EU funds (dotaceeu.cz).
- **Real example.**
    - *What we saw:* 4 June 2025: project CZ.02.01.01/00/23_021/0010411 of Tomas Bata University appears in the [June list](https://dotaceeu.cz/getmedia/f25b531a-460e-48ea-b467-2f8dbfe92f0c/2025_06_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx).
    - *What it predicted:* A tender from the university quoting that number. About one project in six at a hospital or university gets one.
    - *What happened:* 19 May 2026: a tender for a high-speed X-ray scanner, [TED 341411-2026](https://ted.europa.eu/en/notice/-/detail/341411-2026), quoting the same number. **349 days.**
- **How early.** On the bench, a median 93 days. Half come between 41 and 250 days.
- **How often right.** On the bench, 17% for hospitals and universities: 153 of 877 projects were followed within 540 days by a tender on TED that quotes the number. For all 24,133 projects on the list it is 2% (491).
- **Baseline.** The bench asks whether the number comes first. Of the 225 numbers that appear in a tender, 50 were in one on or before the day the list showed them. That is 22%, over the limit of one in ten. The list comes out once a month, so some tenders are out before the list is.
- **Tuning.** The knob is the kind of body that receives the money. Hospitals and universities: 877 traces at 17%. Everyone: 24,133 traces at 2%. A second knob is how long you wait: 14% within a year, 17% within 540 days, 21% within two years (120 of 585).
- **Tomorrow morning.** Each month, read only the new lines for hospitals and universities. 39 are open now.
- **Verdict.** **Partial** on the bench: too many numbers are already in a tender when the monthly list shows them. Before the bench we called it proven.

### A5. Poland: EU-fund project numbers

- **What it is.** Polish funding bodies publish dated lists of the projects they selected. Each project has a number, and tenders quote it.
- **Where it is public.** Selection lists on the government site (gov.pl), one per funding round.
- **Real example.**
    - *What we saw:* 25 November 2025: a military hospital's project, number FENX.06.01-IP.03-0019/25, is on the [ranking list](https://www.gov.pl/attachment/abb9c008-db5d-4acc-bac4-c644547cf779).
    - *What it predicted:* A tender from that hospital quoting the number, about six months later.
    - *What happened:* 20 January 2026: the hospital tenders a gamma camera, [TED 39620-2026](https://ted.europa.eu/en/notice/-/detail/39620-2026), quoting the same number. **56 days.**
- **How early.** On the bench, a median 186.5 days. Half come between 134 and 296 days.
- **How often right.** On the bench, 5%: 48 of 931 projects on the lists were followed within 540 days by a tender that quotes the number. For projects marked as selected it is 9% (24 of 264). Our earlier figures for single lists were higher, 24 to 50%. The bench counts every project on every list, and only tenders inside 540 days.
- **Baseline.** The bench asks whether the number comes first. Of the 85 numbers that appear in a tender, 3 were in one on or before the day of the list.
- **Tuning.** The knob is the status of the project on the list. Selected projects only: 9%. Every listed project: 5%.
- **Tomorrow morning.** Read each new selection list on the day it is published. 283 are open now.
- **Verdict.** **Partial** on the bench: the hit rate is under the pass mark of 10%. New lists also appear at irregular times.

### A6. Slovakia: the project register

- **What it is.** Slovakia keeps one register of all EU-funded projects, with a number for each. Tenders quote the number.
- **Where it is public.** An open data service (itms21.sk) that anyone can query.
- **Real example.**
    - *What we saw:* 20 August 2025: project [NFP401101C030](https://api.itms21.sk/public/v1/zonfp/NFP401101C030) of a university in Košice is approved.
    - *What it predicted:* A tender from that university quoting the number. For grants of EUR 1 million or more, one in ten gets one.
    - *What happened:* 11 May 2026: a tender for laboratory equipment for gut research, [TED 321689-2026](https://ted.europa.eu/en/notice/-/detail/321689-2026), quoting the same number. **264 days.**
- **How early.** On the bench, a median 199 days. Half come between 139 and 328 days.
- **How often right.** On the bench, 7.5%: 125 of 1,666 grants of EUR 200,000 or more were followed within 540 days by a tender that quotes the project number. For grants of EUR 1 million or more it is 10% (50 of 477).
- **Baseline.** The bench asks whether the number comes first. Of the 255 numbers that appear in a tender, 12 were in one on or before the day of the approval.
- **Tuning.** Size is the knob. All grants: 6% (126 of 2,232). EUR 200,000 or more: 7.5%. EUR 1 million or more: 10%. In our own earlier count, health and research grants over EUR 1 million did best: 17 of 57.
- **Tomorrow morning.** Query the register once a week for new approvals over EUR 1 million in your sector. 19 are open now.
- **Verdict.** **Partial** on the bench: the hit rate is under the pass mark of 10%.

### A7. Greece: purchase requests and funding decisions

- **What it is.** Before a Greek public body may tender, it must enter a purchase request in a central register. The tender quotes the request number. Earlier still, the decision to fund a project is published with a project number that the tender also quotes.
- **Where it is public.** The central register of public contracts (open data) and the government transparency portal (diavgeia.gov.gr).
- **Real example.**
    - *What we saw:* 22 June 2026: the [funding decision](https://diavgeia.gov.gr/doc/Ψ6ΓΨ7ΛΗ-4Ψ2) for project 6049938 at Lamia hospital is published.
    - *What it predicted:* A tender from Lamia hospital quoting project 6049938.
    - *What happened:* 29 September 2026: a tender for a CT scanner, [TED 668779-2026](https://ted.europa.eu/en/notice/-/detail/668779-2026), quoting the same number. **99 days.**
- **How early.** This card has two traces. The purchase request gives no warning. Where the bench can match a request to a tender, the tender was out first, or on the same day, in 53% of cases. The funding decision comes months before the tender: 99 days in the example, and a median 195 days in the wave 3 count.
- **How often right.** For the purchase request, the bench counts 40%: 156 of 390 approved equipment requests of EUR 30,000 or more were followed by a tender within 60 days. For the funding decision, wave 3 measured it against the national tender register: 33% (895 of 2,680 decisions) were followed by a notice that quotes the project number. That count has not been on the bench.
- **Baseline.** For the purchase request the bench asks whether the request comes first. Of the 1,642 request numbers that appear in a tender, 890 were in one on or before the day of the request. The limit is one in ten.
- **Tuning.** Nothing to tune on the request. Use the funding decision for the early warning.
- **Tomorrow morning.** Watch the funding decisions for your sector. Do not wait for the purchase request: the tender is often out first. 81 are open now.
- **Verdict.** The purchase request is **dead** on the bench: it does not come before the tender. Before the bench we called it proven, with 63% and a warning of 7 days. The funding decision is the trace to use. Its hit rate was measured in wave 3 and has been neither on the bench nor in the audit.

### A8. United Kingdom: pipeline notices

- **What it is.** Large UK public bodies must announce the big purchases they plan in a "pipeline notice". The later tender notice carries the same identifier.
- **Where it is public.** The UK government's Find a Tender service.
- **Real example.**
    - *What we saw:* 29 January 2026: the purchasing body of the National Health Service publishes a [pipeline notice](https://www.find-tender.service.gov.uk/Notice/008201-2026) for dental equipment, worth GBP 338 million.
    - *What it predicted:* A tender notice with the same identifier. For this buyer 61% get one. The tender comes a median 40 days later than the date the notice gives.
    - *What happened:* 17 September 2026: the [tender notice](https://www.find-tender.service.gov.uk/Notice/088191-2026) with the same identifier. **231 days.**
- **How early.** On the bench, a median 181 days for medical and laboratory lines and 142 days for all sectors.
- **How often right.** On the bench, 18% of medical and laboratory lines (57 of 324) and 14% of all lines (739 of 5,210) were followed within a year by a tender with the same identifier. By buyer, in our own count: the health service's central purchasing body 61%, single hospital trusts 15%.
- **Baseline.** The identifier comes first. None of the 108 medical and laboratory identifiers that appear in a tender was in one before its pipeline notice. For all sectors it is 27 of 1,341.
- **Tuning.** The knob is the buyer. Central purchasing bodies stick to their plans. Single hospitals mostly do not. A second knob is how long you wait: 11% within six months, 18% within a year, 20% within 18 months. Tenders slip a median 40 days past the stated date, so do not drop a line because its date has passed.
- **Tomorrow morning.** Follow the pipeline notices of the few buyers that stick to their plans. 15 are open now.
- **Verdict.** **Proven** on the bench, for all sectors and for medical and laboratory lines. It held on later data: 16% for the earlier notices and 25% for the later ones.

### A9. Colombia: lines in the annual purchase plan

- **What it is.** Each Colombian public body publishes an annual purchase plan. A plan line links to its tender by a shared identifier.
- **Where it is public.** The national open data portal (datos.gov.co).
- **Real example.**
    - *What we saw:* 31 January 2026: a public university lists [veterinary equipment](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668207994) in its plan, to be bought in March.
    - *What it predicted:* A tender linked to this plan line during 2026.
    - *What happened:* 16 July 2026: the [tender](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10521163) linked to the same line. **166 days.**
- **How early.** On the bench, no warning that we can show. The bench scores a plan line from the latest day it can have become public, and for us that is the day of the oldest copy of the plan we hold. Scored that way, the tender was already out for 84% of the lines that can be matched to one. Our earlier figure, a median of at least 104 days, assumed the line was in the plan from January.
- **How often right.** On the bench, 30%: 20 of 66 large equipment lines were followed by a tender within 300 days. Our earlier figure was 63%.
- **Baseline.** Of the 1,128 plan codes that appear in a tender, 1,008 were in one on or before the day we can show the line was public. The limit is one in ten.
- **Tuning.** Nothing to tune until there are dated copies of the plan.
- **Tomorrow morning.** Download the plan in January and save a dated copy each month. With dated copies the test can be run again. 16 are open now.
- **Verdict.** **Dead** on the bench: we cannot show that the plan line was public before the tender. Before the bench we called it proven for Colombia. The trace may still be real. A copy of the plan with a January date on it would settle it.

### A10. Taiwan: public review of tender documents

- **What it is.** Before a large tender, a Taiwanese buyer puts the draft documents on display for public reading. The tender that follows has the same case number.
- **Where it is public.** Taiwan's government procurement portal.
- **Real example.**
    - *What we saw:* 6 November 2026: a university hospital puts [case 115M003](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMTY4Njc=), maintenance of ultrasound equipment, on display.
    - *What it predicted:* The tender with the same case number within two to five weeks.
    - *What happened:* 24 November 2026: the [tender](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzEzNzQxMTI=) with the same case number. **18 days.** The second agent could not re-open this page, because the portal now refuses foreign addresses.
- **How early.** On the bench, a median 17.5 days. Half come between 12 and 35 days.
- **How often right.** On the bench, 82% within 90 days (102 of 125) and 94% within 180 days (90 of 96).
- **Baseline.** The case number comes first: of the 140 case numbers that appear in a tender, 12 were in one on or before the day of the review, which is 9%. A second baseline could not be built. We hold only the matched tenders from Taiwan's portal, not every tender, so the bench cannot draw random days.
- **Tuning.** Nearly sure but late. It confirms. It does not warn.
- **Tomorrow morning.** Use it to read the draft documents two to five weeks early. 9 are open now.
- **Verdict.** **Partial** on the bench: the warning is under 30 days, and there is no baseline. Before the bench we called it proven as a confirmation, and that is still its use.

### A11. World Bank borrowers: lines in the procurement plan

- **What it is.** A government that borrows from the World Bank must publish a procurement plan for the project. Each line has a reference, and the later tender notice carries the same reference.
- **Where it is public.** The World Bank's public document and project sites.
- **Real example.**
    - *What we saw:* 22 December 2023: Indonesia's plan contains [line ID-PMU SIHREN-395566-GO-RFB](https://documents.worldbank.org/curated/en/099122223121553104) for ten MRI scanners.
    - *What it predicted:* A request for bids with the same reference, around the date the plan states.
    - *What happened:* 13 May 2024: the [notice](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00289483) with the same reference. **143 days.**
- **How early.** On the bench, a median 70 days. Half come between 38 and 161 days. Tenders slip a median 24.5 days past the planned date.
- **How often right.** On the bench, 6%: 21 of 360 plan lines for medical equipment were followed within 540 days by a tender with the same reference. The true rate can only be higher, because we only count notices we could find. Counted backwards, 722 of 1,092 medical and laboratory goods tenders (66%) quote a plan reference.
- **Baseline.** The bench asks whether the reference comes first. Of the 48 references that appear in a tender, 18 were in one on or before the day the plan line was public. That is over the limit of one in ten.
- **Tuning.** Keep lines whose status is "pending implementation" and whose text names a device.
- **Tomorrow morning.** One source covers Indonesia, Pakistan, Ethiopia, Rwanda and dozens more. 27 are open now.
- **Verdict.** **Partial** on the bench: the hit rate is under 10%, and too many tenders are out before the plan line. Before the bench we called it proven, counted backwards.

### A12. Germany, state of Thüringen: EU-fund project numbers (added Saturday afternoon)

- **What it is.** Each project that the state of Thüringen pays from EU regional funds gets a project number, for example 2024 FGI 0019. Tenders quote it.
- **Where it is public.** The state's public list of funded projects (efre-thueringen.de), 2,713 rows, republished every four months.
- **Real example.**
    - *What we saw:* 10 January 2025: project 2024 FGI 0019 of the University of Jena, a laser laboratory, is in the [list](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx).
    - *What it predicted:* A tender from the university quoting that number.
    - *What happened:* 18 March 2026: a tender for a laser system, [TED 186804-2026](https://ted.europa.eu/en/notice/-/detail/186804-2026), quoting the same number. **432 days.**
- **How early.** Often not early at all. The list is only republished every four months. Of the 55 tenders that quote a project number, 34 were published before their project was on the list. The other 21 came a median 88 days after it. The example above is one of the 21, and an unusually early one: 432 days against a median of 88.
- **How often right.** For research equipment projects: 42 of 77 (55%) have a notice quoting the number, and 32 (42%) an open tender.
- **Baseline.** Not built.
- **Tuning.** Little to tune. The four months between two copies of the list are the limit.
- **Tomorrow morning.** 19 research projects that started since June 2025 have no tender yet, for example an X-ray instrument for the University of Jena worth EUR 680,000.
- **Verdict.** Partial. It has not been on the bench. Counts as of 28 November, 16:00 UTC.

### Wave 3: the code in more countries

On Saturday evening agents ran the same search on more countries and looked up each new shape. Counts are as of 28 November, 17:20 UTC. Where only TED was searched, the hit rate is a lower limit, because TED holds only the large tenders. These are the agents' own counts. They have not been on the bench.

| Register that issues the code | Where | How early (median) | How often right |
|---|---|---|---|
| Federal grant agreements | Brazil | 343 days | 70% (9,837 of 14,055 agreements signed in 2021) |
| Project bank codes, one department | Colombia | 121 days | 55% (149 of 273) |
| Road project numbers in the state transport plan | United States, Texas | 395.5 days | 48% (117 of 246) |
| Public investment codes | Peru | 260 days | 35% (3,533 of 10,166) |
| Funding decisions that carry a project number, checked against the national tender register | Greece | 195 days | 33% (895 of 2,680). For medical supplies 26 of 46 |
| Health programme project list | Romania | 77 days | 29% (66 of 227) |
| Project numbers of a cross-border EU programme | Lithuania, Poland | 233 days | 23% (24 of 104) |
| Recovery-plan funding decisions | Croatia | 179 days | 8% (171 of 2,099). For primary schools 72 of 207 |
| Military construction project numbers in the budget books | United States | about 350 days | Navy 13 of 34, Army 6 of 39 |
| EU grant numbers, nine programmes | EU-wide | 272.5 days | 6% (276 of 4,774). For customs equipment 28 of 85 |
| Project register | Lithuania | 199.5 days | 5% (61 of 1,144). For public bodies 55 of 351 |
| Recovery-plan project codes | Slovakia | 363 days | 5% (42 of 876) |
| Project lists | Latvia | 208 days | 3% (64 of 1,977) |
| Register of supported projects | Hungary | 476 days | 1% (80 of 7,055). For one hospital equipment round 8 of 13 |
| Project numbers in the city's capital plan | United States, New York City | 579 days | 4% (172 of 4,815) |

What this adds:

- The code is not only a European habit. Brazil (70%), Colombia (55%) and Texas (48%) score as high as the best registers in Europe.
- The national register matters. In Greece the same funding decisions get a tender on TED in 6% of cases, and in the national register in 33%.
- A list that holds only public buyers works best. A list full of private companies is weak, because private companies do not have to tender. Romania's older lists scored 40 of 3,651.

Where the search found nothing to follow: France, Sweden, the Netherlands, Belgium, Denmark and Slovenia have no code that a funder issues and a tender repeats. In the United States almost no tender quotes the number of a federal grant: none of 1.2 million notices on the federal portal, and 1 of 80,522 tenders on the portals of states, cities and universities (section 14). The Texas and New York City rows above use project numbers that the state or the city issues itself. Ukraine publishes its plan only a few minutes before the tender. Bulgaria and Estonia have the code in the register and in the tender, but no public date for the day a project became known, so we could not count them.

## 4. Route B: who must say yes

Most countries have no code. So for each country we ask one question. Who has to say yes before this purchase can happen? And what do they publish?

The answer is different in each country. In Czechia it is a ministry commission. In Japan it is the city council. In Finland it is a research funder or a county council. Each of them publishes its decision with a date, and each decision names the buyer and the thing to be bought. In Sweden and the Netherlands we could not read the yes itself. We read what comes right after it: the plan or calendar that the buyer publishes once the purchase is approved.

There is no code to follow in any of these. We match the document to the tender by reading both: same buyer, same thing.

Two cards in this section, B3 and B9, are a different thing. They are early documents that buyers in Japan and China must publish themselves, and nobody approves anything in them. We put them here because they have no code either and are matched by reading, like the rest of this section.

Two results show what a yes is worth:

- **Czechia.** After the commission says yes, 50% of hospitals tender the device within a year. For the same hospitals on random days it is 39%, and for similar hospitals with no yes it is 5%. Card B1 says how it was counted.
- **Japan.** A device named in the city budget is tendered in 58% of cases (14 of 24). At similar hospital operators with no such line it is 11%.

On the bench, no card in this section is proven. The match is by reading, the lists are short, and a big hospital tenders devices often even with no yes behind them. Each card says which pass mark it misses.

### B1. Czechia: the ministry's device commission

- **What it is.** A Czech hospital that wants an expensive device, such as a CT scanner, an MRI scanner or a radiotherapy machine, must first get an opinion from a commission at the Ministry of Health. The ministry publishes every opinion.
- **Where it is public.** The ministry's website. We read 546 opinions.
- **Real example.**
    - *What we saw:* 5 April 2024: the commission publishes a positive [opinion](https://web.archive.org/web/20250804/https://ppo.mzcr.cz/upload/files/jednani-6-brezna-2024-obnovy-4-stanovisko-pk-fakultni-nemocnice-plzen-multidetektorove-ct-660fd6b007bde.pdf) for a CT scanner at the university hospital in Plzeň.
    - *What it predicted:* That hospital will tender a CT scanner. 50% do so within 12 months.
    - *What happened:* 1 July 2024: the hospital's tender for the CT scanner, [TED 390237-2024](https://ted.europa.eu/en/notice/-/detail/390237-2024). **87 days.**
- **How early.** On the bench, a median 132.5 days. Half come between 53 and 237 days after the opinion.
- **How often right.** On the bench, 50% within 12 months (226 of 456 opinions) and 68% within 24 months (218 of 319).
- **Baseline.** 39% for the same hospital and the same kind of device on random days. So an opinion raises the chance from 39% to 50%. That is 1.27 times, and the pass mark is 1.5 times. Against similar hospitals with no opinion the gap is wide: 5% of them tender such a device in the same 12 months. Our audit had used a softer comparison, the same hospital and a different device, and got 47% against 26%. The matching script is not perfect: a hand check of 35 of its matches found 29 right.
- **Tuning.** The knob is how long you keep a prediction open. Nine months gives 41% (194 of 473). Twelve months gives 50%. Twenty-four months gives 68%. That is fewer false alarms, and the price is a vaguer date. An opinion is valid for 36 months. Drop it after that.
- **Tomorrow morning.** Read each new opinion. It names the hospital, the clinic and the device, a median of four months before the tender. 57 are open now.
- **Verdict.** **Partial** on the bench. The hit rate holds, and it is the same on later data: 50% before the cut date and 50% after. It misses one pass mark. Hospitals that ask for a scanner already tender such devices after 39% of random days, so the opinion adds 1.27 times, not 1.5. Before the bench we called it proven.

### B2. Japan: city hospital budgets

- **What it is.** A hospital run by a Japanese city cannot buy a major device until the city council passes a budget. The budget lists each such device by name in a clause on major assets.
- **Where it is public.** The budget bill on the city's website, as a PDF. We read 50 such clauses.
- **Real example.**
    - *What we saw:* 5 February 2025: the [budget bill](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) for the city hospital of Chiba lists a radiotherapy machine.
    - *What it predicted:* The hospital will tender that machine in the budget year that starts in April.
    - *What happened:* 11 April 2025: the [tender](https://www.city.chiba.jp/byoin/kikaku/sinnbyouinnhoushasennchiryousouchi.html) for the radiotherapy machine. **65 days.**
- **How early.** On the bench, a median 118 days. Half come between 38 and 198 days.
- **How often right.** On the bench, 58%: 14 of 24 budget lines at 7 hospital operators were followed by a tender for that device in the budget year. An operator is the city or public body that runs the hospital. Reading six budgets by hand, we found a tender for 24 of the 27 devices they name (89%).
- **Baseline.** 11%. Similar hospital operators with no such budget line tendered that kind of device in the same period 11% of the time. The bench could not draw random days for these operators.
- **Tuning.** The knob is how the clause is read. A person finds devices and tenders that the script does not, so the hit rate by hand is 89% against 58% by script. The script is the only way to cover every city.
- **Tomorrow morning.** Budget bills appear in February. Each line is a named device at a named hospital for the year ahead. 26 are open now.
- **Verdict.** **Partial** on the bench: it has 24 events, and the pass mark is 30. Before the bench we called it proven for city hospitals.

### B3. Japan: draft specifications

- **What it is.** Before a large tender, Japanese national bodies publish a request for product information or a draft of the specification, and invite comments.
- **Where it is public.** Japan's national procurement register.
- **Real example.**
    - *What we saw:* 27 March 2026: a national university publishes a [call for comments](https://www.jetro.go.jp/gov_procurement/national/articles/386097/2026032700300001.html) on the specification of a hospital imaging archive system.
    - *What it predicted:* The tender for the same system, 8 to 19 weeks later.
    - *What happened:* 15 June 2026: the [tender](https://www.jetro.go.jp/gov_procurement/national/articles/395790/2026061500150001.html) for the same system. **80 days.**
- **How early.** On the bench, a median 76 days for the two kinds of notice together, and 58 days after a draft specification alone.
- **How often right.** On the bench, 90% (91 of 101 notices) were followed by the tender within 240 days. After a draft specification alone it is 91% (62 of 68).
- **Baseline.** The bench could draw no random days, because it does not hold every Japanese tender. Among similar buyers with no such notice, fewer than 1 in 100 tendered the same thing in the same window.
- **Tuning.** The two kinds of notice trade time for certainty. The request for information is earlier and less sure. The draft specification is later and nearly sure.
- **Tomorrow morning.** The notice hands you the draft specification and names the unit to contact in 92% of cases. 92 are open now.
- **Verdict.** **Partial** on the bench, for one reason: it has no random-day baseline, and without one it cannot pass. It passes every mark it can be scored on, and it held on later data (89% and 93%). Before the bench we called it proven for Japan.

### B4. Finland: research equipment grants

- **What it is.** Finland's national research funder awards grants for research equipment. The grant text often names the instrument.
- **Where it is public.** The national research information service (research.fi), open to anyone.
- **Real example.**
    - *What we saw:* 4 December 2023: a [grant](https://research.fi/en/results/funding/79803) to the University of Oulu for a "500 MHz NMR spectrometer equipped with a broadband helium-cooled cryoprobe".
    - *What it predicted:* The University of Oulu will tender that instrument.
    - *What happened:* 14 May 2024: the university's tender for the same instrument with the same specification, [TED 283072-2024](https://ted.europa.eu/en/notice/-/detail/283072-2024). **162 days.**
- **How early.** On the bench, a median 230.5 days.
- **How often right.** On the bench, 70%: 30 of 43 grants were followed within two years by a tender for laboratory equipment from the same university.
- **Baseline.** 68% on random days. A university that wins such a grant tenders laboratory equipment in two years out of three anyway.
- **Corrected on Saturday evening (wave 3).** The count above used only the large tenders on TED. An agent repeated it on Finland's national portal, which holds the smaller tenders too. On that portal the test could be run for 18 grants. 8 of the 18 were followed by a matching tender, and 10 of the 18 had one in the three years before. The gap is gone. Large universities buy such instruments all the time. What still works is the exact link: when a tender prints the number of the grant decision, the grant came a median 345 days earlier (34 pairs, from 23 grants over all years). Such tenders are rare. Of 53 projects that the research funder approved from mid-2021 to the end of 2023, 7 were later named in a tender.
- **Tuning.** Keep only grants whose text names an instrument. A grant for "infrastructure" in general tells you nothing you can sell against.
- **Tomorrow morning.** New grants are published once a year. The text is close to the later specification. 20 are open now.
- **Verdict.** **Dead** on the bench: 70% against 68%. Our first test called it proven, with 61% against 35% on 23 grants, and wave 3 had already lowered it to partial. A grant is still worth a call when its text names the instrument. It does not tell you when a tender comes.

### B5. Finland: county device plans

- **What it is.** Finland's health care is run by counties. Each county council adopts an investment plan, and some plans list devices one by one.
- **Where it is public.** The county's own website, in the papers of the council meeting.
- **Real example.**
    - *What we saw:* 27 December 2022: the [investment plan](https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf) of the county around Turku lists a CT scanner.
    - *What it predicted:* A tender for a CT scanner from that county in the plan year, give or take a year.
    - *What happened:* 17 April 2024: the county's tender for a CT scanner, [TED 228181-2024](https://ted.europa.eu/en/notice/-/detail/228181-2024). **477 days.**
- **How early.** On the bench, a median 69 days on 13 pairs. Our earlier figure was 400 days. The bench scores a plan from the latest day it can have become public.
- **How often right.** Not a hit rate yet. The bench holds 13 plan lines that were already matched to a tender, so it cannot say how many lines get none. In our own reading of the plans, 50% of the listed devices got a tender that names the same device.
- **Baseline.** 71% on random days. These counties tender medical devices most of the time.
- **Tuning.** The knob is how strict the match is. Strict gives 50% and no wrong matches. Loose gives 83% and some of those will be a different purchase.
- **Tomorrow morning.** Works only for counties that list devices one by one. Read their plans each December. 23 are open now.
- **Verdict.** **Partial** on the bench: 13 events, all picked because they had a tender. Before the bench we called it proven for those counties.

### B6. Sweden: region purchase plans

- **What it is.** Sweden's health care is run by regions. Some regions publish a plan of the tenders they intend to run, by quarter.
- **Where it is public.** The region's website. We read the plans of three regions.
- **Real example.**
    - *What we saw:* 18 February 2025: the [purchase plan for 2025](http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf) of the southern region Skåne lists radiotherapy machines.
    - *What it predicted:* A tender for radiotherapy machines from that region in 2025.
    - *What happened:* 22 May 2025: the region's tender, [TED 329151-2025](https://ted.europa.eu/en/notice/-/detail/329151-2025). **93 days.**
- **How early.** On the bench, a median 110 to 246 days, depending on the region.
- **How often right.** On the bench: Skåne 64% (36 of 56 plan rows), Västra Götaland 61% (42 of 69), Halland 48% (64 of 134). Each is the share of rows followed by a tender of that kind from the region.
- **Baseline.** The same regions on random days: Skåne 43%, Västra Götaland 48%, Halland 33%. So a plan row raises the chance 1.3 to 1.5 times.
- **Tuning.** The knob is the region. Score each region's old plans first and follow only the regions that keep to them. In Västra Götaland the rows planned for the coming spring did best: 74% (26 of 35).
- **Tomorrow morning.** Download the plan when it is published and filter it for your category. 94 are open now.
- **Verdict.** **Partial** on the bench, for all three regions. Each beats its random days, by 1.27 to 1.50 times, and with so few rows none clearly reaches the pass mark of 1.5. Before the bench we called Skåne and Västra Götaland proven.

### B7. Netherlands: a university's tender calendar

- **What it is.** Utrecht University publishes a calendar of the tenders it plans, with a quarter for each.
- **Where it is public.** The university's website. We used dated copies from the Internet Archive.
- **Real example.**
    - *What we saw:* 6 December 2024: the [calendar](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender) lists "gas and electricity for 2026 and after", planned for the first quarter of 2025.
    - *What it predicted:* A tender for gas and electricity from the university in early 2025.
    - *What happened:* 26 February 2025: the tender "Gas and electricity 2026 to 2027", [TED 127602-2025](https://ted.europa.eu/en/notice/-/detail/127602-2025). **82 days.**
- **How early.** On the bench, a median 103 days. Half come between 82 and 112 days.
- **How often right.** On the bench, 81% (21 of 26 listed items).
- **Baseline.** 30% for the same university on random days, so a calendar item is 2.6 times as good as a random day.
- **Tuning.** One buyer only. The same check works on any buyer that publishes a calendar, and each one needs its own score.
- **Tomorrow morning.** Find the buyers in your market that publish a calendar, and save a dated copy each month.
- **Verdict.** **Partial** on the bench, for one reason: it has 26 events, and the pass mark is 30. It passes every other mark. Before the bench we called it proven for this buyer.

### B8. Ireland: research equipment awards

- **What it is.** Ireland's research funder announces awards for research facilities and names the facility and the host university.
- **Where it is public.** The funder's news pages.
- **Real example.**
    - *What we saw:* 17 January 2024: an [award announcement](https://www.sfi.ie/research-news/news/transformative-research/) names a computing facility for brain research at a Dublin university.
    - *What it predicted:* A tender from the host for that facility.
    - *What happened:* 12 July 2024: a tender for a computing system for that project, [TED 418242-2024](https://ted.europa.eu/en/notice/-/detail/418242-2024). The tender text names the project. **177 days.**
- **How early.** About 100 days.
- **How often right.** 60% (9 of 15 facilities).
- **Baseline.** Not measured.
- **Tuning.** Small sample. Treat the 60% as rough.
- **Tomorrow morning.** Read each award round and note the named facilities.
- **Verdict.** Partial. It has not been on the bench, and with 15 facilities it could not pass there.

### B9. China, Zhejiang province: purchase intentions

- **What it is.** Public buyers in Zhejiang must publish a short notice of each purchase they intend to make, with a budget.
- **Where it is public.** The province's government procurement portal.
- **Real example.**
    - *What we saw:* 9 June 2025: a maternity hospital publishes its [intention](https://zfcg.czt.zj.gov.cn/portal/detail?articleId=Rfh8CvV1fRzfQldH1HZ%2Faw%3D%3D) to buy an ultrasound scanner for CNY 1.2 million.
    - *What it predicted:* A tender for that scanner from that hospital within a few months.
    - *What happened:* 4 September 2025: the hospital's [tender](https://zfcg.czt.zj.gov.cn/portal/detail?articleId=rwqxADPdCRZfgdq1XIOCiQ%3D%3D) for the same scanner. **87 days.**
- **How early.** On the bench, a median 57 days. Half come between 26 and 105 days.
- **How often right.** On the bench, 68% within 180 days (1,270 of 1,859 intentions). Our earlier figure was 28% of 325, matched by the name of the item. The bench matches by buyer and kind of purchase.
- **Baseline.** 52% on random days: these buyers publish such a tender within 180 days of a random day about half the time. Similar buyers with no intention: 23%.
- **Tuning.** The knob is how long you wait: 49% within 90 days (1,035 of 2,106), 68% within 180 days, 83% within a year (926 of 1,119).
- **Tomorrow morning.** Each intention gives the buyer, the item and the budget. 54 are open now.
- **Verdict.** **Partial** on the bench: 1.31 times the random days, and the pass mark is 1.5. Before the bench we called it proven.

### B10. Canada, Québec: research equipment decisions

- **What it is.** Canada's research equipment funder publishes its funding decisions by province. Each names the university and the project.
- **Where it is public.** The funder's website, one PDF per province and round.
- **Real example.**
    - *What we saw:* 10 October 2025: the [list for Québec](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf) names a magnetic resonance instrument at a Montréal university.
    - *What it predicted:* A tender from that university for that instrument.
    - *What happened:* 30 March 2026: the university's [tender](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=bda4ba37-b24d-4a21-9301-3658d3b4072b) on Québec's tender portal. **171 days.** The second agent could open the page but could not read the date from it by script.
- **How early.** On the bench, a median 101 days. Half come between 59 and 174 days.
- **How often right.** On the bench, 89%: 41 of the 46 decisions that name a class of instrument were followed by a tender within a year. Of all 248 decisions, 23% were (56).
- **Baseline.** Not measured. The bench does not hold every tender from Québec.
- **Tuning.** The knob is whether the decision names a class of instrument: 89% when it does, 23% over all decisions.
- **Tomorrow morning.** A short list of named instruments per round. 17 are open now.
- **Verdict.** **Partial** on the bench: no baseline could be built.


We also measured a German state's grant announcements for large hospital devices (row 28 of the table in section 20) and purchase plans in Vietnam and Brazil (row 25).

### How early, and how often right, side by side

![For each main trace: how many days early, and how often a tender followed. A gray bar under a row shows its baseline.](fig/shot4.png)

Two things stand out. First, early and sure do not come together. The surest traces, Japan's draft specifications at 90% and Taiwan at 82%, arrive 76 and 18 days before the tender. The traces that arrive about a year early, Spain's grants and the buyer's own stated date, are right about six times in ten. Second, a hit rate means little without its baseline. In Czechia a yes lifts the rate from 39% to 50%. In Finland a grant does not lift it at all: 70% against 68% (card B4).

### Wave 3: who must say yes, outside health

On Saturday evening agents asked the same question for roads, schools, buses, defence, energy and IT. They measured 46 kinds of yes in 8 countries: Finland, Denmark, Sweden, Norway, Germany, the Netherlands, Estonia and the United States. Each was counted the same way: how many were followed by a tender, and how early. Each row also has a baseline, and it is not built the same way in every row. In some rows the same search was run on the months before the yes. In others it was run on other dates, or on similar bodies that got no yes. So a baseline can be counted on a different number of cases than the hit rate. These are the agents' own counts. They have not been on the bench. Counts are as of 28 November, 17:16 UTC.

| Who says yes | Best example | How often right | Baseline | How early (median) |
|---|---|---|---|---|
| Parliament, for one named project | Finland: a budget line that lets the transport agency sign contracts for one named road | 30 of 37 | 5 of 37 | 204 days |
| Parliament, for one named project | Denmark: a construction act for one project | 12 of 13 | 4 of 13 | 171 days |
| Parliament, for one named project | United States: the defence budget's list of construction projects | 41 of 132 within two years | 5 of 132 | 338 days |
| A funder, by list | Germany: the federal list of bus operators that get a grant for electric buses | 71 of 151 within nine months | 19 of 151 | 125 days |
| A funder, by list | Finland: the ministry's four-year plan for sports halls and pools | 29 of 88 within two years | 9 of 88 | 254 days |
| A regulator | Finland: the transport agency approves a road or rail plan | 26 of 97 within two years | 30 of 289 | 224 days |
| A city or county board, at an early step | Finland: the board approves the needs assessment or project plan of a building | 35 of 210 within two years | 18 of 204 | 261 days |
| A city or county board, at the last step | Finland, Helsinki: the board approves the terms of a tender | 53 of 70 | 9 of 75 | 9 days |
| An independent reviewer | Netherlands: the state review board for large IT projects | 2 of 48 within a year | Not measured. For 7 of them the tender was already out before the review | Does not apply |

What we learned:

- The best yes is the one that a parliament or a government gives to one named project.
- The yes closest to the tender is nearly certain, and it gives days, not months.
- Some approvals that look early come after the tender, because the buyer tenders "subject to approval". Helsinki's building plans fail this way. So do Sweden's list of projects that "may start construction" and the spending papers of Denmark's finance committee. In those cases, watch the approval one step earlier.
- A funder's first list works, and its later list of payments does not. Finland's sports plan comes before the tender. The grant list a year later comes after it: the tender came first for 25 of 34.
- IT is the hardest sector. Reviews of IT projects are published after the tender, or the purchase goes through a standing contract and never gets a tender of its own.

Two examples, with both ends linked:

- **One road, a chain of yeses (Finland).** 26 June 2024: the transport agency [approves the plan](https://vayliensuunnittelu.fi/s/mmv6/hyvaksymispaatos) for a stretch of highway 12. 23 September 2024: the government's [budget proposal](https://budjetti.vm.fi/indox/sisalto.jsp?year=2025&lang=fi&maindoc=/2025/tae/hallituksenEsitys/hallituksenEsitys.xml&id=/2025/tae/hallituksenEsitys/YksityiskohtaisetPerustelut/31/10/77/77.html) gives the agency the right to sign contracts for it. 25 February 2025: the first tender, [TED 125737-2025](https://ted.europa.eu/en/notice/-/detail/125737-2025), **155 days** after the budget line. 24 July 2025: the tender for the works, [TED 483381-2025](https://ted.europa.eu/en/notice/-/detail/483381-2025), **304 days** after it.
- **A funder's list (Germany).** 24 February 2026: the federal transport ministry publishes its [list of 151 bus operators](https://www.bmv.de/SharedDocs/DE/Anlage/K/presse/zuwendungsempfaenger-busse-und-infrastruktur-2025.pdf?__blob=publicationFile) that get a grant for electric buses. The line for the operator in Düsseldorf says 75 buses. **31 days** later that operator publishes [TED 212909-2026](https://ted.europa.eu/en/notice/-/detail/212909-2026) for 40 long and 35 standard battery buses: 75 in all.

## 5. Listen

### L1. Listen: what is said in council meetings

- **What it is.** County councils in Finland stream their meetings. The video site adds captions by machine. A script searches the captions for talk of tenders. Some of what is said aloud is never written down.
- **Where it is public.** The video channels of 16 Finnish county councils. 358 meeting videos, 315 of them with captions.
- **Real example.**
    - *What we saw:* 3 November 2025: in the question hour of a county council in western Finland, the county's procurement director says: "we intend to publish a new invitation to tender right at the start of the year". It is about short-term care services. [Video, at 29 minutes](https://www.youtube.com/watch?v=CChCBaIVFrs&t=1749s).
    - *What it predicted:* A new tender for those services from that county in early 2026.
    - *What happened:* 6 February 2026: the tender, [TED 87730-2026](https://ted.europa.eu/en/notice/-/detail/87730-2026). Its title says "re-opening 2026". **95 days.** The 36-page written minutes of the meeting do not contain the director's sentence.
- **How early.** On the bench, a median 33 days on 13 pairs. A formal agenda item "approve the invitation to tender" means a tender in 3 to 8 days (4 of 4).
- **How often right.** On the bench, 13 of 15 spoken statements were followed within a year by a tender of that kind from the same body.
- **Baseline.** 79% on random days. These counties and cities tender such services most of the year.
- **Tuning.** The knob is the word list. More words find more statements and more noise. Statements with a time in them ("early next year") are the ones worth keeping.
- **Tomorrow morning.** Works the day after each meeting. It needs the local language and a list of your product words.
- **Verdict.** **Dead** on the bench as a rule: 87% against 79% on random days, on 15 statements. What survives is the single case: a statement names the service and the season, and no register does that. Before the bench we called it partial.


### Wave 3: listening in seven countries

On Saturday evening agents ran the same method on council, board and committee meetings in six more countries. These are the agents' own counts. They have not been on the bench. Counts are as of 28 November, 17:16 UTC.

- **192 pairs** of a spoken sentence and a later tender. The agents first found 217, and a second reading removed 25 (see "Checked twice" below). The 192 by country: United Kingdom 49, Denmark 43, United States 36, Sweden 25, Norway 16, Finland 13 and Ireland 10.
- **How early.** A median 109 days from the sentence to the tender.
- **How often right.** We drew 34 statements at random. 6 could not be judged. Of the other 28, a tender followed for 21 (75%). Run by script alone, with nobody reading, the rate is 26% (446 of 1,733 statements). That is a lower limit, because small local tenders are missing from our tender data.
- **Baseline.** 1.0%. As a control we paired each of the same 1,733 statements with a buyer it does not belong to, in the same country. That matched a tender 17 times.
- **Only said aloud.** For 136 pairs we found the written minutes and read them. In 22 the sentence is not in the minutes.
- **Checked twice.** A second agent re-read the captions and the tender for 167 of the 217 pairs. It confirmed 124, kept 18 as weak and removed 25. Most of the 25 were true, but a written notice of the same purchase was already public before the meeting. The other 50 pairs have not been re-read yet.

Only one of the 192 pairs is about a medical device. What councils say aloud is mostly about services, buildings and transport.

## 6. Look

This section is about free satellite images. First, a caution. The clearest early sign of a new hospital is the tender to build it. Any supplier can read that notice, and we tested it as a trace of its own (row 37 in section 20). Satellite images do not replace it. They add two things.

- **A free progress check.** Once a new building is known, the images show how far it has come. The equipment for a new building is bought before it opens (see the tuning line on card K1).
- **A way to find sites.** Cleared ground shows building sites that we have no notice for.

![Three free satellite images of one site in Finland: forest, bare soil eighteen days later, and the hospital building two summers on.](fig/shot5.png)

**Wave 3 put numbers on this caution.** On Saturday evening an agent dated the start of works from orbit at 817 public building sites in six Nordic and Baltic countries. It then looked for the tenders that fill each building: furniture, equipment, IT. We call these fit-out tenders. Counts are as of 28 November, 17:11 UTC.

- **As a blind alarm it is weak.** Of 537 dated sites with two years to follow, a fit-out tender that names the building was found for 47 (9%). For hospitals it was 15 of 46. For kindergartens, 1 of 92.
- **The tender to build comes first.** At 52 sites we have both dates. There the notice for the building works came a median 393.5 days before the ground was cleared. We found only one site where the image came first: a care home built by a private company.
- **What orbit adds is a better date for projects that stall.** We predicted the date of the first fit-out tender in two ways: by counting a fixed number of days from the works notice, and by counting a fixed number of days from the first image of bare ground. The fixed number is the median wait at the other sites. Counted from the works notice, the prediction is off by a median 307.5 days. Counted from the image, it is off by 286 days. Measured as an average, the error falls from 429 days to 301. The average falls more than the median because some projects stall for years between the works tender and the first digger, and the image shows when work really began.
- **Three other things seen from orbit.** Two are dead: the light a site gives off at night, and how full its car park is. Neither changed before a tender. Radar images are partial. They work in winter, and they show when the frame of the building goes up, about four months after the clearing.
- **Air photos do more than satellites.** A city's yearly air photo is sharp enough to show the frame, the roof and the cranes. That gives the stage of the building, and the stage says which tender is next (section 15).

### K1. Look: ground cleared, seen from orbit

- **What it is.** A new hospital takes years to build, and its equipment is tendered while it goes up. The first visible step is cleared ground. A European satellite called Sentinel-2 photographs every place on Earth every five days, and the images are free. We date the clearing with one rule. A satellite can measure how green a plot is. When the summer greenness of the plot falls to half of what it was, and stays there, the ground has been cleared.
- **Where it is public.** The open Sentinel-2 archive. We found the building sites from tags on the open map OpenStreetMap: 27 hospital sites under construction in five countries.
- **Real example.**
    - *What we saw:* 13 August 2021: the [satellite image](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_34VFN_20210813_1_L2A) shows bare soil at a site in Hämeenlinna, Finland, that was forest on 26 July.
    - *What it predicted:* A hospital is being built here. Its scanners will be tendered two to three years later.
    - *What happened:* 30 November 2023: the tender for the new hospital's MRI and CT scanners, [TED 727330-2023](https://ted.europa.eu/en/notice/-/detail/727330-2023). **839 days**, about 28 months.
- **How early.** At this hospital, the imaging tenders came 27 to 31 months after the ground was cleared.
- **How often right.** One hospital checked so far. That is why we call it a watchlist, not a proven rule. At this hospital the buyer's first notice about the scanners, a prior notice, came 252 days after the ground was cleared. So someone watching the images knew of the building eight months before that notice.
- **Baseline.** Not measured.
- **Tuning.** At the example site the clearing falls between two images 18 days apart. At the other sites the rule is less exact and dates the start of works to within 2 to 9 months. Where the owner has published an opening date, that date is a better clock than the images (row 36 in section 20). We checked 43 tenders at 12 new buildings. Large scanners were tendered a little over two years before opening day. Laboratory instruments and furniture came in the last 13 months.
- **Tomorrow morning.** A list of 27 sites to watch. When a site is found, the owner and the opening date are usually one search away.
- **Verdict.** Partial. One hospital checked. The tender to build the hospital is the clearer trace. The satellite shows how far the building has come. The bench holds two events for this trace, too few to score.


## 7. The sudden ones

Some purchases have no long history. Something breaks, and the buyer has to act. Most of these traces give less warning, and they work in any sector. One of them is different: the buyer itself says when its next tender will come (card S2). One of them looked obvious and turned out dead: the cyber attack (card S3).

### S1. A tender that ends with no winner

- **What it is.** Sometimes a tender closes and nobody wins: no bids, or none that qualified. The buyer still needs the thing. The result notice says so in public.
- **Where it is public.** Result notices on TED, all countries, all sectors.
- **Real example.**
    - *What we saw:* 4 September 2026: a result notice from a regional hospital in Poland, [TED 610431-2026](https://ted.europa.eu/en/notice/-/detail/610431-2026). Its tender for medical equipment ended with no winner.
    - *What it predicted:* The same hospital will tender the same equipment again within 90 days. For medical and laboratory tenders 39% do.
    - *What happened:* 30 September 2026: the new tender, [TED 672644-2026](https://ted.europa.eu/en/notice/-/detail/672644-2026). **26 days.**
- **How early.** On the bench, a median 29 days. Half of the new tenders come between 11 and 48 days after the notice.
- **How often right.** On the bench, 30% within 90 days (119 of 395). The 395 are the no-winner notices in the challenge's data set, and each was followed on all of TED. The match is the same buyer and a similar title, and a hand check of 17 matches found 11 true. The audit counted 28% (112 of 395) with a slightly stricter match. For medical and laboratory equipment, in our own count, it is 39% (39 of 101).
- **Baseline.** 8% for the same buyers on random days. After a normal award it is 4% (14 of 353).
- **Tuning.** The knob is the window. Thirty days: 14% (94 of 683). Ninety days: 30%. 180 days: 36% (86 of 238).
- **Tomorrow morning.** A second chance, often with easier terms, for a supplier who did not bid the first time. 105 are open now.
- **Verdict.** **Partial** on the bench, for one reason: the median warning is 29 days, and the pass mark is 30. The hit rate is 3.8 times the random days. This card rests on 395 notices. Section 8 repeats the test on all of TED.

### S2. The buyer states the date of its next tender

- **What it is.** A tender notice has a field where the buyer can say that the purchase will come again, and when. Few suppliers read it.
- **Where it is public.** Tender notices on TED.
- **Real example.**
    - *What we saw:* 7 February 2024: a notice from a hospital in Poland for laboratory supplies, [TED 78714-2024](https://ted.europa.eu/en/notice/-/detail/78714-2024), states the year of the next tender.
    - *What it predicted:* A tender for laboratory supplies from that hospital in the stated year.
    - *What happened:* 4 March 2026: the tender, [TED 152280-2026](https://ted.europa.eu/en/notice/-/detail/152280-2026), in the year the buyer had stated. **756 days.**
- **How early.** On the bench, a median 357 days. Half come between 289 and 452 days.
- **How often right.** On the bench, 66% across all sectors (549 of 835): a tender from the same buyer in the same product category came within 90 days of the stated date. For medical and laboratory equipment, in our own count, it is 87% (103 of 119).
- **Baseline.** 41% on random days, so the stated date is 1.62 times as good as a random one. For similar buyers with no such statement it is 20%. Our earlier comparison was a placebo, a window of the same width moved to another date, and it gave 50%. The bench draws 20 random days for each notice and leaves out days whose window overlaps the stated one.
- **Tuning.** Keep only notices that state a time in words ("the next tenders are published in autumn 2025"). Some notices only say that the purchase will come again, with no time. Those are no use: they were followed by a new tender slightly less often (31.0%) than notices that said nothing about a next purchase (34.2%). A second knob is how close to the stated date a tender must fall. Within 30 days: 52%. Within 90 days: 66%. Within 270 days: 78%, which is only 1.23 times the random days.
- **Tomorrow morning.** Rare, and exact when it appears. It covers about 0.1% of medical and laboratory tenders.
- **Verdict.** **Proven** on the bench, across all sectors, and it held on later data (67% and 64%). It is rare: it covers about 0.1% of medical and laboratory tenders.

### S3. A cyber attack on a public body (dead)

- **What it is.** After an attack, a public body has to rebuild its systems, and news of the attack is public at once. It looked like an obvious trace. It is not one.
- **Where it is public.** News reports and the body's own statements.
- **Real example.**
    - *What we saw:* 25 March 2023: a [report](https://borncity.com/blog/2023/03/25/mnchener-helmholtz-zentrum-durch-cyberangriff-lahm-gelegt/) that a research centre in Munich was shut down by a cyber attack.
    - *What it predicted:* IT purchases to rebuild, with the attack given as the reason.
    - *What happened:* 18 April 2024: a tender for IT support, [TED 230701-2024](https://ted.europa.eu/en/notice/-/detail/230701-2024). The notice gives "a cyber attack on 15.03.2023" as the reason. **390 days.** One true case, which proves nothing about the rate.
- **How early.** Does not apply.
- **How often right.** On the bench, 12 of the 14 attacked bodies it could score tendered IT in the year after the attack. That number means little, as the baseline shows.
- **Baseline.** 73% on random days. The audit had found the same in another way: 14 of the 16 bodies ran an open IT tender in the 12 months before the attack, and 13 of the 16 in the 12 months after.
- **Tuning.** Nothing to tune.
- **Tomorrow morning.** Do not use an attack to predict a tender. These bodies buy IT every year anyway.
- **Verdict.** **Dead**, in the audit and on the bench (section 2).

### S4. A public building fails

- **What it is.** A school or a clinic is closed for bad indoor air or a structural fault. The users need temporary premises, and those are tendered.
- **Where it is public.** Local news and council papers. Measured in Finland.
- **Real example.**
    - *What we saw:* 12 March 2025: a [news report](https://yle.fi/a/74-20149227) of indoor air problems at a school in a Finnish town.
    - *What it predicted:* A tender for temporary premises for that school.
    - *What happened:* 17 April 2025: the town's tender for temporary school premises, [TED 254194-2025](https://ted.europa.eu/en/notice/-/detail/254194-2025). The tender text names the indoor air problem. **36 days.**
- **How early.** On the bench, a median 199.5 days.
- **How often right.** Measured backwards only. Of 12 tenders for temporary premises caused by a failure, 10 had a public, dated warning first. The bench holds 11 failures that were already matched to a tender, so it cannot give a hit rate.
- **Baseline.** 48% on random days, on 11 events.
- **Tuning.** We have no forward rate yet. Until we do, treat a report as a lead to check.
- **Tomorrow morning.** For suppliers of modular buildings and of the equipment that moves with the users.
- **Verdict.** **Partial** on the bench: 11 events, all picked because they had a tender.

### S5. A court cancels an award

- **What it is.** A losing bidder can take an award to court. If the court cancels it, the buyer often has to start again.
- **Where it is public.** The published rulings of Finland's Market Court.
- **Real example.**
    - *What we saw:* 8 April 2026: [ruling MAO:176/2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao176-2026/) cancels the award of a ferry service in Helsinki.
    - *What it predicted:* A new tender for the same ferry service from the same buyer.
    - *What happened:* 27 August 2026: the new tender for the ferry service, [TED 591119-2026](https://ted.europa.eu/en/notice/-/detail/591119-2026). **141 days.**
- **How early.** On the bench, a median 62 days after the ruling. In the count of section 13, which follows each ruling for a year, it is 117.5 days.
- **How often right.** On the bench, 56%: after 35 of 62 rulings from 2025 and 2026, the same buyer published a tender in the same product category within 240 days. In wave 3 an agent asked a stricter question of every ruling from 2019 to 2024: was the same purchase tendered again within a year? 295 rulings cancelled an award, and 110 of them (37.3%) led to such a tender. That count has not been on the bench (section 13).
- **Baseline.** On the bench, 47% on random days: these buyers tender in the same category about half the time anyway. For the stricter question the comparison is appeals that the court dismissed: 2.9% (17 of 583).
- **Tuning.** Read what the ruling orders. When it says the buyer must run a new competition, 47.3% do (89 of 188). When it tells the buyer to score the same bids again, 17.2% do (16 of 93).
- **Tomorrow morning.** A short list. Each ruling names the buyer and what went wrong, so the next specification is partly known.
- **Verdict.** **Partial** on the bench: 56% against 47% on random days. The stricter count of section 13, the same purchase tendered again, shows a far wider gap (37.3% against 2.9%), and it has not been on the bench.


Section 8 takes this trace, a tender with no winner, and measures it on every such notice on TED. Viran asked for that test.

Four more traces of this kind were tested. They have a row in the table in section 20 and no card.

- **A maker stops selling a product line.** After one maker left the market for heart-lung machines, tenders for such machines rose to 3.0 times the level of a comparison group: similar kinds of device where no maker had left. Three other exits showed no rise.
- **A software maker's end-of-support date.** The idea: whoever owns the product must replace it before that date. As a predictor it is weak. We predicted a tender for every known owner of the product, and only 6% tendered. The buyers that do replace the product act early. 30 of them quote the end-of-support date in their tenders. Those tenders were published a median 839 days before that date.
- **A buyer starts paying a tender consultant.** 8% tender within a year, which is 2.3 times the baseline.
- **Job adverts that say equipment "will be procured".** 3 of 5 had a matching tender, but the adverts came a median 72.5 days after it. No use.

## 8. Cancelled tenders (Viran asked for this test)

On the call, Viran asked us to test cancelled tenders. Card S1 already says that a tender with no winner often comes back, but it rests on 395 notices. On Saturday evening an agent ran the same test on every such notice that TED published in 2024 and 2025. Counts are as of 28 November, 17:50 UTC. The audit has not re-opened them.

One word first. A tender is often split into **lots**: parts that a supplier can bid for one at a time, such as "lot 1, the scanner" and "lot 2, its service contract". The result notice gives the outcome of each lot. In this section a **cancelled tender** is a result notice in which at least one lot ended with no winner. Either the buyer withdrew the tender, or no bid came that it could accept.

### C1. A cancelled tender comes back

- **What it is.** The buyer still needs the thing, so it tenders again. The second tender is usually a near copy of the first.
- **Where it is public.** Result notices on TED. For each lot, one field says whether there was a winner. A second field gives the buyer's reason, picked from a fixed list.
- **Real example.**
    - *What we saw:* 30 September 2025: a Czech hospital's tender for an MRI scanner ends with no winner, [TED 638957-2025](https://ted.europa.eu/en/notice/-/detail/638957-2025). The stated reason: only one bid could be accepted.
    - *What it predicted:* The hospital tenders the same scanner again within a year. With that reason, 41.5% do.
    - *What happened:* 10 October 2025: the new tender, [TED 667184-2025](https://ted.europa.eu/en/notice/-/detail/667184-2025), with the same budget. **10 days.** Its title says "third announcement", so the hospital had failed before, and each failure was a public notice.
- **How early.** On the bench, the new tender comes a median of 25 days after the notice that reports the cancellation. Half come between 8 and 64 days after it. The count on every notice, below, follows each one for a year, and its median is 40 days.
- **How often right.** On the bench, 32% within 180 days: 954 of a fixed sample of 3,000 notices in which no lot got a winner. A match means the same buyer, the same product category and a title that starts the same way. It held on later data: 32% for the earlier notices and 31% for the later ones.
    - A second agent counted every such notice on TED from 2024 and 2025, with a stricter match (a title that is 92% alike): 18.3% within 90 days and 27.1% within a year, 18,320 of 67,676 notices.
    - Another 14,357 notices were left out of that count, because the new tender was already published when the notice appeared. Buyers report a cancellation late, a median of 86 days after the tender it closes.
- **Baseline.** On the bench, 10% for the same buyers on random days, so a cancelled tender is 3.3 times as good as a random day. In the count on every notice, the comparison is tenders in which every lot found a winner: 1.4% within 90 days and 5.8% within a year (393,145 notices).
- **Tuning.** On the bench the knob is the window: 90 days gives 26% and 4.1 times the random days, a year gives 36% and 2.6 times. The better knob is which cancellations raise an alert. See the two tables below.
- **Tomorrow morning.** 654 medical and laboratory tenders were cancelled in the last 90 days, with no lot awarded and no new tender yet. 102 of them pass the cautious filter below. Call in the first weeks. After 90 quiet days, only one in ten still comes back.
- **Verdict.** **Partial** on the bench, for one reason: the median warning is 25 days, and the pass mark is 30. It passes the other five. A second agent also checked matches by reading them (below). The limits: the warning is weeks, and about two cancelled tenders in three do not come back within 180 days.

### Four counts, one finding

Our film says 28% against 4.7%. Card S1 says 30% against 8%. Card C1 says 32% against 10%. One more count below says 18.3% against 1.4%. All four count the same thing: a tender ends with no winner, and the same buyer asks again. They differ in the sample and in the rule. The figure this report uses is the bench's on card C1: 32% against 10%.

| Who counted, and on what | The rule | Came back | Compared with |
|---|---|---|---|
| The bench, on 3,000 no-winner notices from TED (card C1) | Same buyer, same object, within 180 days | 32% (954 of 3,000) | 10% for the same buyers on random days |
| The bench, on the 395 no-winner notices in the challenge's data set (card S1) | Same buyer, same kind of thing, within 90 days | 30% (119 of 395) | 8% on random days. 4% (14 of 353) after normal awards |
| Our first count on the same 395. The audit redid it, and the film quotes it | Same buyer, same kind of thing, similar title, within 90 days | 28% (112 of 395) | 4.7% (17 of 362) after normal awards |
| The cancellations agent, on every no-winner notice on TED in 2024 and 2025 | Same buyer, same kind of thing, similar title | 18.3% of 67,676 within 90 days. 27.1% within a year | After normal awards: 1.4% of 393,145 within 90 days. 5.8% within a year |

The sample of 395 is small, and one in four of its notices is medical or laboratory, a sector that comes back more often than most (see below). The last row is the whole of TED. In all four, a cancelled tender comes back several times more often than its comparison.

### The knob: the stated reason

The first cut is whether the whole tender failed. Where no lot was awarded, 31.9% come back within a year (13,541 of 42,504). Where only some lots failed, 19% do, and a hand check found that most of those matches were the buyer's next routine round. So drop them.

Among the tenders that failed as a whole, the buyer's stated reason sorts the rest.

| Stated reason (no lot awarded) | Notices | New tender within a year | Median days |
|---|---|---|---|
| Error in the procedure | 2,924 | 43.2% | 21 |
| Only one bid could be accepted | 1,505 | 41.5% | 23 |
| Not enough money: the bids were over budget | 3,192 | 36.6% | 27 |
| All bids rejected | 7,239 | 34.4% | 26 |
| No bids came | 10,004 | 28.6% | 39 |
| The need changed | 4,306 | 24.5% | 28 |
| *For comparison: only some lots failed* | 25,172 | 19% | 122 |
| *Baseline: every lot awarded* | 393,145 | 5.8% | 213 |

Two common beliefs do not hold. Lack of money is not the usual reason: buyers state it in 6.7% of the notices. And "the need changed" does not mean the need is gone: one in four of those comes back.

We wrote three settings using the 2024 notices and scored them on 2025.

| Setting | Which cancellations raise an alert | Right within a year, 2024 | Right within a year, 2025 | Alerts in 2025 |
|---|---|---|---|---|
| Cautious | No lot awarded, and one of the top three reasons above, or the buyer ticked "will be tendered again" | 38% | 40.6% | 4,854 |
| Balanced | No lot awarded | 31% | 32.7% | 21,552 |
| Wide | Any lot with no winner | 26.4% | 27.9% | 35,219 |

For medical and laboratory tenders the cautious setting is right 46.3% of the time, against a baseline of 8.0%.

### Checked by reading

A second agent read 370 cases from 2025. It was not told which group a case came from.

- Whole tender failed, and the script found a new tender: 133 of 154 were the same purchase coming back (86%).
- Only some lots failed, and the script found a new tender: 11 of 46.
- Normal award, and the script found a new tender: 7 of 50. The baseline is mostly routine re-buying, so the real gap is wider than the tables show.
- Whole tender failed, and the script found nothing: in 16 of 80 a new tender had come under a changed title.

Put together, about 42 in 100 tenders that fail as a whole come back on TED within a year, and about 58 do not. Some of those 58 return below the size at which a tender must go to TED, where TED cannot see them.

### What the cancelled tender tells a supplier

No other trace in this report hands over this much, because the first round already happened in public.

- **The requirements.** The first tender is still on TED for 78% of the notices, with its documents. The second usually repeats them.
- **How many bid.** 47% of the notices give the number of bids. Only 5.5% name the bidders.
- **The budget.** 45% state a value. The new tender mostly keeps it. After "no bids came", 660 of 1,320 kept the budget and 391 raised it. A buyer that raises it does so by about 30%.
- **The second round is thinner.** 30% of the new tenders fail again (3,160 of 10,563). Of repeat tenders that follow a normal award, 17% fail.
- **Some skip the tender.** After "no bids came", 4.5% of buyers award the contract with no new tender (988 of 21,844). That is the case to phone the buyer about at once.

### The same test in other places

| Place | Cancelled tenders | New tender within a year | Baseline | Median days |
|---|---|---|---|---|
| Finland, national portal, 2018 to 2026 | 5,943 | 32.8% | 1.4% | 14 |
| Norway, national portal, 2017 to 2026 | 7,121 | 18.3% | 0.5% | 15 |
| United States, federal portal, 2019 to 2025 | 3,613 | 26.8% | 12.7% | 35 |

In the United States a cancellation only doubles the chance, because federal offices buy the same items again all the time.

### A finding about the challenge's data set

Viran's data set gives each notice a type, and two of the types are "cancellation" and "award". The type cannot be trusted for this trace.

- Of the 66 TED notices typed "cancellation", 31 are ordinary awards in which every lot has a winner.
- 792 TED notices typed "award" hold at least one lot with no winner. Those are real cancellations filed under another label.

The safe test is the field that gives each lot's outcome. Counted that way, 331 of the 8,615 tenders in the data set (3.8%) follow an earlier cancellation by the same buyer. For medical and laboratory tenders it is 145 of 2,917 (5.0%).

## 9. Re-tenders and new demand: what this adds to contract end dates

Viran already tracks the date on which each contract ends, and the number of renewals it allows. That predicts a **re-tender**: the same thing bought again. The other kind is **new demand**: a purchase with no contract before it. Viran told the teams that both matter. A re-tender is more certain. New demand is more open, because the requirements have not yet been written around the current supplier.

Here is what our traces add to an end date.

| Kind of purchase | What an end date tells you | What our traces add |
|---|---|---|
| New demand | Nothing. There is no earlier contract. | Routes A and B: new money and new approvals (sections 3 and 4). Council statements, cleared ground and published opening dates (sections 5 and 6). |
| A re-tender that comes off schedule | Nothing. The contract had not ended. | A tender with no winner, a cancelled award, a failed building, a maker leaving the market (section 7). |
| A re-tender on schedule | The date, if the contract is not extended. | The buyer's own stated next date, and the buyer's past rhythm (below). |

On Saturday we measured two things: how good a clock the contract's stated length is, and whether one simple rule does better. Both use only fields that Viran's data set already has: buyer, title, category and date. Both were run on the 1.2 million tenders in our copy of TED. The copy has 3.3 million notices, and not every notice is a tender: many are awards or corrections. Counts are as of 28 November, 16:00 UTC.

- **The contract's stated length.** If a tender says the contract runs 12 months, expect the next tender 12 months later, give or take 75 days. Result: 10% of 61,216 cases on the years the rule was built on, and 15% of 5,162 on the following year. The placebo, the same window moved half a year away, catches 4 to 6%. So the stated length is real information, about three times the placebo, and still wrong more than eight times in ten. In France, Spain and Italy it is near zero, because one-year contracts there are routinely renewed.
- **Two years in a row means a third.** If a buyer has published a tender with the same title in two years running, about a year apart, expect a third one a year after the second. Result: 46.7% of 5,290 cases, and 47.3% of 8,638 on the following year, which the rule had not seen. The placebo, the same window moved half a year away, catches 22 to 28%. A buyer that has tendered a title only once tenders it again a year later in 3 to 4% of cases. Against its placebo, the rule works best for fuel and energy (50.5% against 5.2%), insurance (46.3% against 5.2%) and waste and cleaning (50.4% against 12.5%). It does not work for medical supplies (62.7% against 58.0%), because those buyers tender the same thing all year.

So the buyer's rhythm is a better clock than the stated contract length, outside medical supplies. For medical and laboratory equipment, which is bought once and kept for ten years or more, the traces of new demand in sections 3 to 6 are the ones that matter.

### Wave 3: what option periods do to the clock

Viran asked two things on the call. How much do renewals add? And how wide must the window be? An option period is a renewal that the contract already allows: "two years, plus one, plus one". On Saturday evening agents measured this in three places.

- **Finland, every tender on the national portal.** 3,362 contracts from 2019 to 2022 that were tendered again. We call a prediction right when the new tender comes between 12 months before the predicted date and 3 months after it. For the 1,529 contracts with option periods, the stated end date alone is right 19.6% of the time. A cruder guess does better. Ignore the end date and say that every contract is tendered again 1,090 days after its last tender, the median gap in these data. That is right 27.6% of the time. The end date plus all option periods is right 52.6% of the time. Buyers use all their options in about seven cases out of ten (section 13 has the table).
- **United States, veterans' hospitals.** 194 tenders quote the number of the contract they replace. We tried three dates. The end of the first period, before any option: right for 17% of them. The last possible end date, with every option used: 52%. The current end date in the federal contract register, which the buyer moves forward each time it uses an option: 68%.
- **United States, schools and libraries.** These buyers must file each year how many extensions a contract has left. When a contract expires with no extension left, 80% tender the next year (16,309 of 20,334). When it expires but can still be extended, 43% do. When the contract runs on and does not expire that year, 17% do (6,268 of 36,852). The 17% is the baseline.

So an end date without its options points at the wrong year. The number of extensions left is the field to collect.

Three limits, all from the Finnish count:

- **The window must be wide.** To catch 80% of re-tenders the window has to be about three and a half years wide. That holds whether you count from the stated end date or from the end date plus options. About three re-tenders in ten land within five months of the end date plus options. About three in ten are not timed by the contract at all: they come early or late for reasons the contract does not show.
- **The clock covers few tenders.** Of 15,234 Finnish tenders for services and supplies in 2025 and 2026, 1,159 (7.6%) fell inside a window that an earlier contract predicted. For medical supplies it was 67 of 1,040.
- **Buyers change their name.** On 1 January 2023 Finland's hospital districts became new bodies with new company numbers. Following the old body to the new one raises the re-tenders found for medical supplies from 196 to 275, out of 1,020 contracts.

### The end date on the bench

A contract's end date is the first idea in Viran's brief. So the bench scored it as written, and then in tighter forms. The events are award notices on TED that state one clear end date.

| Rule | Tender followed | Random days | Verdict |
|---|---|---|---|
| As first written: the same buyer tenders in the same product category, from 12 months before the end date to 3 months after | 70% (2,980 of 4,277) | 59% | Partial |
| The same, for contracts that state they cannot be renewed | 71% (1,799 of 2,549) | 60% | Partial |
| Contracts with option years, counted from the first end date | 39% | 37% | Dead |
| Contracts with option years, counted from the last possible end date | 63% | 58% | Dead |
| Medical and laboratory categories only | 88% | 79% | Dead: these buyers tender in their category all year |
| Tightened: the contract cannot be renewed, and the new tender's title starts the same way. From 6 months before the end date to 2 months after | 32% (360 of 1,119) | 21% | **Proven** |

Three things follow.

- **A buyer and a product category are too coarse.** Most buyers tender in the same category every year, so the end date adds little: 1.18 times the random days.
- **The same object near a stated end date is a rule to act on.** It is 1.52 times the random days, and it held on later data (34% for the earlier awards, 28% for the later ones). The knob is how far from the end date a tender may fall. From 4 months before to 1 month after: 27% (328 of 1,215), which is 1.71 times the random days. From 12 months before to 3 months after: 36% (383 of 1,052), which is 1.34 times.
- **Option years break the date.** That fits the Finnish and American counts above. The bench's "dead" is for the loose match, any tender in the category. The Finnish count follows the same contract, and there the end date plus options is the best of the three guesses.

The bench also scored the idea that service contracts come back every four years. It does not hold: 37% of 4,305 against 40% on random days. Dead.

## 10. Tuning: fewer false alarms, or fewer misses

A watch service can be wrong in two ways. A **false alarm** is a trace that no tender follows. A **miss** is a tender that came with no trace before it. Viran told the teams that misses are somewhat worse than false alarms, that too many false alarms are bad as well, and asked what to tune. This section is the answer.

### The four knobs

1. **Which traces you switch on.** Every kind of trace has a hit rate from the bench. Switch on only the kinds that were right about six times in ten or more, and a medical supplier's list shrinks from about 3,900 open predictions to about 500. Those kinds include Japan's draft specifications (90%), Québec's decisions that name an instrument (89%), Taiwan (82%), the Dutch calendar (81%), Zhejiang (68%), two Swedish regions (64% and 61%), Japan's budgets (58%) and Spain's grants (58%). Switch on everything, and the list has about 3,900. Its largest single source, Italy's programme lines, is right about one time in seven. The first setting has few false alarms and many misses. The second has the reverse.
2. **How long a prediction stays open.** A prediction that has not come true after 12 months may still come true in month 18. Keep Spain's grants open for two years and 58% get a tender, against 48% at 18 months (A3). For the Czech commission it is 68% at two years against 50% at one (B1). A longer window turns late tenders from false alarms into hits. The price is a vaguer date.
3. **How strict the match is.** An exact code never matches the wrong tender. A match on "same buyer, same kind of device" finds more tenders, and some of them are a different purchase.
4. **Which buyers, sizes and sectors you keep.** Inside one kind of trace, the hit rate differs a lot by who the buyer is and how large the project is.

### The knob for each main trace, with its measured numbers

| Trace | The knob | Setting for fewer false alarms | Setting for fewer misses |
|---|---|---|---|
| Italy, project code (A1) | The kind of project | Building works of EUR 5.4 million or more: 19% of 2,901, a median 202 days ahead, and the code comes first | Add codes for supplies: 21% of 3,804, but one code in three is not ahead of its tender |
| Czechia, EU-funded projects (A4) | Who receives the money | Hospitals and universities: 17% of 877 | Every body on the list: 2% of 24,133 |
| Czechia, device commission (B1) | How long you wait | Nine months: 41% | Two years: 68% |
| Slovakia, project register (A6) | Size | EUR 1 million or more: 10% of 477 | All grants: 6% of 2,232 |
| United Kingdom, pipeline notices (A8) | The buyer | The central purchasing body: 61%, in our own count | All buyers: 14% of 5,210 |
| Japan, city budgets (B2) | How the budget is read | By hand: 89% of 27 devices | By script: 58%, and it can cover every city, so fewer tenders go unseen |
| Finland, county plans (B5) | How strict the match is | The tender names the same device: 50%, in our own reading | Likely matches also count: 83% |
| The buyer's stated next date (S2) | How close to the stated date | Within 30 days: 52%, 1.63 times the random days | Within 270 days: 78%, 1.23 times |
| A contract's end date, same object (section 9) | How far from the end date | From 4 months before to 1 month after: 27%, 1.71 times the random days | From 12 months before to 3 months after: 36%, 1.34 times |
| A tender with no winner (S1) | The sector | Medical and laboratory: 39%, in our own count | All sectors: 30% against 8% on random days |
| A court cancels an award (S5) | What the ruling orders | A new competition: 47.3% | All cancelled awards: 37.3% |
| A cancelled tender (section 8) | The stated reason | The whole tender failed, for one of the top three reasons: 40.6% | Any lot with no winner: 27.9% |
| Two years in a row (section 9) | The sector | Energy, insurance, waste: about 50% against 5 to 13% | All sectors: 47% against 22 to 28% |

### Where the misses are today

On the challenge's data set, 1,152 of 8,615 tenders had a prior notice or one of our flags. The other 7,463 had neither. So today the method says nothing about most tenders. The fastest way to cut misses is to add wide rules that need no register, such as "two years in a row", and accept their lower hit rate. The fastest way to cut false alarms is the first knob.

## 11. Proof: what we saw, what we predicted, what happened

Viran asked for proof in one pattern, on past public data: what you saw, what you predicted from it, and what happened. Every card above has one such case. Here are thirteen cases side by side: six medical ones and seven from other sectors. A few of them also appear on a card.

"What we predicted" is what the rule says on the day of the trace, before the outcome is known. These are tests on the past. Predictions about the future are in section 16.

| What we saw (date, link) | What we predicted | What happened (date, link) | Days |
|---|---|---|---|
| Spain, 14 July 2026: grant EQC2025-009177-P to the national cancer research centre, EUR 1,200,320, on the [final list](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | A tender from the centre quoting the code, worth the grant without VAT | 15 September 2026: an electron microscope for EUR 992,000, [TED 634093-2026](https://ted.europa.eu/en/notice/-/detail/634093-2026) | 63 |
| Czechia, 31 December 2025: commission [opinion](https://web.archive.org/web/20260214/https://ppo.mzcr.cz/upload/files/jednani-12-prosince-2025-obnovy-22-stanovisko-pk-fakultni-nemocnice-olomouc-kapalinovy-chromatograf-s-hmotnostni-spektrometrii-6954e0da3007e.pdf) for a laboratory analyser at the university hospital in Olomouc | That hospital tenders that analyser within 12 months | 20 October 2026: the tender, [TED 726006-2026](https://ted.europa.eu/en/notice/-/detail/726006-2026) | 293 |
| Finland, 11 November 2024: a county's [investment plan](https://pirha.cloudnc.fi/download/noname/%7B2b144181-512b-4346-aba9-b54254394329%7D/58393) lists a radiotherapy machine under the name "Säde5" | A tender for that machine from that county | 20 January 2025: the tender, naming the same unit, [TED 39768-2025](https://ted.europa.eu/en/notice/-/detail/39768-2025) | 70 |
| Italy, 3 June 2024: project code [H84E24000080006](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H84E24000080006) for two imaging systems at the university hospital in Sassari | A tender quoting the code | 8 October 2026: the tender, [TED 693051-2026](https://ted.europa.eu/en/notice/-/detail/693051-2026) | 857 |
| United Kingdom, 22 May 2025: [pipeline notice](https://www.find-tender.service.gov.uk/Notice/025124-2025) for X-ray theatres, GBP 600 million | A tender notice with the same identifier | 19 June 2025: the [tender notice](https://www.find-tender.service.gov.uk/Notice/033869-2025) | 28 |
| Greece, 18 December 2025: [purchase request](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/25REQ018203780) for a digital X-ray system at the general hospital of Arta. Most requests come days before the tender. This one came four months before | A tender quoting the request number | 23 April 2026: the tender, [TED 280196-2026](https://ted.europa.eu/en/notice/-/detail/280196-2026) | 126 |
| Italy, school furniture, 12 February 2026: project code [C14D25002890007](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C14D25002890007) for the town of Leverano | A tender quoting the code | 9 October 2026: furniture for a nursery and preschool, [TED 698049-2026](https://ted.europa.eu/en/notice/-/detail/698049-2026) | 239 |
| Poland, road building, 10 January 2023: the environmental [decision](https://www.gov.pl/web/gdos/decyzja-generalnego-dyrektora-ochrony-srodowiska-z-dnia-10-stycznia-2023-r-znak-doos-wdszoo-420782021kn25) for a stretch of the S12 expressway | A tender to build that stretch, quoting the decision | 24 June 2026: design and build of the stretch, quoting the decision number, [TED 430618-2026](https://ted.europa.eu/en/notice/-/detail/430618-2026) | 1,261 |
| Sweden, coach travel, 14 October 2025: a university's [purchase plan](https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling) lists "coach travel" for spring 2026 | A tender for coach travel from that university in 2026 | 28 September 2026: "coach travel with driver", [TED 665614-2026](https://ted.europa.eu/en/notice/-/detail/665614-2026) | 349 |
| Netherlands, energy, 6 December 2024: a university's [tender calendar](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender) lists gas and electricity | A tender for gas and electricity in early 2025 | 26 February 2025: the tender, [TED 127602-2025](https://ted.europa.eu/en/notice/-/detail/127602-2025) | 82 |
| Finland, ferries, 8 April 2026: [court ruling](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao176-2026/) cancels a ferry award | A new tender for the same ferry service | 27 August 2026: the new tender, [TED 591119-2026](https://ted.europa.eu/en/notice/-/detail/591119-2026) | 141 |
| Greece, road upkeep, 21 September 2026: [funding decision](https://diavgeia.gov.gr/doc/6ΧΛΒ7ΛΗ-9ΚΜ) for project 5230408, snow and ice clearing on regional roads | A tender quoting the project number | 5 November 2026: the tender for the same project, [TED 771111-2026](https://ted.europa.eu/en/notice/-/detail/771111-2026) | 45 |
| Finland, building, 20 January 2025: [news report](https://yle.fi/a/7-10071035) that the historic market hall of Turku is sinking | A tender for temporary premises for the market hall | 21 August 2026: temporary modular premises for the market hall, [TED 580084-2026](https://ted.europa.eu/en/notice/-/detail/580084-2026) | 578 |

The audit opened both ends of the showcase pairs again on the live web. All thirteen hold. The Spanish one first carried the date of a news item and a lead of 151 days. It now counts from the date of the list we link to.

All 2,577 rows are in the file [proof_table.csv](proof_table.csv), with both dates and both links where we have them. A column says whether each row passes the strict test of section 2 and, if it does not, why.

## 12. The test on the challenge's own data

Viran gave every team a data set of past tenders. We asked a simple question of it. For each tender, would one of our rules have fired before it?

![Each square is one of the 8,615 tenders in the data set. White came with a prior notice. Yellow is what our rules add.](fig/viran-data.png)

- The data set has **8,615** tenders, from every sector.
- **545** of them came with a prior notice, the buyer's own early announcement.
- Our rules flag **607** more, none of which had a prior notice. The median warning is **111 days**. For 454 of them it is at least 30 days.
- In medical and laboratory equipment, the sector Viran's clients sell into: 2,917 tenders, 136 with a prior notice, and **303** more flagged by our rules, a median **167 days** before the tender.

| Which kind of rule fired | Tenders, all sectors | Median warning | Tenders, medical and laboratory | Median warning |
|---|---|---|---|---|
| An exact code in a register (Route A) | 189 | 475 days | 108 | 504 days |
| A named plan or grant, same buyer and same thing (Route B) | 17 | 336 days | 16 | 316 days |
| The buyer's own failed tender, or a next date it stated (section 7) | 401 | 44 days | 179 | 52 days |
| Total | 607 | 111 days | 303 | 167 days |

Each tender is counted once, in the first row that flagged it.

Read the 607 with care. They split in two.

- **206** tenders, 2.4% of the data set, have a warning from an outside source: a register, a plan or a grant list (rows one and two of the table, 189 plus 17), a median 468 days ahead.
- **401** are flagged only by the buyer's own earlier tender. For 376 of the 401, the only flag is that the buyer's previous tender for the same thing ended with no winner. That warning is true and short: a median 40 days.

In medical and laboratory equipment 124 of the 303 come from an outside source, a median 494 days ahead. Our tag for "medical and laboratory" is loose: 103 of the 303 carry it because of a keyword alone, and a few of those are not medical.

**Wave 3 added rules that need no outside source.** They use only a buyer's own earlier notices on TED. Three examples: the buyer has tendered the same thing twice, a year apart. The buyer's last tender states how long the contract runs. The buyer tenders a building in parts, each under the same building name. With seven such rules the count of flagged tenders rises from 607 to between 749 and 1,168 of the 8,615, depending on how wide each rule is set. An eighth rule names only the buyer and the product category ("this hospital tenders imaging equipment every year"). It flags up to 4,489 tenders, and it does not say which device or which month. We count it apart for that reason. Counts as of 28 November, 17:17 UTC.

This test is about misses. It starts from the real tenders and asks how many we would have seen coming. The rest are misses. It says nothing about false alarms. For those, read the hit rates on the cards: a hit rate of 50% means that half the alarms are false.

## 13. Finland: one country, every trace, tested against every tender

Viran said that proof from one country is enough, and named Finland as a good place to start. So on Saturday evening an agent copied the whole Finnish national tender portal: 164,075 notices, from 2018 to 28 November 2026. The copy holds **95,465 tenders**. 70,305 of them are from 2021 or later, and 37,462 of those (53%) are small tenders that never reach TED.

Then seven kinds of trace were scored against every one of those tenders. The seven are the ones a script can score on that many tenders. Finnish traces that someone has to read, such as council minutes, are in the last table of this section. Counts are as of 28 November, 17:55 UTC. The audit has not re-opened them.

![Finland: eleven sources of trace, how early each is, and how often a tender follows.](fig/finland-chain.png)

### The seven traces, earliest first

"Chance" is the same rule run where no trace exists: a year earlier, with another buyer, or after an appeal that the court dismissed. The verdicts in the last column are the Finland agent's own, measured on Finnish tenders only. The bench scored the two ideas in the last row on all of TED, with a looser match, and passed both: 65% against 40% for market consultations and 74% against 42% for prior notices (section 1).

| Trace | How early (median) | A tender follows | Chance | Tenders since 2025 that had it first | The Finland agent's verdict |
|---|---|---|---|---|---|
| The old contract's end date plus its option periods | The window opens 615 days before | 18.4% (1,933 of 10,496) inside the window | 1.9% | 5.7% | Ranks buyers well. Poor as a timer |
| A grant or donation that the later tender names | 345 days | 7 of 53 | Exact match | 7 tenders | Works only when the money names the thing |
| The ministry's lists of funded sports buildings | 254 days (four-year plan), 164 days (yearly grants) | 29 of 88, and 37 of 104 | 9 of 88, and 6 of 104 | 31 tenders | Works, small |
| The Market Court cancels an award (card S5) | 117.5 days | 37.3% (110 of 295) within a year | 2.9% | 15 tenders | Works, small |
| The buyer's own tender calendar | 73.5 to 111 days | 24% to 44% (table below) | 1% to 4% | 2.6%. Medical supplies: 13.9% | Works. The best one for medical |
| A "planned purchase" entry on the portal | 96.5 days | 25.7% (238 of 925) | 3.4% | 1.1% | Works, thin |
| A market consultation or a prior notice | 86 days | 45.5% (3,969 of 8,730) within two years | 3.1% | 11.1% | Works. The strongest of the seven |

### All seven together

Take the 22,748 tenders first published since 1 January 2025. How many had at least one of the seven traces before them?

| Tenders since 2025 | Tenders | Had a trace first | Median earliest warning |
|---|---|---|---|
| All | 22,748 | 18.1% (4,111) | 194 days |
| Medical supplies and devices | 1,119 | 37.9% (424) | 194 days |
| Health and social services | 817 | 30.1% | 163.5 days |
| IT services | 1,135 | 29.6% | 169 days |
| Laboratory instruments | 455 | 9.5% | 182 days |
| Construction works | 6,633 | 6.5% | 80 days |

- No single trace sees more than one tender in nine. Together the seven see about one in six, half a year ahead.
- Medical is the best covered sector. Hospitals post prior notices, and their purchasing bodies keep calendars. Helsinki's university hospital had 112 of its 142 tenders on its own list first (79%).
- Laboratory instruments are the worst covered. Their buyers are universities, which rarely consult the market and keep no calendar.
- 81.9% of tenders had none of the seven. That is the room left for the traces that have to be read.

### What this adds to an end date

Viran already tracks contract end dates. The Finnish count says what they are worth, on 3,362 contracts that were tendered again. A date counts as right when the new tender comes between 12 months before it and 3 months after it.

| The date used | Right, all contracts | Right, contracts with option periods |
|---|---|---|
| The stated end date | 33.7% | 19.6% |
| The stated end date plus every option period | 48.8% | 52.6% |
| No date at all: the old tender plus 1,090 days, the median gap | 28.1% | 27.6% |

For a contract with options, the stated end date alone is worse than knowing nothing. Add the option periods and it is right every second time. Buyers use every option in about seven cases out of ten.

Even then the date is not a timer. To catch 80% of the new tenders, the window around it has to be three and a half years wide. And the contract clock sees few tenders: 7.6% of those in 2025 and 2026 fell inside a window that an earlier contract predicted (1,159 of 15,234). What the date does well is rank. A tender follows inside the window about ten times as often as chance. Section 9 has the details.

### The buyer's own calendar

| Calendar | A tender follows | Chance | How early (median) | Share of the buyer's tenders that were listed first |
|---|---|---|---|---|
| Helsinki's university hospital: a monthly spreadsheet of tenders in preparation | 24% (77 of 321) within 180 days | 3 of 321 | 111 days | 79% (112 of 142) |
| The purchasing body of Tampere's university hospital | 44% (87 of 198) | 7 of 198 | 102 days | 46% (112 of 243) |
| One calendar shared by 30 buyers, mostly cities and regional purchasing bodies | 36% (810 of 2,256) | 4% | 73.5 days | 28% (1,687 of 5,985) |

The Helsinki spreadsheet prints the hospital's own tender number, and the later tender repeats it. So this is a code, and Route A applies. Only four monthly files could be recovered, so anyone who uses the list should fetch it every week.

### Three smaller findings

- **A prior notice with a date gives the earliest likely day.** 5,349 notices state when the tender is planned. For one notice in three, the tender came within 30 days of that date. Only 68 came more than 30 days early, and 1,207 came more than 30 days late.
- **The court's own words sort its rulings.** When the ruling says the buyer must run a new competition, 47.3% do within a year (89 of 188). When it tells the buyer to score the same bids again, 17.2% do.
- **The portal dates corrected tenders late.** When a buyer corrects a tender, the portal's search list keeps only the corrected version. That is one tender in six, and its date is a median of 16 days after the first publication. Anyone who measures lead times on this portal should fetch the first version. We did.

### Two real examples

- **A calendar row.**
    - *What we saw:* 25 November 2025: the Helsinki hospital's [list of coming tenders](https://www.hus.fi/sites/default/files/2025-11/hus-hankinnat-tulevat-ja-valmistelussa-olevat-kilpailutukset_hus-nettisivut-24.11.2025.xlsx) shows tender number 424-2025, a machine that stains tissue samples for the laboratory.
    - *What it predicted:* A tender with that number within 180 days.
    - *What happened:* 24 March 2026: [the tender](https://www.hankintailmoitukset.fi/fi/public/procedure/29656/enotice/44494/). **119 days.**
- **An end date with options.**
    - *What we saw:* 19 August 2019: the same hospital's [tender for a system that records brain activity](https://www.hankintailmoitukset.fi/fi/public/procurement/22174/notice/26469/overview). The contract runs 24 months, with two option years.
    - *What it predicted:* The stated end date is 29 October 2021. With both options it is 29 October 2023, and the new tender should come in the year before that.
    - *What happened:* 26 August 2023: [the new tender](https://www.hankintailmoitukset.fi/fi/public/procurement/91941/notice/135127/overview). That is **65 days** before the end date with options, and 666 days after the stated end date.

### The dead ones, named

- **A research grant, matched by university and kind of instrument.** A tender turns up as often before the grant as after it: 10 of 18 before, 8 of 18 after (card B4). The tender rarely says where its money came from: 145 of 3,059 university tenders name a funder.
- **State housing grants.** The decision comes after the building is tendered: of 112 grants, 2 had a tender after the decision and 11 had one before it.
- **Grants for cycle paths.** 13 of 221 led to a tender that names the route. The work goes into yearly road contracts.
- **The legal maximum length of a framework contract, four years.** A framework is a contract that sets prices and suppliers first and lets the buyer order later. As a clock the four-year limit does worse than the end date plus options (40.6% against 52.4%), because buyers set shorter terms.
- **A county's yearly purchase plan that lists product areas.** 8 to 17% lead to a matching tender. A calendar that lists working titles reaches 44%.
- **A supervisor orders a county to shorten its care queues.** Tenders follow no more often than in counties with no order.
- **The supplier of a running contract goes bankrupt.** In the Finland agent's count 45% tender again, and the comparison group scored 62%. The bench had 18 cases: 12 were followed by a tender, against 48% on random days. That is too few to call it dead or alive, and we do not use it.

### Finnish traces that have to be read

These come from our first two rounds. Each is one of the 60 rows in section 20. The figures are the bench's where the trace has a card.

| Trace in Finland | How early | How often right | Bench verdict |
|---|---|---|---|
| County device plans (B5) | 69 days | 13 of 13, against 71% on random days | Partial |
| Words spoken in council meetings (L1) | 33 days | 13 of 15, against 79% on random days | Dead as a rule. The single cases are real |
| Ground cleared, seen by satellite (K1) | 27 to 31 months | One hospital | Partial |
| A public building fails (S4) | 199.5 days | 10 of 11, against 48% on random days | Partial |
| The legal end date for buying services, without competition, from a company that municipalities own jointly | 137 days | 63 of 291 (22%) have a tender so far | Partial |
| The buyer starts paying a tender consultant (open invoice data) | 2 to 7 months | 8% (6 of 79), 2.3 times the baseline | Partial, weak |

### Limits of this section

- Without a code, two notices are matched by rule: the same buyer, the same product category, and titles that share their rare words. Tested on 1,273 pairs that the portal itself links, the rule finds 79%. So every "a tender follows" rate here is a lower limit.
- The calendars' history comes from archived copies of the pages. A row that was listed and tendered between two copies is missing.
- 1,959 pairs from this section have both ends fetched on 28 November. They are in a file of their own and are not among the 2,577 rows of the proof table.
- Finland is also the largest country in the challenge's data set, with 1,239 tenders. Our rules from before wave 3 add 47 early warnings there, 18 of them among 267 medical and laboratory tenders. The seven traces above have not been run on that data set yet.

## 14. The United States, and how the results carry

Viran named the United States as the second country. It was our weakest until Saturday evening. Our first try gave a weak result and a dead one. One agency's forecast of planned purchases was followed by a tender in 12% of 4,623 records, a median 204 days later. And for 578 federal instrument grants we found no tender at all.

### The United States, the whole chain (wave 3)

On Saturday evening agents went back and followed the whole chain, from the money to the notice. In the United States almost every step is printed in an open register with a date. Each row below is one step, measured the same way. Counts are as of 28 November, 17:07 UTC. The matches that needed reading were checked by one reviewer. The verdict column is the agent's own. These steps have not been on the bench.

| Step before the tender | How early (median) | How often right | Baseline | The agent's verdict |
|---|---|---|---|---|
| A school or library contract runs out with no extension left | about 300 days | 80% (16,309 of 20,334) | 17% | Proven |
| A city council agenda item that authorises the tender (one city) | 32.5 days | 72% (126 of 175) | 4 of 175 | Proven in one city |
| A university board paper names the project number | 174 days | 47 of 85 | 5 of 85 in the year before | Proven |
| A veterans' hospital hires the designer; the building tender quotes the same project number | 876 days | 37% (212 of 571) | Does not apply: the number is exact | Proven |
| A state permit for hospital equipment (New York) | 305.5 days | 22 of 62 within three years | 9 of 62 in the three years before | Proven, small |
| A federal instrument grant to a university | 116 days | Illinois 15 of 66. Texas 0 of 39 | Not built | Proven in Illinois only |
| The city's capital plan gives the project a number (New York City) | 579 days | 4% (172 of 4,815) | Does not apply: the number is exact | Proven, low rate |
| Voters approve a bond for named projects (Texas) | about 3 years | 62 of 188 projects | 5 of 150 | Names the projects, not the date |
| The grantee's tender quotes the federal grant number | Does not apply | 1 of 80,522 tenders | Does not apply | Dead |
| The buyer's own early notice on the federal portal | 19 days | Covers 8.4% of 310,045 tenders | Does not apply | The official warning. The steps above must beat it |

What this says:

- The official early notice covers one federal tender in twelve, 19 days ahead. Every other row in the table is earlier.
- The instrument grants were not dead. Our first try searched the web. The second copied the whole purchasing portal of Illinois's public universities and found 15 pairs.
- The step closest to medical equipment is the state permit. A New York hospital must apply for it before it buys a scanner or builds a unit, and the application is public the day it arrives.
- The link that failed is the grant number, the link that works best in Europe. American buyers describe their money in words ("federally funded") and do not print the grant number.

Each step has a twin elsewhere. Board papers and council items exist in Finland and the Nordic countries (section 4). Permits for heavy equipment exist in France, Germany and Japan. And everywhere a buyer hires the designer of a building before the builder, as in the veterans' hospital row.

### How the Finnish results carry

The same question, asked in other countries, found the same kinds of trace. Finland's county plans have a twin in Sweden's region plans (B6). Finland's research grants have twins in Spain (A3), Ireland (B8) and Canada (B10). In Finland and in Japan, a hospital's purchase first becomes public at the elected council. In Finland it is said aloud at the meeting (L1). In Japan it is written in the budget that the council votes on (B2). And where a country does have a code, Route A is exact and runs by script.

![Sixteen countries and the World Bank's borrowers, with the kind of trace that works in each.](fig/map.png)

In the map, CODE means Route A and YES means Route B. The map shows the state before wave 3. Weak at that point: Germany, France, Hungary and the United States. Wave 3 has since found working traces in Germany, Hungary and the United States.

## 15. Construction: the next sector

On the call, Viran named the sector that should come after medical: construction. It suits this method. A new public building is one decision that sets off a chain of purchases over several years, and each step is public. First the money is approved. Then a designer is hired. Then comes the tender for the building works. Last come the tenders for what goes inside: furniture, kitchens, IT, sports equipment, laboratory and medical devices. Builders call that last group the **fit-out**, and so do we.

On Saturday evening seven agents worked on this chain. Counts are as of 28 November, 18:00 UTC. The audit has not re-opened them.

![The building clock: every public step of a new public building, in months before and after the tender for the building works.](fig/building-clock.png)

Month 0 in the picture is the first works tender that names the building. To its left is the paper that comes before it. To its right, in highlighter, are the fit-out tenders.

### N1. The works tender names the building

- **What it is.** A buyer tenders the construction of a building and names it in the title: a school, a hospital wing, a sports hall. Later the same buyer tenders the furniture or the equipment, and puts the same name in that title.
- **Where it is public.** TED and the national tender portals.
- **Real example.**
    - *What we saw:* 7 June 2024: a German town tenders the shell of a new sports hall at one of its schools, [TED 338208-2024](https://ted.europa.eu/en/notice/-/detail/338208-2024).
    - *What it predicted:* A tender for the hall's sports equipment 6.2 to 17.6 months later. That window comes from 18 sports halls tendered from 2018 to 2020.
    - *What happened:* 21 August 2025: the tender for the fixed sports equipment, [TED 545512-2025](https://ted.europa.eu/en/notice/-/detail/545512-2025). **440 days**, or 14.5 months.
- **How early.** The first fit-out tender comes a median of 428.5 days after the works tender, about 14 months. Half come between 185 and 702 days.
- **How often right.** 10%: 1,592 of 15,910 named buildings on TED got a fit-out tender that names them within three years. That count is the construction agents' own. On the bench, with the Finnish list: 12% (57 of the 458 buildings old enough to score), a median 340 days after the works tender. The rate is low because many buyers furnish from standing contracts and never tender per building (see "Where it does not work").
- **Baseline.** The same match, run on the three years before the works tender. Of 11,007 buildings where both periods can be counted, 348 had such a tender before and 1,110 after, which is 3.2 times as many. For furniture it is 531 after against 67 before.
- **Tuning.** The knob is how the buyer builds. A buyer that hires one general contractor tenders the fit-out for 5.2% of its buildings (307 of 5,928). A buyer that splits the works into five or more separate tenders does so for 35.5% (371 of 1,044). If that buyer has also tendered the fit-out of an earlier building, it is 41.7% (151 of 362).
- **Tested on later years.** The windows were written using buildings tendered from 2018 to 2020 and scored on those tendered from 2021 to 2023. For school furniture the window was 11.6 to 24.8 months. 191 later schools got a furniture tender, and 95 of those tenders fell inside the window. The hit rate held too: 6.4% in both periods.
- **Tomorrow morning.** A watch list of 3,973 new buildings whose works tender came since January 2024, each with its predicted furniture window. 1,775 are inside their window now.
- **Verdict.** **Partial** on the bench. A window of three years is too long to compare with random days in six years of tenders, so the bench gives no baseline, and without one a rule cannot pass. Within 18 months it can compare: 8% against 4% on random days. The use of this trace is as a clock. It says when the fit-out tender comes. Whether it comes depends on how the buyer builds.

### The clock, in months

Months from the first works tender to the first tender of each kind, on TED.

| What is tendered | Median | The middle half | Buildings |
|---|---|---|---|
| Kitchen equipment | 13.4 | 6.0 to 23.5 | 499 |
| Laboratory equipment | 13.5 | 4.6 to 21.9 | 314 |
| Medical devices | 13.9 | 6.9 to 27.9 | 279 |
| Sports equipment | 14.4 | 7.6 to 23.3 | 211 |
| Furniture | 18.7 | 10.6 to 27.2 | 1,239 |
| Signs | 19.3 | 8.8 to 31.8 | 107 |
| IT and audio-visual equipment | 19.4 | 9.7 to 33.0 | 392 |
| The move itself | 24.5 | 12.8 to 35.2 | 42 |

In Finland the furniture tender comes sooner: a median of 14.9 months (77 buildings).

Each later paper step tightens the window. In Germany and its neighbours the works are tendered trade by trade, so the tender for the roof is a public sign that the roof is going on. Counted from that tender, the furniture comes a median of 14.9 months later, and the average error of the prediction falls from 9.4 months to 7.6. That is about as sharp as the paper gets.

### Before the works tender: the money and the designers

These are counted in Finland. Each is public before the works tender, and each names the building.

| Step | Months before the works tender (median) | A works tender follows |
|---|---|---|
| A study of what the building needs is tendered | 22 | 8 of 23 |
| A design contest is held | 16.5 | 14 of 21 |
| The architect is tendered | 14 | 35 of 72 |
| The city board approves the project plan | 8.6 | 35 of 210, against a baseline of 18 of 204. Weak |
| The Government lets the county borrow for the building | 8.3 | 23 of 44 |
| A prior notice or market talks for the works | 2.8 | Found for 108 of 1,126 buildings |

The Government row is new and nobody seems to read it. Since 2023 a Finnish county cannot borrow beyond its limit for a hospital, a health centre or a fire station unless the Government says yes. There are about 15 such decisions a year. The report attached to each one lists every building with its cost. The building's name is only inside that attachment, so a keyword alert on the list of decisions never sees it.

- *What we saw:* 14 November 2024: the Government raises the borrowing limit of Helsinki's hospital district. The [decision](https://valtioneuvosto.fi/paatokset/paatos?decisionId=2505) names the rebuilding of the operating department of one hospital.
- *What it predicted:* A works tender within a year, and the hospital's built-in equipment after that.
- *What happened:* 26 January 2025: [the works tender](https://www.hankintailmoitukset.fi/fi/public/procedure/13517/enotice/19664/), **73 days** later. 3 February 2026: [the tender for built-in hospital equipment](https://www.hankintailmoitukset.fi/fi/public/procedure/26542/enotice/39822/), **446 days** after the decision. One caveat: a prior notice for the works was out 48 days before the decision.

Two kinds of money decision are dead as early signs. A city's loan guarantee and the state's housing grant both come after the works tender.

### Hospitals: the works tender is the clearest sign

Viran said on the call that for a new hospital the construction tender is a clearer sign than a satellite image. We agree, and our counts say so too (below, and section 6).

For medical devices the hospital's name alone is a weak match. On TED, 93 hospitals had a device tender naming them in the three years after the works tender and 46 in the three years before. A hospital campus buys devices all the time. So an agent read eleven large Finnish hospital projects by hand and kept only the tenders that carry the project's own name. The first equipment tender came a median of 437 days after the works tender (8 hospitals). The order was the same each time. Equipment that is built into the walls comes first: washers for instruments, pipe systems that carry samples through the building. Scanners come while the frame is going up. Loose furniture comes last, 30 to 53 months after the works tender.

### What the eye adds: a date

Viran said on the call that the tender to build a hospital is a clearer sign than a picture from above. We agree. No picture in this section finds a project: the paper had already named it. What a picture gives is the stage of the building, and the stage says which tender is next.

- **Satellites do not beat the paper.** On 45 Finnish buildings we predicted the first fit-out tender in two ways. From the date of the works tender, the average error was 7.7 months. From the date the satellite saw the ground cleared, it was 8.7 months. A second agent got the same answer on another set of sites (section 6). The satellite is a free check that the building is really going up, and a way to date a site that has no paper.
- **The announced opening date is the best clock.** Furniture is tendered a median of 8.7 months before the building opens (40 Finnish buildings). Opening dates that buyers announced held: the real opening came a median of 0.2 months later (7 buildings). The end date printed in the works contract did not hold: real openings came a median of 14 months after it (7 buildings).

### The stage clock: free air photos, read by a model

![One hospital in Helsinki, photographed from the air once a year. Under each photo: the stage a model read from it, the day the photo went public, and the tender that followed.](fig/stage-clock.png)

Some cities photograph their whole area from the air every year and publish the photos free. Helsinki does, at 5 centimetres per pixel. An agent gave each photo of a building site to a vision model, an AI model that looks at images. It asked the same fixed questions every time: are there cranes, is the roof closed, are the site cabins still there. The answer is a stage from 0 to 6: untouched, cleared, foundations, frame rising, roof closing, fit-out, in use. Counts are as of 28 November, 18:15 UTC. This result has not been on the bench.

- **The order of buying follows the building.** Equipment that is built into the walls was tendered while the site was still earth and frame (8 of 10 tenders). Imaging equipment, such as MRI and CT scanners, came once the frame was up (16 of 16). Loose medical devices came when the roof was closed and the cranes were gone (16 of 17). These counts are from 61 tenders that name one of 9 Helsinki buildings in their title.
- **Imaging never came before the frame.** At three more hospitals, one in Finland and two in Norway, public site cameras give a picture every month. All 16 of their imaging tenders came with the frame complete. With the 16 in Helsinki that makes 32 of 32, at 5 hospitals in 2 countries.
- **Tested as a rule.** The rule: when the newest public photo shows a frame, a closing roof or fit-out, a tender that names the building in its title follows within 12 months. It did in 11 of 15 cases. For an untouched plot it did in 1 of 19. For earth and foundations it did in 3 of 7.
- **How early.** The agent stored 82 pairs of a public, dated picture and a later tender for the same named building. 56 of them are for medical devices or instruments. They cover 19 buildings in Finland, Norway, the Netherlands and Denmark. For the yearly air photos the median is 144 days, counted from the day the photo went public.
- **The catch.** A photo goes public 2 to 9 months after the flight. Counted from that day, some leads turn negative. The photo that showed the frame of the hospital in the picture went public nine days after the first tender for its built-in equipment.
- **Crane warnings.** Pilots are warned about cranes near hospital helicopter pads, in free dated notices. They gave 12 pairs on 5 buildings, a median 344 days ahead. The notice also says until when the crane stays, which is the builder's own date for finishing the frame. In the one case we could check, in Lahti, that date was right to within three weeks, 16 months ahead.
- **Dead: street-level photos.** The building was really in view in 38 of 120 photos. And the largest source gives the day a photo was taken, not the day it went public. So no pair can be counted.
- **How it was checked.** An AI agent looked at 90 photos itself in a second pass and agreed with the model on 80, after two correction rules that were tuned on these same photos. On 16 photos of sites not seen before, 9 matched exactly and 13 within one stage. No person has reviewed the readings. One hospital has 30 of the 61 tenders. This is a pattern on a handful of hospitals, not a national figure.

Two cases from the past, and one prediction that is still open:

| What we saw | What we predicted | What happened |
|---|---|---|
| Bridge Hospital, Helsinki. A photo flown in May 2018 went public on 1 October 2018: the plot cleared, earthworks, no cranes | Built-in equipment and the first scanner suite within a year | 3 June 2019: a tender for a CT and imaging suite, [TED 258352-2019](https://ted.europa.eu/en/notice/-/detail/258352-2019), 245 days later. 3 July 2019: built-in equipment, [TED 310044-2019](https://ted.europa.eu/en/notice/-/detail/310044-2019), 275 days later |
| New Children's Hospital, Helsinki. A photo that went public on 27 October 2016: frame rising, two tower cranes | Built-in equipment and imaging within a year | 29 November 2016: operating tables, [TED 418898-2016](https://ted.europa.eu/en/notice/-/detail/418898-2016), 33 days later. 29 June 2017: two MRI scanners, [TED 246843-2017](https://ted.europa.eu/en/notice/-/detail/246843-2017), 245 days later |
| Laakso Joint Hospital, Helsinki, still being built. A photo flown in April 2026 went public on 16 October 2026: roof closing, one crane left | Imaging is next: a tender for MRI or CT that names the hospital, by 16 October 2027 | **Open.** No imaging tender names the hospital yet |

### Small papers that nobody in sales reads

| Trace | Where | What we counted |
|---|---|---|
| The energy certificate that a new building needs for its permit | Finland | Fit-out tenders follow a median of 496 days later: 112 after the certificate, 20 before it |
| A record of test drilling, named after the building | Norway | In 32 buildings the works tender came after the record, a median of 204 days later. In 36 it was already out |
| A filing with the aviation authority for a tall building or its crane | United States | 9 of 12 new veterans' clinics got a fit-out tender later, a median of 475 days. The tenders are for medical devices |
| A new company in the trade register, named after a building or a network | Finland | 257 new buyers. The first tender came a median of 381 days after the company was registered |
| A volunteer draws the building site on an open map | Six Nordic and Baltic countries | 45 sites had a fit-out tender in the three years after the edit, against 16 in the three years before |
| A demolition tender names the building | Finland, Norway | A works tender for the same building followed for 37 of 228, and for 32 of 101 |

### The far ideas

One agent listed 100 ways to see a public building coming, and tested 44 of them that evening. 10 were kept, 14 are partial, 18 are dead and 2 are neither.

- **Kept.** Norway's public bodies publish a daily list of the letters they send and receive. For 10 of 10 buildings that list named the equipment a median of 1,325 days before the tender. After a fire in a public building, a tender for the same building followed in 12 cases, a median of 354 days later. A tender to survey the condition of a school was followed by building works in 7 of 28 cases, against 1 of 28 before it.
- **Dead.** Forecasts of the number of children in a town. Counts of trucks on the roads. Records of protected birds on the plot. The age of an ice hall (0 of 15).

### Where it does not work

- **Standing contracts.** Sweden, Denmark, Italy and the large Finnish cities furnish from contracts they already hold. There 1 to 3% of buildings get a tender that names them. In Germany, Austria, Czechia, Poland and Estonia it is 12 to 36%.
- **The project code.** Matching the works tender to the fit-out tender by a shared project code gave 49 matches after and 42 before. For this chain the building's name works and the code does not.
- **The United States is slow.** Of 124 named federal buildings, 16 got a fit-out tender that names them, a median of 1,001 days after the first construction notice. That is twice as slow as Europe.
- **The clock says when, and not whether.** Every month count above comes from buildings that did get a fit-out tender.

### Medical first, construction next, then every sector

| Sector | Where it stands | Where to read it |
|---|---|---|
| Medical and laboratory equipment | Tested in depth: 16 countries, 60 rows, and an audit | Sections 2 to 7 |
| Construction | First results after one evening. The clock held on later years. Not audited | This section |
| Every sector | The same two routes and the same bench. First results: cancelled tenders, all of Finland, road projects in Texas | Sections 8 and 13, and the wave 3 tables in sections 3 and 4 |

## 16. How a supplier uses it tomorrow morning

The traces run every day inside an agent we call Tender Watch. It is hosted on Maritime, the agent platform of this hackathon: <https://api.maritime.sh/a/076286a2-b813-43a5-add9-098b3b0bf173>. It keeps working with the laptop closed.

A morning with it looks like this.

1. **Ask what is due.** The agent lists the tenders it expects now, soonest first. Today 64 of its open predictions for medical and laboratory equipment are due.
2. **Read one row.** It names the buyer, the thing, the kind of trace that fired, how often that kind was right and on how many cases, and a link to the source. One row: a second CT scanner at a hospital in Opava, from an opinion of the Czech device commission. On the bench that kind of trace was followed by a tender in 50% of 456 cases, against 39% on random days.
3. **Open the source.** The trace usually says what the tender will ask for. On 29 pairs we listed every requirement the trace stated, such as the strength of a magnet, the number of units, the budget and the site. 77 of 82 came back in the tender (94%).
4. **Call the unit it names.** The register names the unit that will buy: the clinic in Czech opinions, the department in Spanish grant lists, the purchasing office in Greek requests. We store organisations and units, never persons.

What the agent holds:

- 5,281 open predictions across all sectors, about 3,900 of them for medical and laboratory equipment.
- Each one carries its kind of trace, that kind's hit rate and sample size, and the source link.
- Every day it checks six portals for the predicted tenders: TED, Greece's central register, Japan's national register, Taiwan's portal, the UK's Find a Tender and the World Bank.
- By the verdicts we gave before the bench, 4,250 of the 5,281 come from proven traces and 836 from partial ones. The last 195 come from traces that did not work. The agent keeps those for the record and hides them by default.
- By the bench's verdicts the proven share is smaller: 2,287 lines from Italy's purchase programmes and 15 pipeline notices from the United Kingdom. The agent still shows the earlier labels. The bench's verdicts are not loaded into it yet.
- One open prediction comes from the building clock in section 15 and is not in the agent's list: a tender for imaging equipment that names Laakso Joint Hospital in Helsinki, by 16 October 2027.

All predictions were registered on Saturday 28 November 2026. A tender that appears after that date is a **forward hit**: a prediction that came true after we wrote it down. Forward hits are counted apart from the tests on the past. At the first run after registration, at 14:45 UTC on 28 November, there were none yet. On Saturday evening an agent checked the predictions against 20 live portals and again found none: most of those portals publish nothing at weekends. The agent's page marks 12 predictions as already matched. Those 12 tenders were published before the predictions were registered, so they are not forward hits. A person then read the 12, and 7 of them are wrong matches as well. The agent's matches need the same audit as the proof table. The agent's page shows the live count.

## 17. What failed

These stay on the list. A dead trace saves the next person the work. The bench marks 25 of its 110 ideas dead, each for one of three reasons. After them come the failures that the bench did not score or could not call.

### Dead because the buyers tender anyway

A tender follows the trace. It follows a random day just as often.

| Idea | A tender followed | The same buyers on random days |
|---|---|---|
| A foundation grant to a Finnish university, then a tender for laboratory equipment | 98% (64 of 65) | 98% |
| The same, for a Swedish foundation | 97% (29 of 30) | 97% |
| The same, for a Danish foundation. A second count looked for building tenders and found the same | 98% (124 of 126) | 98% |
| An EU research grant of EUR 1.5 million or more, then an instrument tender by the host | 82% (915 of 1,122) | 81% |
| A Finnish state research grant of EUR 300,000 or more | 97% (647 of 669) | 95% |
| A German university wins a research cluster | 96% (76 of 79) | 91% |
| A Finnish state grant for research equipment that names the kind of instrument (card B4) | 70% (30 of 43) | 68% |
| A dated donation of equipment to a public health service | 13 of 14 | 100% |
| A contract's end date, medical and laboratory categories | 88% (4,106 of 4,665) | 79% |
| A contract's end date, contracts with option years, counted from the first end date | 39% (894 of 2,311) | 37% |
| The same, counted from the last possible end date | 63% (107 of 169) | 58% |
| Four years after a tender for a service | 37% (1,607 of 4,305) | 40% |
| A cyber attack on a public body (card S3) | 12 of 14 | 73% |
| A council meeting says aloud that a tender is coming (card L1) | 13 of 15 | 79% |
| A supervisor orders a county to shorten its care queues | 25 of 26 | 70% |
| A buyer hires a planner for medical technology. A second count on hand-matched pairs found the same | 24% (65 of 273) | 23% |
| A maintenance notice that names a big device | 46% (248 of 535) | 42% |
| A French health agency permits a hospital to run a scanner | 19% (39 of 205) | 21% |
| Portugal lets a hospital commit spending over several years for a device | 47% (65 of 139) | 44% |
| The yearly tender plan of one Italian regional purchasing body | 39% (29 of 74) | 39% |

The 20 rows stand for 22 of the 25 dead ideas. The first eight rows share one lesson. A large university or hospital tenders equipment in almost every window, so money that arrives without a code does not time anything. This was Viran's second idea, and at the level of the buyer it is dead. Money does work as a trace in two cases: when it carries a code that the tender must quote (cards A3 to A6), and when the tender names the gift or the grant (section 13).

### Dead because the trace is not ahead

- **Greece, purchase requests (card A7).** 40% (156 of 390) were followed by a tender within 60 days, a median 5 days later. In 53% of the linked cases the tender was out on or before the day of the request.
- **Colombia, annual purchase plan lines (card A9).** 30% (20 of 66) were followed by a tender. In 84% of the linked cases the tender was not after the plan line.

### Dead because almost nothing follows

- **Hungary, the list of supported projects, matched by call code and receiver.** 1% (18 of 1,680).

### Failures the bench did not score, or could not call

- **Dates hidden inside tender document files.** They show when drafting began, and only become visible on tender day. Dead as a warning. Not a bench idea: there is nothing to see before the tender.
- **A script that searches for any "buys A, then tenders B" pattern.** It tested 42,526 such patterns. For medical and laboratory equipment, the only pattern that beat the placebo was the known one: a prior notice, then the tender. Dead, and useful. It showed that what a buyer has tendered before does not say when it will buy a piece of equipment. Repeat purchases such as fuel or insurance are another matter (section 9). For equipment, the timing comes from the money and from whoever must say yes. That is what Routes A and B read.
- **One hospital's old machine as a sign of other hospitals' purchases.** When one hospital says its scanner model has reached the end of service, do other owners of that model tender soon? In our count 12% did within a year, against 24% of owners of other models. On the bench it was 26% (13 of 50) against 31% on random days. That is too few cases for the bench to call it dead. We do not use it.
- **Building works of any kind as a sign of equipment tenders.** On the bench, a hospital's works tender was followed by an imaging tender from the same buyer in 31% of 6,155 cases, against 28% on random days. Similar hospitals with no works tender scored 47%. At the level of the buyer it says nothing about timing. A new, named building is a different case (section 15).
- **Product recalls.** 0 of 26 led to a replacement tender. Dead.
- **Supplier bankruptcy.** In our first count 45% were followed by a tender, and the comparison scored 62%. The bench had 18 cases: 12 were followed, against 48% on random days. Too few to call either way.
- **Reading the national portal instead of TED.** In seven countries the national notice is out 1 to 2 days before the TED notice. Too short to count as a warning.
- **Winners with unusually low bids.** The idea was that a contract won too cheaply fails and comes back as a new tender. It gave no warning we could measure.
- **Spain's nuclear safety records.** They appear 190 to 461 days after the tender. Dead.
- **American research instrument grants, first try.** 578 grants, no pairs. A second try on Saturday copied the whole purchasing portal of one state's universities and found 15 (section 14).
- **The EU's own portal of funded projects.** It has no code that tenders quote. The national registers do.
- **Korea's pre-tender notices and the device plans of Norway, Denmark and most Finnish counties.** Tested, nothing usable.

## 18. Limits

Section 2 lists what our audit corrected. These limits remain.

- Some trace dates are the date of an archived copy, so the real warning was longer than we state.
- Hit rates that only count tenders on TED understate the true rate. Purchases below the EU threshold go to national portals that we did not always read.
- Many traces were measured on medical and laboratory equipment only. We did not carry those rates over to other sectors. Each card says what it was measured on.
- Some cards have only one of the bench's two baselines, and a card with one baseline cannot pass. Each card says which it has. Traces that have not been on the bench carry the baseline their own agent built, or none.
- Where a pair is matched by reading (same buyer, same thing), some matches are wrong. In the audit's sample this is where most failures were. Exact-code pairs held.
- In some rows the "tender" end is an award notice, a direct award or a prior notice. At least 12 of the 80 sampled rows are like that.
- Some trace dates are not the day of publication. Examples: the day a funding period starts, or the day Italy creates a code, which is about 8 days before the register shows it.
- Where the bench, an earlier script count and the hand-checked pairs in the proof table disagree, the card gives the bench figure and names the others. Colombia had the largest gap: 104 days or more by script, and 21.5 days on the 16 hand-checked pairs. The bench then found that 84% of the linked plan lines were not ahead of their tender at all (card A9).
- Numbers counted backwards, starting from the tender, show that a trace exists. They do not show how often a trace leads to a tender. Each card says which way its number was counted.
- Nine rows of the proof table failed the second agent's check and are marked, among them three Czech tender dates that were 6 to 28 days off and five German rows that named the wrong buyer.
- Germany is thin outside Thüringen. Budgets and council papers there rarely name the device.
- Predictions about the future have not had time to come true. The 5,281 open predictions were written down on 28 November 2026. How many of them get a tender can only be counted later.

## 19. Who did the work

Everything here was built during the hackathon weekend. The team directed AI coding agents (Claude Code) that did the research, the scraping of public sources, the measurements and the first drafts of this report and its figures. Each kind of trace was one agent's task and ends in a script and a result file with a verdict.

The rules themselves are plain. No AI model decides how sure a prediction is. Each rule's hit rate is a count.

How the AI's work was checked:

- A second agent that did not see the first one's work re-opened the tenders (section 1).
- A third agent attacked the headline claims and re-opened both ends of 80 random pairs (section 2).
- The pictures of documents and satellite images in this report are real captures, not drawings.

The data: the tender data set that Viran provided, our own copy of TED (3.3 million notices from January 2023 to November 2026), and the public registers named on each card. We used no personal data. Buyers appear as organisations and units.

## 20. The whole test list: all 60 rows

One row for each kind of trace we tested before the bench existed, plus one row for the tool. The rows are in the order of our earlier verdicts: the ones we called proven first, the ones we called dead last. The letters in brackets point to the card.

- **Pairs** is the number of rows the trace has in the proof table. The proof table only holds pairs for which we stored both links.
- **Days early** is a median. **How often right** is the share of traces that a tender followed. For a trace with a card, both are the bench figures on the card. For the others they are our own counts from before the bench, and the last column gives the bench's figure where it has one.
- **Our verdict before the bench** is the one we gave on Saturday morning: 14 proven, 41 partial, 4 dead and 1 tool.
- **Bench verdict** is the one this report uses. A figure such as "33% against 28%" is the bench's hit rate against the same buyers on random days.

Five things to know:

- The bench's 110 ideas are not these 60 rows. A row is one research assignment and can hold several bench ideas, and 23 bench ideas are new. So the bench's count (9 proven, 76 partial, 25 dead) cannot be read off this table.
- Of the 14 rows we called proven, the bench keeps three (8, 10 and 14) and part of a fourth (row 1, for building works). It lowers nine: eight to partial (2, 3, 4, 6, 7, 11, 12 and 13) and one to dead (9). Row 15 tests what a trace says, not when the tender comes, so it has not been on the bench.
- The usual reason for a lower verdict: the bench asks whether the same buyers would have tendered anyway. Our earlier counts often had no such baseline (section 1).
- Two rows repeat a trace that another row covers. Row 23 is an earlier, cruder measurement of row 3. Row 18 tested grant numbers across the EU, and its Spanish part is the same list as row 2.
- Row 5 counted as proven until Saturday evening. Wave 3 lowered it to partial, and the bench then marked it dead (card B4).

| # | The trace, in plain words | Where | Pairs | Days early | How often right | Our verdict before the bench | Bench verdict |
|---|---|---|---|---|---|---|---|
| 1 | Italy's project code (A1) | Italy | 50 | 58 for supplies; 202 for large building works | Supplies 21% (785 of 3,804). Large building works 19% (562 of 2,901). Services 8% (1,777 of 21,262) | Proven | Proven for building works. Partial for supplies and services |
| 2 | Spain's research equipment grant lists (A3) | Spain | 71 | 340 | 58% (125 of 217) for the 2021 list | Proven | Partial: one list, so nothing later to test it on |
| 3 | Czech device commission opinions, measured with a baseline (B1) | Czechia | 21 | 132.5 | 50% (226 of 456), against 39% on random days | Proven | Partial |
| 4 | City hospital budgets (B2) | Japan | 25 | 118 | 58% (14 of 24), against 11% at similar operators | Proven | Partial |
| 5 | Research equipment grants (B4) | Finland | 13 | 230.5 | 70% (30 of 43), against 68% on random days | Partial. Proven until wave 3 (card B4) | **DEAD** |
| 6 | County device plans (B5) | Finland | 16 | 69 | 13 of 13, against 71% on random days | Proven | Partial |
| 7 | Region purchase plans (B6) | Sweden; nothing usable in Norway, Denmark or most Finnish counties (the Finnish plans that work are row 6) | 65 | 110 to 246 | Skåne 64% against 43%. Västra Götaland 61% against 48%. Halland 48% against 33% | Proven | Partial |
| 8 | Pipeline notices (A8) | United Kingdom; Australia partial | 24 | 142; 181 for medical and laboratory | 14% (739 of 5,210). Medical and laboratory 18% (57 of 324) | Proven | Proven |
| 9 | Purchase requests in the central register (A7) | Greece | 14 | 5 | 40% (156 of 390). 53% of the linked requests are not ahead of their tender | Proven | **DEAD** |
| 10 | Lines in buyers' purchase programmes (A2) | Italy; Poland partial | 30 | 152 | 15% (295 of 1,984) | Proven | Proven |
| 11 | Monthly list of EU-funded projects (A4) | Czechia; Hungary partial | 95 | 93 | 17% (153 of 877) for hospitals and universities | Proven | Partial. The Hungarian part is dead: 1% (18 of 1,680) |
| 12 | World Bank procurement plan lines (A11) | World Bank borrowers | 32 | 70 | 6% (21 of 360) | Proven | Partial |
| 13 | EU-fund project numbers on selection lists (A5) | Poland | 18 | 186.5 | 5% (48 of 931) | Proven | Partial |
| 14 | The buyer states when its next tender comes (S2) | EU | 413 | 357 | 66% (549 of 835), against 41% on random days | Proven for medical equipment; elsewhere it barely beats its placebo | Proven for a time stated in words. Partial when any notice with the field filled in counts (71% against 63%) |
| 15 | The requirements written in a trace, compared with those in the tender. This tests what a trace says, not when the tender comes | 5 countries | 29 | Does not apply | 77 of 82 requirements came back | Proven | Not on the bench |
| 16 | Notices that East Asian buyers publish before the tender: public review of tender documents (A10); purchase intentions (B9) | Taiwan, Zhejiang; Korea dead | 229 | Taiwan 17.5; Zhejiang 57 | Taiwan 82% (102 of 125). Zhejiang 68% (1,270 of 1,859), against 52% | Proven for Taiwan and Zhejiang, dead for Korea; the row counts as partial | Partial for both. Korea was not scored |
| 17 | Draft specifications (B3) | Japan | 302 | 76 | 90% (91 of 101) | Proven for Japan. The row also holds a second trace, instrument grants in the United States, which gave no pairs. So the row counts as partial | Partial |
| 18 | Research grants, then tenders quoting the grant number | Spain, EU | 41 | 247 | Spain's 2024 round 19% (60 of 315). EU-wide grants 1.2% (61 of 4,930) | The Spanish part is proven (row 2); the row counts as partial | Partial |
| 19 | National registers of EU-funded projects (A6, A7) | Slovakia, Greece; the EU's own portal is dead | 19 | Slovakia 199 | Slovakia 7.5% (125 of 1,666); 10% for grants of EUR 1 million or more | Partial; close to proven in Slovakia and Greece | Partial |
| 20 | Annual purchase plan lines (A9) | Colombia; no dated plans in Paraguay and others | 16 | 44 | 30% (20 of 66). 84% of the linked lines are not ahead of their tender | Proven for Colombia; the row counts as partial | **DEAD** |
| 21 | National awards for research facilities (B8) | Ireland, Czechia | 29 | About 100 | Ireland 9 of 15 facilities | Proven for Ireland and Czechia on small samples, so the row counts as partial | Not on the bench |
| 22 | Research equipment decisions (B10) | Canada, Québec | 14 | 101 | 89% (41 of 46) for decisions that name an instrument; 23% (56 of 248) for all | Partial; small sample | Partial |
| 23 | Czech device commission opinions, first measurement | Czechia | 20 | 294.5 | 6 of the 10 latest opinions | Partial; replaced by row 3 | Partial. The same trace as row 3 |
| 24 | Buyers' own tender calendars (B7) | Netherlands, Sweden | 119 | 103 | 81% (21 of 26) at one Dutch university, against 30%. One Swedish university: 32% against 36% | Proven for the calendars. The row also holds a second idea that failed: that a tender shows on the national portal long before it shows on TED. So the row counts as partial | Partial |
| 25 | Purchase plans | Vietnam, Brazil | 26 | 5 | Vietnam 78% (69 of 89) | Proven for Vietnam, with 3 days of warning; the row counts as partial | Partial |
| 26 | New research clusters, then instrument tenders quoting the cluster number | Germany | 36 | 445.5 | 24% of 70 clusters within 11 months | Partial | Partial: too few cases to score |
| 27 | Approved grants for large research instruments | Germany | 160 | 185 | Not measured; 160 pairs | Partial | Partial: 33% (76 of 230), against 28% |
| 28 | A state ministry hands over a grant for a named large hospital device | Germany, Austria | 17 | 496.5 | 9 of 10 large devices; 0 of 5 small items | Partial | Partial: 4 of 5 |
| 29 | A buyer hires a planner for medical technology | Germany | 62 | 1530.5 | 53% against 49%: almost no difference | Partial; no use | **DEAD**: 24% (65 of 273), against 23% |
| 30 | National research equipment programme lists | France | 20 | 1009.5 | Not measured; 20 pairs | Partial | Partial: 0.5% (2 of 392) |
| 31 | Health agency permits for a new scanner | France | 20 | 246 | 13% followed by the hospital's own tender | Partial | **DEAD**: 19% (39 of 205), against 21% |
| 32 | Letters from the radiation safety regulator that mention a planned project | France; Spain dead | 6 | 173.5 | About 1 in 3 (5 of 15) | Partial; France in a minority of cases, Spain dead | Partial: 0 of 43 |
| 33 | Research grants that name an instrument | United Kingdom | 16 | 74 | Not measured; 16 pairs | Partial | Partial: 26% (32 of 123) |
| 34 | A dated donation to a public health service | Spain, Portugal | 26 | 282 | Not measured; 26 pairs | Partial | **DEAD**: 13 of 14, against 100% |
| 35 | A national programme that lists its partner hospitals | Romania, Spain | 15 | 197.5 | Not measured; 15 pairs | Partial | Partial |
| 36 | A published opening date for a new hospital or laboratory building | Nordic countries, Germany | 44 | 339 | Not measured; 43 tenders at 12 buildings | Partial | Partial |
| 37 | A tender to design or build a new hospital or laboratory | EU | 25 | 157 | 49 buildings linked to 57 equipment tenders | Partial | Partial: 24% against 15% for notices of a new building. 31% against 28% for a hospital works tender, then imaging |
| 38 | Ground cleared, seen by satellite (K1) | Finland and four neighbours | 19 | 27 to 31 months, one hospital | One hospital checked | Partial | Partial: two cases |
| 39 | Words spoken in streamed council meetings (L1) | Finland | 11 | 33 | 13 of 15, against 79% on random days | Partial | **DEAD** as a rule. The listed pairs are partial |
| 40 | A tender that ends with no winner (S1) | EU | 24 | 29 | 30% (119 of 395), against 8% on random days | Partial; beats its baseline, short lead | Partial |
| 41 | A public building fails (S4) | Finland | 13 | 199.5 | 10 of 11, against 48% on random days | Partial | Partial |
| 42 | A court cancels an award (S5) | Finland | 26 | 62 | 56% (35 of 62) within 240 days, against 47%. A stricter count on all rulings: 37.3% against 2.9% (card S5) | Partial | Partial |
| 43 | A maker leaves a product line | EU | 13 | 579.5 | 3.0 times the comparison in one case; no rise in three others | Partial | Partial: 4 of 14 |
| 44 | A maker's end-of-support date | EU | 45 | Does not apply | Of all known owners of the product, 6% tendered. 30 buyers quote the end-of-support date in a tender published a median 839 days before that date | Partial | Partial |
| 45 | A notice that names a device and the year it was installed | EU | 6 | 140.5 | Not measured; 6 pairs | Partial | **DEAD**: 46% (248 of 535), against 42% |
| 46 | A tender that states the end-of-service date of a machine; product recalls | EU | 8 | 216 | Recalls: 0 of 26, dead | Partial | Partial |
| 47 | Tenders that quote an earlier dated document, such as a permit | EU | 11 | 330 | 1.9% of tenders quote one | Partial | Partial |
| 48 | A buyer starts paying a tender consultant | Finland | 18 | 180 | 8%, 2.3 times the baseline | Partial | Partial: 0 of 67 |
| 49 | Job adverts that say equipment "will be procured" | Sweden | 12 | None: the adverts came a median 72.5 days after the tender | 3 of 5 | Partial; no use | Partial: 4 of 5, against 80% |
| 50 | The legal end date for buying services, without competition, from a company that municipalities own jointly | Finland | 16 | 137 | 63 of 291 so far | Partial | Partial |
| 51 | A court ruling, or the sale of the company, takes away a public company's right to sell to its owners with no tender. The owners must then tender | Finland | 17 | 140 | Not measured; 17 pairs | Partial | Partial |
| 52 | A listed company announces that a public buyer is ending its contract | Finland, Sweden | 12 | 622 | 1 of 2 | Partial | Partial |
| 53 | The supplier of a running contract goes bankrupt | Finland, Norway | 9 | 56 | 45% against 62%: worse than the comparison | Partial; no use | Partial: 12 of 18, against 48% |
| 54 | A supervisor orders a county to shorten its care queues | Finland | 9 | 209 | No better than counties with no order | Partial; no use | **DEAD**: 25 of 26, against 70% |
| 55 | Federal agency purchase forecasts | United States | 44 | 204 | 12% of 4,623; 9% for instruments | Partial | Partial: 0.4% |
| 56 | Our local copy of TED (a tool, with one demonstration on it) | EU | 12 | Does not apply | Not a trace | Tool | A tool |
| 57 | A cyber attack on a public body (S3) | EU | 27 | Does not apply | 14 of 16 tendered IT in the year before the attack, 13 of 16 in the year after: no rise | Dead | **DEAD**: 12 of 14, against 73% |
| 58 | Creation dates hidden inside tender document files | EU | 14 | None: the file dates are 147.5 days old, and nobody can see them before tender day | No warning: visible only on tender day | Dead | Not on the bench |
| 59 | A script that searches for any "buys A, then tenders B" pattern | EU | 13 | 152 on its 13 example pairs | 42,526 patterns; for medical equipment only the prior notice beats the placebo | Dead | Not on the bench |
| 60 | One hospital's end-of-service statement predicts other owners of the same model | EU | 11 | 168 | 12% against 24%: worse than the comparison | Dead | Partial: 26% (13 of 50), against 31%. Too few to call dead |

Besides these 60, nine single cases of other kinds are in the proof table, such as a loan from the European Investment Bank followed by a tender. They are too few to count as a tested trace. Thüringen (card A12) was added after the list of 60 was closed, so it has a card and no row.

[^leverano]: 239 days is counted from the day the code was created, 12 February 2026. The register shows a new code about 8 days later, by our estimate. Counted from that day, the public warning was 231 days.
[^threemillion]: The film says the script "read three million tender notices". The first run of the script, which found Italy's code, read a sample of up to 500 notices per country. All matching and all measurements ran on the full copy of 3.3 million notices, and the script itself was re-run on the full copy on 28 November.

