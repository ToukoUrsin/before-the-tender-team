# Hub write-up, Viran challenge

Submitted to Viran on 29.11.2026 at 10:58 UTC (12:58 Helsinki); the hub shows "Submitted Sun 12:58 · Viran judges this write-up". First submitted 10:22 UTC; adding the Drive link to the description at 10:57 UTC set it back to "not submitted yet", so it was submitted again. Any edit needs Submit pressed again afterwards. The hub keeps the write-up editable until 15:00 Helsinki; partners see the version at 15:00.
Form: https://prompthack.aaltoes.com/hackathon-05/team/project?for=viran . This file is what is on the hub.

## Project name

Before the tender

## One-line pitch (136 of 140 characters)

Six methods to find the signals a purchase leaves before its tender, one test for all of them, and a sealed forecast of 485,798 tenders.

## The story (4,736 of 5,000 characters)

The problem
A public tender gives a supplier about 30 days. The purchase began years before: someone needed it, found the money, approved it and put it in a plan. Each step leaves a public signal with a date.

Six methods to find those signals
- Follow the project code. Italy gives each funded project a code, and the tender must quote it. For large building works a tender followed 19% of 2,901 codes, a median 202 days early. A script that looks for repeating codes in tender notices, and one agent reading national portals, found the same kind of code in 9 countries.
- Who approves the money. Poland's health ministry lists the hospital projects it funds. 37% of 494 listed projects got the hospital's tender within a year, a median 98 days early. Hospitals not on the list: 12%.
- What is said in meetings. Councils say it before they tender. 68% of spoken plans were followed by the tender (32 of 47 sampled). By chance: 0.8%. A median 83 days early, 267 cases in 8 countries.
- Seen from orbit. At 10 of 11 hospitals the scanner tender came after we saw the ground broken, a median 12 months later. The building tender is the earlier signal. The satellite confirms the works started.
- A new building. See the next block.
- A failed tender comes back. Spain, after a tribunal strikes down the tender documents: 33% against 11% by chance, 145 days early. Europe, after no winner: 29% tender the same thing again within 180 days, by chance 9.0%, only 25 days early.

Construction, Viran's next sector
- Finland: 25% of design tenders for a named building were followed by the building tender within two years (239 of 955). By chance: 8.6%. A median 326 days early.
- Italy: 19% of project codes were followed by the building tender, 202 days early (562 of 2,901).
- A building tender also tells what goes inside: 1,720 new buildings are due to buy equipment and furniture now, of 3,787 tendered since January 2024.
- The forecast holds 163,233 construction tenders.

How we tested
Every signal took the same test: a dated list, checked against 2,120,847 tenders and compared with the same buyers on random days. 1,633 signals tested: 382 work, 982 work partly, 269 do not work. A re-check fetched both documents of each case again: 58,518 of 68,486 cases passed.

Two tests nobody can fake
- A US list frozen on 28 November 2025 and checked a year later: 7 of 8 signals held. Designer notices at veterans' hospitals: 128 of 999 got their building tender, against 2 of 2,109 in reverse order.
- Today's forecast is sealed. File forecast_sealed_20261129T003241Z.csv, SHA-256 04228677266a1970e263663816b8f6b4db9870252cdeeb6cd91a6508732fba20, 29 November 2026, 00:32 UTC. Check us in 90 days. The sealed file and the data: https://drive.google.com/drive/folders/1G8UnFmVdK-dHzZfbINehSKgr5_sfdO8O

The forecast
485,798 tenders flagged that do not exist yet, each with the buyer, the thing and a likelihood. The model expects 49,547 of them to come. Most rows are unlikely, and the list says so: 335,990 are below 10%. 163,233 are construction, 44,552 medical, 10,292 laboratory. Tested on the past, the high numbers are too high: of 100 rows the model put at 40 to 60%, 36 came. Every row prints the tested number.

On Viran's own tenders
Of 8,615 tenders, 545 were announced by the buyer. We would have flagged 607 more, a median 111 days early. In Finland we see 18.1% of tenders coming, a median 194 days early. Medical: 37.9%.

