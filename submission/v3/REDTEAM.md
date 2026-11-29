# Red team findings: the hostile judge

Final version, 29 November 2026, 02:10 UTC (first version 02:06 UTC). Reviewer: one agent, alone. Nothing in the report, hub text, site or data was changed.
Line numbers are those of 02:05 UTC. WRITEUP.md was being edited while I read, so check the quoted words if a line has moved.

## Findings, worst first

### 1. One of the 15 headline pairs is not a tender that came back: it is a correction to a tender that was already running

- **What is wrong.** Rule 2, pair 1 (Catalan haemodialysis): the "tender again" we link is a change notice to a tender first published before the ruling.
- **Where.** WRITEUP.md:85. headline.json, case W4FRBEC1352025. Stage chapter 3 and https://before-the-tender.fly.dev/explorer/?signal=frt-es-pliegos-annulled&pair=W4FRBEC1352025
- **What I saw.** TED 591995-2025 (10 September 2025) is headed "Contract or concession notice, standard regime, Change notice". Its section 10 says "Version of the previous notice to be changed: 87742-2025. Main reason: information updated". The live TED page prints "This notice changes the previous version 87742-2025". TED 87742-2025 was published on 10 February 2025, 44 days before the ruling of 26 March 2025, with the same file number SCS-2025-23. The ruling upholds the appeal in part ("Estimació parcial"). So the buyer reopened the same tender with corrected documents and a new deadline (10 October 2025). WRITEUP.md:78 counts exactly this as a false alarm: "some fix the documents inside the running tender". Our own Explorer picture of this tender shows the words "Change notice", so the judge sees it without leaving our site.
- **It reaches the 35%.** The Explorer holds 30 saved hits of this rule. 4 of them are TED change notices, so the same tender reopened: W4FRBEC1352025 (above, 168 days), W4FRBEC1082024 (TED 223323-2024 changes 745531-2023, 34 days), W4FRBEC1522026 (TED 337036-2026 changes 851509-2025, 39 days) and W4FRBEA3742025 (TED 549669-2025, "Change notice", 58 days). An appeal against tender documents is always against a tender already published, so in each of these the first publication is older than the ruling. If the share holds, about one hit in eight behind the 35% is a reopened tender.
- **Fix.** Replace the pair with one whose tender is a new procedure with a new file number, as the two Madrid pairs are. If none is ready, say what happened: "10 September 2025: the health service reopens the tender with corrected documents and a new deadline (a change notice to TED 87742-2025)". Then say in the rule text whether a reopened tender counts as a hit, and how many of the 96 hits are change notices.

### 2. The Stage still shows older numbers for two rules that the hub and the report state differently

- **What is wrong.** Two figures on the Stage disagree with HUB.md and WRITEUP.md.
- **Where and what I saw.**
  - Tender with no winner. stage/js/chapters.js:580 and :593 print "32%" against "9.5%" (954 of 3,000). chapters.js:649 prints "32% of 3,000" against "10%". HUB.md:31 and WRITEUP.md:77 say 29% against 9.0% (25,283 of 86,504). WRITEUP.md:397 names 32% against 10% as the first sample. Three different baselines for one rule: 9.0%, 9.5%, 10%.
  - A contract ends. chapters.js:646 prints "32% of 1,119" against "21%", "Proven. Lift 1.71". chapters.js:112 to :116 carry the same 32% against 21%. HUB.md:39 and WRITEUP.md:164 and :1512 say 21% (12,625 of 60,453) against 12%, proven.
  - The deck has the same older pair: deck/NOTES.md:162 gives slide 10 as "32% 9.5% tender again within 180 days of no winner". I could not read deck.pdf itself (no text layer).
- **Fix.** Put the report's figures in both Stage places (29% against 9.0%; 21% of 60,453 against 12%), or label the Stage figure "first sample of 3,000" and print the headline beside it.

### 3. The Explorer page for rule 4 opens with 19% and 342 days; the hub, the report and the Stage say 25% and 326 days

