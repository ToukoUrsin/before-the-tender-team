# Before the tender: team repo

Private copy of our Viran project (PromptHack 05, team Armchair Strategists) for the three of us.
Please keep it inside the team until the hackathon is over.

It is a snapshot of the working folder, taken 29 Nov 2026 10:30 UTC (the time is also in `team/SNAPSHOT`). The work goes on, so numbers here can be a few hours behind the deck. If two numbers disagree, `deck/NOTES.md` and `deck/QA.md` in the newest snapshot win.

- The deck we present: https://before-the-tender.fly.dev/
- Every idea with its test card: https://before-the-tender.fly.dev/lab/
- Every idea in one table: [RESULTS.md](RESULTS.md)
- The film: [60 seconds](film/before-the-tender-60s.mp4) and [the full 4 minutes](film/before-the-tender-full.mp4)
- Things to pick up if you have time: [TASKS.md](TASKS.md)
- Two short guides (PDF, 10 minutes each): [where the signals come from](team/guides/Before%20the%20tender%201%20-%20Where%20the%20signals%20come%20from.pdf) and [how we test a signal](team/guides/Before%20the%20tender%202%20-%20How%20we%20test%20a%20signal.pdf)

Submission closes Sunday 29 Nov at 15:00, demos from 15:10.

## The project in two minutes

Viran's challenge: see a public purchase coming before the tender is published.

Our answer: a tender is the last step of a purchase. Before it, someone finds the money, someone has to approve, someone plans. Each step leaves a public trace. We collect those traces, turn each into a one-sentence rule, and test every rule the same way against 2.1 million real tender calls.

The parts, in the order of the deck:

- **Route A, the code.** In some countries every public investment gets a code in an open register, and the tender has to quote that code. Italy's project code (CUP) is the main example. Same code, letter for letter, months apart. Viran did not know about it and said it is our strongest card.
- **How the codes were found.** A script reads tender notices and looks for strings that repeat in the same shape. No AI, no knowledge of any country. That is `lab/find.py shapes`.
- **Route B, who must say yes.** Where there is no code we ask who has to fund, approve or plan the purchase before it can be tendered, and read that body's public decisions. Example: the Czech ministry commission that approves every large medical device.
- **Listen.** Finnish county councils stream their meetings. Some purchases are said out loud months before the tender and are not in the written minutes.
- **Look.** Free satellite and aerial photos show how far a hospital building is. The equipment is bought in a fixed order as the building rises.
- **The sudden ones.** A tender that ends with no winner, or is cancelled, often comes back.
- **The bench.** One fixed test for every idea (`lab/bench.py`). It gives each idea a card with a verdict: PROVEN, PARTIAL or DEAD. Dead ideas stay on the list. Viran told us a trustworthy way to test ideas is worth more than one proven idea, so this is the centre of the pitch.
- **Our own audit.** Before submitting we set an agent against our own report to break the numbers. It broke some, and we show which.
- **Tender Watch.** An agent that holds the open predictions and checks six tender portals every morning.

## Read in this order (about 40 minutes)

1. [BRIEF.md](BRIEF.md): the challenge and the three judging criteria (creativity, proof on real dated cases, interpretability). 3 min.
2. [VIRAN-ANSWERS.md](VIRAN-ANSWERS.md): what Viran said on Discord and on the call with Touko. This drives every choice. 3 min.
3. [deck/NOTES.md](deck/NOTES.md): what we say, chapter by chapter, with the numbers on screen. 10 min.
4. [deck/QA.md](deck/QA.md): the ten hardest questions and the honest answers. Read this one twice. 5 min.
5. [RESULTS.md](RESULTS.md): every idea and what the bench said. 5 min.
6. [submission/v3/WRITEUP.md](submission/v3/WRITEUP.md): the full report (PDF next to it). Skim the headings, read what you get asked about.
7. [submission/AUDIT.md](submission/AUDIT.md): where our own numbers broke.