What failed
- 269 signals do not work, and they stay on the list.
- A cyber attack: 13 of 16 bodies tendered IT in the year after, and 14 of 16 in the year before.
- A grant, matched by buyer: 98% against 98% by chance.
- Market consultations: on a re-check, 18% of the hits were the same purchase.
- An agent told to act as a hostile judge found 2 of our 15 showcase cases wrong and 4 weak. All 6 were replaced.

What Viran can use on Monday
- One file with Finland's 4,128 flagged medical, laboratory and construction tenders: buyer, thing, dates, likelihood and the signal behind each (the "Monday pack" link).
- Each signal that works as one sentence a developer can implement, with its public source.
- The sealed forecast and its hash, to check us.
- Tender Watch, an agent hosted on Maritime, checks 6 tender portals every morning: https://api.maritime.sh/a/076286a2-b813-43a5-add9-098b3b0bf173

Tools
The Stage walks through the six methods. The Explorer opens each signal with its source documents.

What is AI about it
AI coding agents (Claude Code) did the research and the measuring, and later runs checked them. No model decides a prediction: a signal fires when a register gains a line. Everything was built this weekend; there is no earlier code. The code is shown at the demo on request.

## Links (the hub allows six)

- Demo: https://before-the-tender.fly.dev/
- Video: https://before-the-tender.fly.dev/film60.mp4
- Slides: https://before-the-tender.fly.dev/deck.pdf
- Full report: https://before-the-tender.fly.dev/report/
- Evidence: every signal and its documents: https://before-the-tender.fly.dev/explorer/
- Monday pack: 4,128 Finnish tenders: https://before-the-tender.fly.dev/report/monday/finland_medical_lab_construction.csv

The Tender Watch agent's address is in the story and in the Maritime note, because the hub has no seventh link.
No repository link: the story says the code is shown at the demo on request.

## Screenshots (five, with captions; files in hub/)

1. hub/hub1_methods.png: Six methods to find the signals a purchase leaves before its tender. Each one opens its own slide.
2. hub/hub2_construction.png: Construction, Viran's next sector: three tested numbers and Finland's ten most likely building tenders that are not announced yet.
3. hub/hub3_orbit.png: Seen from orbit: free satellite pictures of one hospital site in Finland. The MRI and CT tender came 839 days after the bare soil.
4. hub/hub4_tested.png: How we tested: 1,633 signals took the same test. Each dot is one signal, by days early and how often the tender followed.
5. hub/hub5_forecast.png: The forecast: 485,798 tenders flagged that do not exist yet. The model expects 49,547 of them to come.

## Maritime prize: the note on the team page ("How we used Maritime", 1,477 of 1,500 characters)

Written and saved at 10:30 UTC by the "Maritime Hackathon Submission" thread; read back from the hub at 11:00 UTC, identical. It replaced the earlier 770-character note. Do not save the old note again.

Tender Watch is an agent that lives on Maritime: https://api.maritime.sh/a/076286a2-b813-43a5-add9-098b3b0bf173

It holds 5,276 open predictions of public tenders that are not published yet, all registered on 28 November 2026. Every morning at 05:00 UTC a Maritime cron trigger wakes the sleeping container. The agent checks six tender portals (the EU's TED, Greece's KIMDIS, Japan's national register, Taiwan's PCC, the UK's Find a Tender, the World Bank), matches new tenders against its predictions, updates its public page and chat and goes back to sleep. No laptop is open. This morning's run started on time by itself.

What Maritime made possible
- The ledger is on the persistent volume. The predictions and their registration times survived 9 deploys this weekend and every sleep, unchanged.
- The public URL is the score page, hits and misses both. Anyone can open it without us, and a visit wakes the agent.
- The chat answers from the ledger. Ask it "how many of your predictions have come true?" or "what should a medical device seller in Finland work on first?"

It audits itself: a match counts as a hit only after the signal and the published tender were both read. So far 0 hits on tenders published after registration. 3 matches to earlier tenders pass the audit and 10 were withdrawn. The page shows all of them.

A forecast is only worth something if somebody keeps checking it. On Maritime the agent does that after the hackathon ends. Check it in 90 days.

## Not done on the hub

- No team photo.
- "Same project for both challenges" is off: the Atenos write-up is separate and belongs to another thread.