- **What is wrong.** The rule's own page gives a different hit rate and a different warning than the headline.
- **Where.** https://before-the-tender.fly.dev/explorer/?signal=w4-precursors-fi-hilma-design-works (data: explorer/data/signal/w4-precursors-fi-hilma-design-works.json, base and lead). Against HUB.md:33 and the Stage rule table.
- **What I saw.** The page prints "19 of 100 times. 164 of 846 signals followed" and "Median warning 342 days early". HUB.md:33 says 25% against 8.6%, median 326 days. The page does explain in small print: "Without the first-sighting filter: 25 of 100 (239 of 955) against 9". But the large number is 19, and 342 days appears nowhere in the hub or the report's rule 4. The data file also still holds "lift_random 6.38" and a random rate of 3.0%. The Polish rule page is fine on screen (37, 12, 98 days), but its data file still holds "lift 39.23 ... over a baseline of 0.9%" in a check text; I did not see it rendered in the first 6,000 characters of the page.
- **Fix.** Make the large numbers on this Explorer page 25 of 100 and 326 days (the same sample as the hub), and move the 19 of 100 to the small print. Remove the 39.23 and 0.9% text from the Polish data file or confirm it is never shown.

### 4. Rule 4, pair 1 (Niuvanniemi): the tender date is the date of a correction, and the report says it counts from first publication

- **What is wrong.** The works tender was first published 24 days earlier than the date we print.
- **Where.** WRITEUP.md:125. headline.json, case W4PF0023. Explorer pair page. Evidence pair.json.
- **What I saw.** We link Hilma notice 136188, published 10 September 2023. The Hilma page itself lists the history: "Julkaistu Hilmassa 23.8.2023 (Korjaus) (Vanha versio)" and "Julkaistu Hilmassa 17.8.2023 09:00 (Vanha versio)". The API agrees: 136188 has parent 134808 (23 August 2023, a correction), whose parent is 133613 (17 August 2023, the first publication, same title). So the warning is 354 days, not 378. WRITEUP.md:535 says every Hilma pair was counted again from the first publication, and WRITEUP.md:560 says only two links pointed to corrected notices. This is a third. Our Explorer picture of the tender shows the correction text ("Tarjouksen jättöajankohta muutettu").
- **Fix.** 17 August 2023, 354 days, link https://www.hankintailmoitukset.fi/fi/public/procurement/90487/notice/133613/overview . Change the Stage, the Explorer and pair.json to match, and correct the sentence at WRITEUP.md:560.

### 5. Rule 1: the hub says "a tender quotes the code", and none of the three linked tender pages shows the code

- **What is wrong.** A judge who opens the three Italian tender links cannot see the code, and two of the three dates differ by a day from the page.
- **Where.** HUB.md:30. WRITEUP.md:65 to :69.
- **What I saw.**
  - The three ANAC notice pages do not print the project code (the API behind them says hasCUP: false). The report admits this at WRITEUP.md:69; the hub does not.
  - Dates. The ANAC page for D85I24000090001 prints "Pubblicazione: 08/08/2024"; the report says 7 August 2024. The ANAC page for H51B25000000002 says 5 August 2025; the report says 4 August 2025. Our dates are those of the TED twins (475130-2024 and 509502-2025), which we do not link. The third (11 July 2025) matches.
  - The ANAC notice for D85I24000090001 is marked "Rettificato" and is no longer the active version (the API names a newer notice).
  - The signal date is our estimate (creation day plus 8 days); the register page prints only the creation day (23 May 2024, 9 January 2025, 7 April 2025). The report says so.
  - Buyer, object and order hold on all three. The Explorer pair pages do show the tie: the tender picture is the line of the authority's open data, "B2B6E36B58";"D85I24000090001". The report's own link does not lead there.