Deeper, only if you need it: `lab/STATUS.md` (what exists in the lab), `lab/DIFFS.md` (where the bench disagrees with the report and why), `signals/proof/` (one page per trace family), `SIGNALS.md` and `signals/*.md` (the first-day catalogue of several hundred ideas, most never tested).

Two counts you will hear and should not mix up: the report counts 60 kinds of trace on the older, softer test; the bench counts 110 ideas on the harder test, so fewer pass. `deck/QA.md` has the sentence for it.

## Test an idea yourself

Setup, once (Python 3.10 or newer, about 1.5 GB of disk):

```bash
git clone https://github.com/ToukoUrsin/before-the-tender-team.git
cd before-the-tender-team
python3 -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install duckdb
bash team/get_corpus.sh       # the tender index: 4.7 million notices, Jan 2021 to Nov 2026
```

`get_corpus.sh` needs the GitHub CLI (`gh auth login`). Without it: open Releases on GitHub, download the files of `corpus-v1`, put the `.parquet` files and `META.json` in `lab/corpus/` and unpack `corpus_extra.tar.gz` inside `lab/`.

Then try the example. It takes under a minute:

```bash
python3 lab/test_idea.py "If the Czech device commission publishes an opinion for a hospital, expect a medical call (CPV 33) from that hospital within 365 days" team/example.csv --id my-first-test
```

It prints a card. This one comes out DEAD: 92% of the hospitals do publish a medical call within a year, but 91% do on a random day too. The version in the lab names the device as well ("expect a call for the same device") and comes out PARTIAL. That difference is the whole point of the bench.

### Benchmark your own algorithm or idea

1. Write the rule as one sentence: "If X happens, expect a tender for Y from the same body within N days."
2. Make a CSV with one row per signal. Columns: `date` (the day the signal was public), `org` (the body expected to buy, in the local language if possible), `country` (ISO code), `url` (where the signal can be read). Optional: `id` (a code the tender will quote), `text`, `value_eur`, `cpv`, `expected_date`.
3. Put in **every** signal the source issued, also the ones that led to nothing. With hits only, no hit rate can be computed.
4. Run `python3 lab/test_idea.py "your sentence" your.csv --id your-id`. The window comes from "within N days / months / years" and the sector from "CPV 33" in the sentence. `python3 lab/test_idea.py --help` has the details.

The card tells you: how many signals were followed by a tender, how often the same bodies tender anyway, the lift, the lead time, how many real tenders the rule would have caught, and what to turn for fewer false alarms or fewer misses.

For full control (a text filter, a knob of your own, tenders that are not on TED) write the signal file by hand: the format is in `lab/SCHEMA.md`, and `lab/signals/existing/` has about 90 examples. Score it with `python3 lab/bench.py lab/signals/team/your-id.json`.

### What the verdicts mean

The pass marks are fixed at the top of `lab/bench.py` and are the same for every idea:

- **PROVEN**: at least 30 scoreable signals; the hit rate is at least 1.5 times that of the same bodies on random days and of similar bodies without the signal; the median lead is 30 days or more; the signal really comes before the tender; it still holds on the newest signals.
- **DEAD**: the test rules a useful lift out, for example because these bodies tender this often anyway.
- **PARTIAL**: everything in between. The card says which mark was missed.

When the link is a code that the tender quotes exactly, chance is not the question. The bench checks instead that the code was not already in a tender before the signal was public.

## Where to put your work

- Signal files you want to keep: `lab/signals/team/`. Lists (CSV) and notes: `team/`.
- After scoring, run `python3 team/results_table.py` (adds your idea to the top of RESULTS.md) and `python3 lab/build_site.py` (adds it to `lab/site/index.html`). Commit the signal file, the card in `lab/cards/` and both views, and push to `main`.
- Please do not edit other folders: they are replaced by the next snapshot. `lab/signals/team/`, `lab/cards/`, `lab/candidates/` and `team/` are kept.
- Tell Touko when something is worth showing. He decides what goes into the submission.

Three rules for every file:

- Organisations only. No person's name and no e-mail address.
- The date is the day the signal was public, not the day you found it.
- Every signal needs a link that opens.