- **Fix.** Use pairs where the tender prints the code. We have one on the Stage already: C14D25002890007, TED 698049-2026, whose title ends "CUP: C14D25002890007" (I opened it; 9 October 2026, not a change notice). If the three stay, link the TED notice for the first two so the date matches, and add the link where the authority ties code to tender (https://dettaglio-cig.anticorruzione.it/cig/?cig=B2B6E36B58 for the first).

### 6. One person's name and the names of members of parliament are public in the Explorer's saved documents

- **What is wrong.** The rule is organisations only; two sets of saved texts on the live site carry personal names.
- **Where.** https://before-the-tender.fly.dev/explorer/ev/w4df-wb-agreement-names-object/W4DFP0713/tender.txt (answers 200). And explorer/ev/moon-b3-parliament-budget-motion/, the signal.txt of cases MS-B-B3-TAA-294-2019, MS-B-B3-TAA-209-2019 and MS-B-B3-TAA-449-2022 (the first answers 200 live).
- **What I saw.** The first file has a line "Osoba do kontaktów:" followed by a first name and a surname; the e-mail and phone after it are removed, the name is not. The three parliament files are raw XML of Finnish budget motions with the signers' first and last names in tags (34 name tags in one file). They are members of parliament signing a public motion, but they are still names of people.
- **Fix.** Blank the name after "Osoba do kontaktów" in that file. For the three motions, cut the signature block from the saved text or drop the files. Then run the name scrub on the label "Osoba do kontaktów" and on the XML tags EtuNimi and SukuNimi across explorer/ev.
- **Limit.** explorer/ev holds 25,407 text files. I searched them for e-mail addresses (none) and for a dozen contact and signature labels in six languages. I did not read them all.

### 7. "All traces Viran does not read today" will be challenged for rules 2 and 4

- **What is wrong.** The signal of rule 4 is a tender notice on Hilma, and the Europe figure of rule 2 is a TED result notice; Viran reads both portals.
- **Where.** HUB.md:29. WRITEUP.md:29 and :156.
- **What I saw.** The report does not say how we know what Viran reads. A Viran judge will say "we read Hilma every day". One of the three design pairs (Outokumpu, W4PF0056) also had the buyer's own prior notice for the works, Hilma 96208 of 20 March 2022, seven months before the tender. That is the yardstick the report says Viran already reads.
- **Fix.** Say "that Viran does not use as a warning today" and one sentence on how we know. Swap the Outokumpu pair for one with no prior notice, or say it had one.

### 8. The Explorer front page opens with other counts for Viran's own data than the hub

- **What is wrong.** First screen of the Explorer: 678 prior notices, 652 seen by our signals, median 183 days. Hub: 545, 607, 111 days.
- **Where.** https://before-the-tender.fly.dev/explorer/ against HUB.md:52.
- **What I saw.** "1,330 had a public trace first, a median of 104 days early. 652 were seen first by one of our signals, a median of 183 days before the call; 678 by the buyer's own prior notice." WRITEUP.md:241 and :1642 explain that this is a second run that cannot be summed with the first, and give 182 days, not 183. The judge who clicks "Explorer" from the hub has not read line 1642.
- **Fix.** One line on the Explorer front page: "A second, stricter count. The hub's 545 and 607 are the first run; see the report, section 12." Make 182 and 183 one number.

### 9. Three sentences in the hub claim more than the report supports

- **HUB.md:30**, "the code is public first in 92% of them". "Them" reads as the 19% (562 tenders). WRITEUP.md:54 says 92% is 688 of the 751 codes that a tender quoted at any time. Fix: "and of the codes a tender ever quotes, 92% were public first".
- **HUB.md:24**, "It found registers in nine countries without being told of any." WRITEUP.md:587 says "Between them, the script and the agent found nine countries"; some came from an agent reading national portals. The Stage chapter 5 repeats "9 countries, found by the shape of a code". Fix: "The script and one agent reading national portals found registers in nine countries."
- **HUB.md:36**, "lists of funded medical devices proven in four countries". WRITEUP.md:109 names Poland, Romania and Portugal. I could not find a fourth that is called proven; Czechia appears with a different measure. Fix: name the four, or write three.

### 10. Rule 3: the date of the signal is not on the page we link

- **What is wrong.** The three Polish list links download a PDF, and the PDF does not print the date we give.
- **Where.** WRITEUP.md:105 to :109.
- **What I saw.** Each gov.pl link answers 200 with "content-disposition: attachment". The PDFs print the dates of the call for projects, not the publication day. Our dates (12 November 2025, 31 October 2025, 10 March 2025) equal the files' Last-Modified header. The Explorer says so ("HTTP Last-Modified of the list PDF; it equals the publication date printed on the ministry's result page"); the report says only "the day the ministry published the list". Hospital, project title and funding number are on both ends of all three pairs, and the order holds.
- **Fix.** Link the ministry's dated result page beside each PDF, and add the Explorer's sentence to WRITEUP.md:109.

### 11. "239 days" is counted from the day the code was created; rule 1 counts from 8 days later

- **Where.** HUB.md:14 (caption of shot3), Stage chapter 4 (chapters.js:295 to :303), WRITEUP.md:594 and :1572.
- **What I saw.** 12 February 2026 to 9 October 2026 is 239 days. WRITEUP.md:594 says the register shows the code about 8 days after creation, and the three rule 1 pairs count from that later day. By the rule 1 method this pair is 231 days.
- **Fix.** "239 days after the code was created", or 231.

### 12. The public proof table opens with a pair that fails

- **Where.** https://before-the-tender.fly.dev/ proof_table.csv (linked in the hub), first data row C0001.
- **What I saw.** Lead of minus 872 days, strict_pass "no", and a long note on why it fails. Honest, but it is the first thing a judge sees in the file.
- **Fix.** Sort the file so passing pairs come first, or add a first column "passed".

### 13. Small things

- forecast_top20_by_sector.csv: 678 records in 680 lines. Two records (row_id 220a38394bb3 and eaaca7b55345) have a line break inside the "object" field. Excel reads them correctly; a simple script does not. Fix: replace line breaks inside fields with a space.
- The Explorer page of rule 2 says of itself: "This rule alone ... 0 of the 51 tenders of Viran's that it covers", and "Of the 16,905 real tenders this rule should catch, it saw 138 coming". Rule 1's page: "Of the 20,113 real tenders this rule should catch, it saw 587 coming". True and honest, but a judge reads it as "the headline rules catch under 3% of tenders". The hub and the rule text do not prepare the reader for it.
- Explorer picture of the Madrid ruling 369/2025 (pair W4FRBEM3692025, signal): the quoted operative part has the tribunal's page footer in the middle of the sentence ("Calle Manuel Silvela, 15 ... Tel. 91 720 63 46 ..."). An organisation's address, not private, but it reads as a broken quote.
- stage/js/chapters.js:130, a code comment still says "Six rules to start with". Not shown on the page.
- chapters.js:594 prints "The film says 28% against 4.7%" beside the Stage's 32% and the hub's 29%. Three numbers for one rule on one screen.
- Stage manifest bench.lab (145 ideas: 18, 93, 34) and chapters.js:504 (100, 86, 20, 26, 37) are second counts beside "one count" of 1,633. They are labelled.
- Loading the Stage front page in headless Chrome logged one failed request, /explorer/data/site.json (4.5 MB). The same address answers 200 by curl, and the page rendered. Probably cancelled by the page itself; worth one look.
- Rule 4, Veteli pair: the tender 154183 has a parent notice 154178 published 40 minutes earlier on the same day. No change to the date.
- The source pages of ANAC, Hilma and TED need JavaScript. With a browser all opened and showed the notice. With curl they are empty shells; I read their public APIs and PDFs instead.

## Read as the judge (hub text and the first 300 lines of the report)

### Five questions a procurement sales person will ask and the text does not answer

1. How many leads is this for me? The rules give rates (19%, 35%, 37%). How many new signals per week in my country and product group, and how many are false alarms? Your own Explorer says rule 1 saw 587 of 20,113 tenders coming and rule 2 saw 138 of 16,905, and none of Viran's 51. Why start with these?
2. Does the signal tell me what will be bought and for how much, or only that this buyer will tender something? What can a sales person do on day one with a project code or a list entry?
3. Who picked the 15 pairs, and are they typical? WRITEUP.md:35 says they are "the cases the Explorer shows first". What decides which cases the Explorer shows first, and how many were looked at before these?
4. How do you know what Viran reads today? Rule 4 starts from a tender on Hilma, and Viran reads Hilma.
5. How fresh is each source, and who reads it? If the Italian register shows a code 8 days late and the Polish ministry posts a PDF a few times a year, how often must someone look, and what does that cost?

One more, if there is room: the hub says 58,518 of 68,486 pairs passed the hardest check, and two sentences later 813 of 1,526 passed the document check. Which of the two is the number to trust?

### Sentences I did not understand on first reading

- HUB.md:26, "Two baselines: the same buyers on random days, and similar buyers with no trace. Six fixed pass marks."
- HUB.md:33, "Traces stack: a fit-out tender follows 11% of buildings with one trace and 30% with five."
- HUB.md:34, "Measured outside the bench. 150 of the 267 pairs (56%) passed the document check." (68% two sentences earlier, 56% here: which one is the result?)
- HUB.md:44, "Of 1,526 put through the document check, 813 passed (code matches 86%, matches by reading 18%)."
- HUB.md:44, "So the proof is the five rules, three document-checked cases each, and a frozen test."
- HUB.md:45, "Seven of eight steps beat their comparison group."
- HUB.md:55, "it says too much at the top: of 100 rows marked 40 to 60%, 36 came".
- WRITEUP.md:54 and the lines above it: the chain 2,901, then 751, then 688, then 562 takes three readings.
- WRITEUP.md:167, "The document check tried 842 hits of the market consultation, and the third column has only 492. Both are right."

### Words used before they are explained

- Hub: "the bench", "pass marks", "rule variants", "proven / partial / dead", "document check", "prior notice", "fit-out", "option years", "sealed with a checksum", "Route A / Route B", "Maritime".
- Report, first 300 lines: fine. "Card", "Stage", "Explorer", "Wave 4", "knob" and "TED" are each explained at or before first use (WRITEUP.md:31, :42, :76).

## Privacy

No e-mail address in HUB.md, WRITEUP.md (whole file), the Stage data files (data.js, manifest.js, chapters.js, notes.html), the Explorer data (cases, site, world, wall, the five rule files), the forecast CSV or the proof table. The only names of people are inside names of organisations (hospitals named after doctors). The Explorer shows "[e-mail removed]" and "[phone removed]" where the source had them. The report's council pairs say "a councillor" and "the mayor". The 12 evidence pictures I looked at (among them both ends of 4 headline pairs) show no name and no signature; the Spanish rulings are shown with the appellant left out. In these files there is nothing to fix. The Explorer's saved texts are another matter: finding 6.

## Checked and fine

- **Pairs.** All 30 ends of the 15 headline pairs loaded (HTTP 200) with one request at a time. 13 of 15 hold on buyer, purchase and order of dates. 1 breaks (finding 1). 1 has the wrong tender date but the order holds (finding 4). Strictly "date printed on the signal page": 9 of 15; the 3 Italian dates are estimates and the 3 Polish dates are file dates (findings 5 and 10).
  - Rule 2, Madrid: ruling 369/2025 to TED 99700-2026 (new file number, 11 February 2026) and ruling 195/2026 to TED 509613-2026 (new file number, 23 July 2026). Both hold.
  - Rule 3: TED 139496-2026 (27 February 2026), 105076-2026 (13 February 2026), 393233-2025 (18 June 2025). None is a change notice. All hold.
  - Rule 4: Kuusamo, Hämeenlinna, Salo and Veteli hold exactly. Outokumpu holds (see finding 7). The Niuvanniemi design notice 106906 is a first publication.
  - Also opened: the three rule 5 tenders on TED (722501-2026, 578733-2025, 626089-2023; buyers and dates match) and the three toolbox pairs. All hold.
- **Figures.** About 60 headline figures agree across HUB.md, WRITEUP.md, the Stage manifest and the forecast CSV, among them 1,633 / 382 / 982 / 269, every figure of the five rules on the Stage rule table, the toolbox figures, 58,518 of 68,486, 2,577 / 1,897 / 1,526 / 813, 128 of 999, 2 of 2,109, 95,465 and 18.1%, 8,615 / 545 / 607 / 111 / 206 / 468, 485,798 and the bands 21, 36, 41, 75. 11 disagree (findings 2, 3, 4, 5, 8, 9, 11).
- **The known traps are gone from the text:** 0.9% and "39 times" for Poland, "came true 47%", the Tarnobrzeg pair, "12 hits", "three-minute film", Colombia 63% as a plan link, the 74% and 101 days prequalification figure, "six rules" (one code comment left, finding 13). The CSV has only the bands 21, 36, 41 and 75.
- **Links.** All 10 addresses in HUB.md answer 200 from outside. Both films answer 206 to a byte-range request. Broken: 0.
- **Explorer deep links.** 6 opened in headless Chrome: 5 show both document pictures, the sixth (a prior notice pair) shows both documents as text. No failed requests, no page errors.
- **Local and live.** manifest.js, chapters.js, explorer site.json, the forecast CSV and the proof table are byte for byte the same on the live site as in the repo.

## Not checked

- deck.pdf: it has no text layer, so I could not compare its numbers. deck/NOTES.md has only one old figure (line 162, finding 2). The deck was rebuilt at 02:05 UTC, after my link check.
- The two films: not watched. The council videos of rule 5: the pages answer, I did not listen at the stated minutes.
- Pictures and sound clips: I looked at 12 evidence pictures of several thousand. The site has a list of blanked boxes (explorer/redactions.json), which I did not audit. Sound clips not heard.
- How many of the 96 bench hits of rule 2 are change notices; I saw only the 30 saved ones.
- What Viran reads today (finding 7).
- The live /report/ page differs by a few bytes from the local build of 02:01 UTC; the sentences I probed are the same in both. None of the fixes above is live yet.
