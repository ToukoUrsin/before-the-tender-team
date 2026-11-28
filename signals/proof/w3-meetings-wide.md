# Listen, wider: tenders announced aloud in public meetings (w3-meetings-wide)

Status: 2026-11-28 18:27 UTC. Work in progress until 01:00 UTC; this file is regenerated after every batch. Pairs: w3-meetings-wide-pairs.csv (253 rows).

## The trace
Councils, boards and committees stream their meetings. In those recordings officials and members say that a purchase is coming: "the tender goes out this autumn", "we will re-tender the contract next year", or the chair reads a decision to launch a procurement. The speech-recognition captions of the recordings make those sentences searchable. A later tender notice of the same buyer for the same thing closes the pair.

## Where it is public
- YouTube streams of the body, with YouTube's automatic captions (Finland, Sweden, part of Norway and Denmark, United Kingdom, Ireland, United States).
- Dansk Kommune-TV (https://<body>.kommune-tv.dk): Danish municipalities and regions, captions as open subtitle files.
- kommunetv.no: Norwegian municipalities and counties, captions as open subtitle files.
- Public-i webcasts (https://<body>.public-i.tv): UK and Irish councils, subtitle file per webcast.
- Granicus council video with closed captions (United States); kommunetv.se (Sweden).
- Recordings without captions, transcribed here (Estonia: Tartu city council on YouTube).
- Tender end: TED (EU and EEA), Hilma (Finland, also below the EU threshold), the Estonian procurement register open data, Find a Tender and Contracts Finder (UK), buyer bid portals (US).

## How a statement is joined to a tender
1. Captions are cut into windows around procurement words (per language) and a model labels each window: announced, approval (the meeting decides to launch), proposal, ongoing, past, none.
2. For every "announced" or "approval" statement a second model sees all notices of the same buyer from one year before to 800 days after, without dates, and picks the notice for the same object. The same statement is also tested against another buyer of the same country (placebo).
3. A person-level check then reads the caption text at the timestamp and the tender record. A pair is kept only if the tender was published after the meeting, by the same buyer (or its purchasing body), for the same object.
4. The join rule is one sentence: same buyer and same object, tender published after the statement.
5. For each pair the written minutes of that meeting were looked up to see whether the statement is also there.

## The numbers (2026-11-28 18:27 UTC)
- New verified pairs: **253** (target was 50), in 8 countries.
- How early: median **100 days** from the spoken sentence to the tender notice (quartiles 23 and 177; shortest 1, longest 696).
- Lead distribution: 1-30 d: 75, 31-90 d: 48, 91-180 d: 70, 181-365 d: 39, over 365 d: 21.
- How often right, three measures:
  - Statements the lanes checked by hand: 318 of 473 were followed by the tender = **67 %** (155 misses; 51 more were too recent to judge and 119 could not be checked against any tender source). This figure is biased upward: the lanes read the promising statements first.
  - Fixed random sample, no selection (70 statements labelled announced, drawn with a fixed seed): 32 followed by the tender, 15 not = **68 %**; 12 were not a real announcement and 11 could not be checked. Median lead of the hits 138 days. In 24 of the 32 hits the spoken sentence was the first public trace (= **51 %** of the judged statements); in 8 a written notice of the same purchase was already public.
  - Fully automatic, no reading: of 2897 statements the model labelled announced or approval, 601 (21 %) got a later notice of the same buyer for the same object in the tender data we hold. This is a floor: purchases below the EU threshold and on local portals are mostly outside that data.
- Baseline: the same 2897 statements tested against a wrong buyer of the same country matched a later notice 22 times (**0.8 %**).
- Only said aloud: the minutes were found and read for 192 pairs. In 26 of them the sentence is not in the minutes and in 9 only partly; in 86 it is in the minutes and in 71 in the agenda papers. Minutes not found for 52, not checked yet for 9.
- Kind of statement: meeting decides to launch the tender 134, remark in debate 45, officer presentation or update 41, answer to a question 33. Medical devices or instruments among the pairs: 2.
- Independent audit (a second agent re-read the caption and the tender record of each pair): 160 confirmed, 21 kept but flagged weak in the note column, 26 rejected and removed, 72 not yet audited. Of the removed pairs 24 were true statement-then-tender cases in which a written notice of the same purchase (market dialogue, pipeline or prior information notice, or an earlier tender round) was already public before the meeting, so the spoken sentence was not the first public trace; they are listed with the reason in w3-meetings-wide/excluded_pairs.csv.

| Country | Pairs | Median lead, days |
|---|---|---|
| United Kingdom | 65 | 114 |
| Denmark | 49 | 63 |
| Norway | 36 | 92 |
| United States | 36 | 98 |
| Estonia | 21 | 64 |
| Sweden | 20 | 28 |
| Finland | 14 | 180 |
| Ireland | 12 | 143 |

Median lead by written record: in the agenda papers: 76 days (n=71); in the minutes: 92 days (n=86); only said aloud (not in the minutes): 130 days (n=26); minutes not found: 126 days (n=52); not checked yet: 49 days (n=9); partly in the minutes: 54 days (n=9).

Median lead by kind of statement: meeting decides to launch the tender: 78 days (n=134); answer to a question: 76 days (n=33); officer presentation or update: 140 days (n=41); remark in debate: 100 days (n=45).

![Lead times, written record and one case](/bulk2/runs/prompthack-viran/work/w3-meetings-wide/img/meetings-wide.png)

## Three worked examples

1. **Kymenlaakson hyvinvointialue: Purchased doctor services (dynamic supplier register)** (230 days).
   - Said on 2026-03-03 (County council 3.3.2026): "the tender for the purchased-doctor contract is in preparation and is coming to the committee [within six months] (councillor citing the answer to a motion)" https://www.youtube.com/watch?v=OUBPUcpWBMg&t=13889s
   - Tender on 2026-10-19: 722501-2026 https://ted.europa.eu/en/notice/-/detail/722501-2026
   - Written record: partly in minutes: the motion text in the minutes says the rental-doctor contracts from 2020 must be replaced as procurement rules require; that a tender is in preparation and when it comes is only spoken (https://julkaisut.kymenhva.fi:8443/ktwebscr/fileshow?doctype=3&docid=490236).
   - Note: Two more speakers in the same debate say the same (t=14341, t=14606). The buyer's own press release about preparing this procurement came on 2026-08-25, 175 days after the meeting (https://www.sttinfo.fi/tiedote/72257005/hyvinvointialue-valmistelee-laakaripalveluille-uuden-dynaamisen-hankintajarjestelman-kaynnistamista). The buyer already ran an older purchasing system for rental doctors (change notice 464196-2025 on

2. **City of Wichita (KS): Construction of the new fire station at Pawnee and Maize (Fire Station #23)** (428 days).
   - Said on 2025-04-08 (City of Wichita, City Council (20250408) (Granicus clip 4603, closed captions)): "Looking ahead to some timelines: pending your approval today, we would look to bid for construction of the fire station at Pawnee and Maize in late 2025." https://wichitaks.granicus.com/player/clip/4603?view_id=2&entrytime=8236
   - Tender on 2026-06-10: 260158 https://wichita.bonfirehub.com/opportunities/239401
   - Written record: not in minutes (https://wichitaks.granicus.com/MinutesViewer.php?view_id=2&clip_id=4603&doc_id=ef56871e-171b-11f0-955d-005056a89546).
   - Note: Staff presentation of the design contract (an approval item; the construction bid is a later step). Stated timing was late 2025; the bid was posted about six months after that. Station/site link checked at https://www.kmuw.org/community/2026-08-20/wichita-breaks-ground-on-first-fire-station-in-17-years

3. **Solrød Kommune: Statutory audit services for the municipality** (190 days).
   - Said on 2025-02-26 (Solrød Kommune, Byrådet, 26 February 2025 (item 49 "Meddelelser", the mayor's announcements)): "The conclusion from the supervisory authority is that they will accept that we have made this extension of our audit, among other things with reference to the fact that we have decided that there will be a new tender of the municipality's audit services." https://solrod.kommune-tv.dk/watch/9736?t=1h21m56s
   - Tender on 2025-09-04: TED 578733-2025 https://ted.europa.eu/en/notice/-/detail/578733-2025
   - Written record: not in minutes (https://dagsordener.solrod.dk/vis?id=c6beaeb1-fff7-475f-9d5b-7450178de7e5).
   - Note: Verbal announcement, the strong kind: the minutes of item 49 say only "Meddelelser til orientering: Se bilag. Taget til efterretning" with two attachments (the attachments, one of them the authority's letter, were not opened). Only said aloud: that there had been "a mess" around the audit and its extension, and that a new tender is decided. The notice came 190 days later. Captions: kommune-tv.dk speech-to-text. Meeti

## The pairs that were only said aloud (35)
The minutes of these meetings were read and do not carry the sentence (or carry only part of it). Longest lead first.

| Buyer | What | Said | Tender | Lead, days | Stream | Tender notice |
|---|---|---|---|---|---|---|
| Länsi-Uudenmaan hyvinvointialue | Transport services for older and disabled people | 2023-02-14 | 2024-11-14 | 639 | https://www.youtube.com/watch?v=DAVoxHaTWlQ&t=3226s | https://ted.europa.eu/en/notice/-/detail/694136-2024 |
| Orkland kommune | Winter maintenance (snow clearing and gritting) of the municipal road  | 2024-12-17 | 2026-05-04 | 503 | https://orkland.kommunetv.no/archive/207?caseId=5081 | https://ted.europa.eu/en/notice/-/detail/302181-2026 |
| Akaan kaupunki | New 8-group daycare centre in Toijala, design-and-build contract | 2024-11-13 | 2026-03-30 | 502 | https://www.youtube.com/watch?v=4PGmJKWWPDA&t=14758s | https://ted.europa.eu/en/notice/-/detail/214794-2026 |
| Länsi-Uudenmaan hyvinvointialue | Day and work activity services for disabled people | 2023-09-26 | 2025-01-30 | 492 | https://www.youtube.com/watch?v=2VDF7FWtiDw&t=3403s | https://ted.europa.eu/en/notice/-/detail/66282-2025 |
| City of Wichita (KS) | Construction of the new fire station at Pawnee and Maize (Fire Station | 2025-04-08 | 2026-06-10 | 428 | https://wichitaks.granicus.com/player/clip/4603?view_id=2&entrytime=8236 | https://wichita.bonfirehub.com/opportunities/239401 |
| Rhondda Cynon Taf County Borough Council | Care and support service at the new Bronllwyn residential care home fo | 2025-07-07 | 2026-07-14 | 372 | https://rctcbc.public-i.tv/core/portal/webcast_interactive/997334/start_time/870000 | https://www.find-tender.service.gov.uk/Notice/066220-2026 |
| Kymenlaakson hyvinvointialue | Purchased doctor services (dynamic supplier register) | 2026-03-03 | 2026-10-19 | 230 | https://www.youtube.com/watch?v=OUBPUcpWBMg&t=13889s | https://ted.europa.eu/en/notice/-/detail/722501-2026 |
| Solrød Kommune | Statutory audit services for the municipality | 2025-02-26 | 2025-09-04 | 190 | https://solrod.kommune-tv.dk/watch/9736?t=1h21m56s | https://ted.europa.eu/en/notice/-/detail/578733-2025 |
| Länsi-Uudenmaan hyvinvointialue | Unified client and patient information system | 2023-09-26 | 2024-03-28 | 184 | https://www.youtube.com/watch?v=2VDF7FWtiDw&t=1186s | https://ted.europa.eu/en/notice/-/detail/185920-2024 |
| Pirkanmaan hyvinvointialue | Housing services for disabled people | 2024-02-12 | 2024-08-07 | 177 | https://www.youtube.com/watch?v=zGdTSuPbjaw&t=482s | https://ted.europa.eu/en/notice/-/detail/475270-2024 |
| Pirkanmaan hyvinvointialue | Rehabilitative day activity for older people | 2025-04-29 | 2025-10-07 | 161 | https://www.youtube.com/watch?v=dON36DW-6rM&t=9636s | https://ted.europa.eu/en/notice/-/detail/655677-2025 |
| Gran kommune | User-controlled personal assistance (BPA): new service concession | 2026-06-04 | 2026-11-02 | 151 | https://gran.kommunetv.no/archive/445?caseId=12423 | https://ted.europa.eu/en/notice/-/detail/756815-2026 |
| Akaan kaupunki | Electricity supply | 2024-11-13 | 2025-04-03 | 141 | https://www.youtube.com/watch?v=4PGmJKWWPDA&t=22591s | https://ted.europa.eu/en/notice/-/detail/216548-2025 |
| Rogaland fylkeskommune | New framework agreement for food and beverages | 2025-12-09 | 2026-04-28 | 140 | https://rogfk.kommunetv.no/archive/197?caseId=10748 | https://ted.europa.eu/en/notice/-/detail/290703-2026 |
| City of Bend (OR) | Butler Market Road / Boyd Acres Road intersection, built with Butler M | 2026-05-13 | 2026-09-30 | 140 | https://bend.granicus.com/player/clip/878?view_id=9&entrytime=2050 | https://bendoregon.bonfirehub.com/opportunities/252243 |
| Gran kommune | Barrier laundry services (outsourcing of the municipal laundry service | 2025-10-23 | 2026-03-04 | 132 | https://gran.kommunetv.no/archive/423?caseId=11607 | https://ted.europa.eu/en/notice/-/detail/151274-2026 |
| Rhondda Cynon Taf County Borough Council | Development partner (registered social landlord) for supported living  | 2025-07-07 | 2025-11-13 | 129 | https://rctcbc.public-i.tv/core/portal/webcast_interactive/997334/start_time/905000 | https://www.find-tender.service.gov.uk/Notice/073737-2025 |
| Lier kommune | Performance audit (forvaltningsrevisjon) and ownership control service | 2025-02-11 | 2025-06-17 | 126 | https://lier.kommunetv.no/archive/149?caseId=4732 | https://ted.europa.eu/en/notice/-/detail/389275-2025 |
| Gran kommune | Construction of the town-centre square and park (Gran sentrum - torg o | 2026-09-02 | 2026-11-27 | 86 | https://gran.kommunetv.no/archive/450?caseId=12641 | https://www.doffin.no/notices/2026-118436 |
| City of Bend (OR) | Parking management and enforcement services | 2025-09-10 | 2025-11-17 | 68 | https://bend.granicus.com/player/clip/845?view_id=9&entrytime=4190 | https://bendoregon.bonfirehub.com/opportunities/210419 |
| Dun Laoghaire-Rathdown County Council | Construction of The Metals Green public park, Harbour Road, Dun Laogha | 2026-03-09 | 2026-05-11 | 63 | https://dlrcoco.public-i.tv/core/portal/webcast_interactive/1076710/start_time/8636000 | https://ted.europa.eu/en/notice/-/detail/319631-2026 |
| Southend-on-Sea City Council | Play area design and refurbishment at Belfairs Park (parks programme,  | 2026-06-18 | 2026-08-11 | 54 | https://southend.public-i.tv/core/portal/webcast_interactive/1095645/start_time/2454000 | https://www.find-tender.service.gov.uk/Notice/076082-2026 |
| Gran kommune | Jaren school: technical upgrade after the new school structure (contra | 2025-08-28 | 2025-10-11 | 44 | https://gran.kommunetv.no/archive/417?caseId=11340 | https://www.doffin.no/notices/2025-114608 |
| Lahden kaupunki | Audit of the city, its subsidiaries and foundations | 2023-09-04 | 2023-10-16 | 42 | https://www.youtube.com/watch?v=xMc9MJ73vt4&t=921s | https://ted.europa.eu/en/notice/-/detail/626089-2023 |
| City of Bend (OR) | Airport air traffic control tower: procurement and installation of com | 2024-05-15 | 2024-06-26 | 42 | https://bend.granicus.com/player/clip/802?view_id=9&entrytime=9216 | https://bendoregon.bonfirehub.com/opportunities/142316 |
| City of Wichita (KS) | Golf course irrigation system replacement (Auburn Hills and Tex Consol | 2026-03-03 | 2026-04-03 | 31 | https://wichitaks.granicus.com/player/clip/4759?view_id=2&entrytime=8650 | https://wichita.bonfirehub.com/opportunities/226736 |
| Vordingborg Kommune | Design team services (totalrådgivning) for the joint coastal and flood | 2026-10-07 | 2026-11-03 | 27 | https://vordingborg.kommune-tv.dk/watch/11880?t=1h14m21s | https://ted.europa.eu/en/notice/-/detail/763819-2026 |
| Espoon kaupunki | Cleaning services, Leppävaara and Tapiola areas | 2026-06-08 | 2026-06-26 | 18 | https://www.youtube.com/watch?v=-b_39soqd4U&t=3454s | https://ted.europa.eu/en/notice/-/detail/439118-2026 |
| City of Bend (OR) | Commercial market analysis (restaurant, retail, neighbourhood commerci | 2026-01-14 | 2026-01-29 | 15 | https://bend.granicus.com/player/clip/861?view_id=9&entrytime=2230 | https://bendoregon.bonfirehub.com/opportunities/219039 |
| City of Bend (OR) | Real estate broker services (city's agent of record) | 2024-09-18 | 2024-10-02 | 14 | https://bend.granicus.com/player/clip/816?view_id=9&entrytime=7866 | https://bendoregon.bonfirehub.com/opportunities/154175 |
| Herefordshire Council | Replacement lift at Hereford Town Hall | 2026-04-30 | 2026-05-13 | 13 | https://www.youtube.com/watch?v=V_u4gV5IFDQ&t=426s | https://www.find-tender.service.gov.uk/Notice/044055-2026 |
| Randaberg kommune | New Randaberg stadium: two artificial-grass pitches and a clubhouse/gr | 2026-05-07 | 2026-05-20 | 13 | https://randaberg.kommunetv.no/archive/749?caseId=11980 | https://ted.europa.eu/en/notice/-/detail/344556-2026 |
| Alver kommune (notice published by an insurance broker acting for the municipality) | public occupational pension scheme for the municipality's employees: c | 2026-05-21 | 2026-06-01 | 11 | https://alver.kommunetv.no/archive/409?caseId=14205 | https://ted.europa.eu/en/notice/-/detail/371186-2026 |
| Sefton Metropolitan Borough Council | Domestic abuse refuge service | 2026-01-20 | 2026-01-26 | 6 | https://sefton.public-i.tv/core/portal/webcast_interactive/1056353/start_time/2636000 | https://www.find-tender.service.gov.uk/Notice/006534-2026 |
| Kent County Council | Open framework for older persons residential and nursing care | 2025-12-18 | 2025-12-19 | 1 | https://kent.public-i.tv/core/portal/webcast_interactive/1038292/start_time/2118000 | https://www.find-tender.service.gov.uk/Notice/084735-2025 |

## What it covers so far
- Recordings read (bodies with at least one caption file / caption files): United Kingdom 95 / 5430; Denmark 74 / 1482; Norway 67 / 957; Finland 84 / 865; Sweden 52 / 777; United States 22 / 185; Ireland 3 / 159; Estonia 1 / 20.
- Finland: the wellbeing counties and the large cities that stream on YouTube, plus smaller municipalities found there; Hilma is the tender source, so purchases below the EU threshold can be paired too. Helsinki's council recordings sit on the city's own channel without captions and were not read.
- Denmark: municipalities and regions on Dansk Kommune-TV. Norway: municipalities and counties on kommunetv.no. Sweden: municipalities and regions on YouTube and kommunetv.se.
- United Kingdom and Ireland: Public-i webcasts and YouTube channels. United States: city councils and county commissions with closed captions (Granicus, YouTube) and a public bid portal.
- Estonia: Tartu city council. The recordings have no usable captions, so the audio was transcribed here (open speech model, about 6 times faster than real time on a rented CPU machine). The tender end is TED plus the open data of the Estonian procurement register, which also holds notices below the EU threshold.

## Watch list: said aloud, no tender yet
The same method run forward. From meetings held since July 2026 we kept every statement that names a purchase the body itself will tender and for which no tender notice exists on 2026-11-28: **133 statements** (United Kingdom 78, Denmark 20, Finland 13, Ireland 11, Norway 9, Sweden 2). For **88** of them no written procurement notice of any kind was found (no planning notice, no market dialogue, no pipeline entry), so the recording is the only public trace. 71 rows carry a tender window stated by the speaker. 630 candidate statements were read to get there; 510 were dropped (repeats, vague, call-offs from frameworks, tender already running, another body buys).
- Examples, all without any written notice so far: Kongsvinger kommune, design-and-build contract for a new nursing home, said 2026-09-09, tender January-February 2027. Västerås stad, 60 more care home places, said 2026-11-26, procurement early 2027. London Borough of Richmond upon Thames, provider for the library service, said 2026-11-18, launch April 2027. Knowsley Council, adult day services framework, said 2026-11-17, before April 2027. Vaasan kaupunki, asset management services, said 2026-11-09, "right at the beginning of next year".
- The list already moves: 10 statements from these meetings got their tender notice while the list was being built and are pairs in the CSV, and in 5 rows the first written notice came after the meeting (Lewisham housing repairs: market engagement notice on 2026-11-27, 86 days after the statement).
- File: w3-meetings-wide-watchlist.csv (one row per statement: buyer, object, date, timestamped link, quote, stated timing, expected window, written notice so far, sources checked). How to re-check it: w3-meetings-wide/watch-notes.md.

## Estonia: the spoken trace has a written twin
In Tartu every procurement that binds the city beyond the budget year needs the council's permission ("Loa andmine ... riigihanke korraldamiseks"). The sitting debates it aloud, and the draft decision is published on the council's document site before the sitting. So in Estonia the written draft is the earlier trace and the recording adds the detail (estimated cost, number of units, start date, award criteria). All Estonian pairs in the CSV are of this kind: each was read in our own transcript, and the register shows no earlier notice of the same purchase.

## Estonia: a census of one council, 2018-2026
The Tartu council site lists every agenda item of every sitting with a link into the recording at the second the item starts. We took every item whose title gives permission to run a procurement (159 items in 108 sittings) and joined each to the notices of the city and its institutions in the national procurement register. A model compared the titles and never saw the dates.
- 156 items come before the tender (3 are permissions to sign a contract after it).
- 96 of the 156 (62 %) were followed by the tender notice within a year. 8 more were followed later than a year, 41 had no notice we could find, and 11 had a matching notice already out in the 120 days before the sitting (yearly services and permissions that cover several tenders; counted as not followed).
- Lead from the sitting to the notice (the 96): median 40 days, middle half 18 to 123 days, shortest 1, longest 237.
- Baseline: the same items against the notices of another city (Pärnu) matched 18 of 156 (11.5 %).
- The draft reaches a council committee a median 8 days before the sitting (5 to 43 days; 138 items), so the written draft is public about a week before the words are spoken.
- Limits: the register's open data misses some notices that are on TED (the 2025 lifeguard tender is a hand-checked pair but "no notice" in the census), so 62 % is a floor. A yearly service can match next year's notice, which raises both the share and the baseline. The census rows are model-joined; only the Estonian pairs in the CSV are hand-checked.
- Not explored: the city also publishes a yearly procurement plan on the same site (the page "hankeplaan"), a written planning trace that may lead the council item.
- Files: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/ee/census.tsv (one row per item with the stream link, the draft link and the matched notice), census_stats.json, agenda_items.tsv; scripts ee_agenda.py, ee_census.py, ee_census_stats.py.

## Denmark: a census of agenda titles
Dansk Kommune-TV cuts every recording into chapters, one per agenda item, each with its title and start second. We took every chapter title with the word "udbud" (tender) in the 1,477 recordings we hold from 69 municipalities and regions (2024-2026): 350 items. A model sorted them: 135 are the body launching a procurement of its own, 141 are land or property sales, 23 policy, 18 results, 33 other. Each of the 135 was joined to the TED tender notices of the same buyer by a model that never saw the dates.
- 111 of the 135 are old enough to judge (meeting before June 2026). 52 of the 111 (47 %) were followed by the tender notice within a year; 3 more later; 47 had no notice on TED; 9 had the notice already out in the 120 days before the meeting (mostly award decisions).
- Lead from the meeting to the notice (the 52): median 44 days, middle half 12 to 105 days, shortest 2, longest 337.
- Baseline: the same items against the notices of another Danish buyer matched 9 of 135 (6.7 %).
- Cross-check: 24 of the 52 are tenders that are also hand-checked pairs in the CSV, found independently through the captions; 1 more was removed by the audit.
- Closed items: 33 of the 135 are closed-door items. Nothing is said in public, but the title is on the public agenda ("Lukket: Udbud af vagtydelser"). 11 of the 25 old enough to judge were followed by the tender notice within a year (for example Herlev, closed item on guard services on 2025-06-11, tender 423652-2025 on 2025-07-01).
- Limits: TED only, so tenders below the EU threshold are missing and 47 % is a floor. The joins are by model: reading the 52 by title, 4 look loose (same sector, not clearly the same purchase). These rows are not in the pairs CSV; the Danish pairs there are spoken sentences checked by hand.
- Files: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/dk_census/census.tsv (one row per item with the recording link at the item's start and the matched notice), census_stats.json; scripts dk_census.py, dk_census_stats.py.

![The two agenda-item censuses](/bulk2/runs/prompthack-viran/work/w3-meetings-wide/img/census.png)

## What failed (measured)
- YouTube captions at scale: after about 1,900 captions in one hour YouTube put a bot check on our home connection; data-centre machines were blocked after a few dozen requests each (234 captions against 4,935 blocked requests). Captions now come in at a slow, steady pace, so the YouTube countries are a sample, not a census.
- Estonian captions: DEAD (Tartu recordings have no automatic captions, or the Estonian speech is captioned as Finnish). Solved by own transcription; Tallinn's sittings are in the city's own system and were not read.
- Public caption mirrors (Invidious, Piped) and YouTube's transcript endpoint: no captions returned.
- US school boards: DEAD in this run (no board with both captions and a readable bid portal was paired).
- Tender sources we could not read by machine: Doffin national notices (Norway), udbud.dk (Denmark), Irish eTenders below the threshold, several US bid portals. Statements that would need them are counted as "could not be checked", not as misses.
- Minutes sites behind a bot wall (moderngov.co.uk and some others): the written record of those UK pairs is "minutes not found".
- 17 Public-i sites have webcasts without subtitle files.
- A market consultation or a planning notice alone is not counted as a tender: such cases are in the ledger as misses.

## Files
- Pairs: w3-meetings-wide-pairs.csv (same columns as submission/proof_table.csv). The note column carries the quote, the written-record status with the minutes link, and the join.
- Pairs removed by the audit, with the reason: w3-meetings-wide/excluded_pairs.csv.
- Fixed random sample: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/pairs/sample_draw.csv, sample_result.csv, sample_result_fi.csv; notes in w3-meetings-wide/sample-notes.md.
- Scripts and lane notes: w3-meetings-wide/ (TOOLS.md describes the pipeline; nordic-notes.md, ukie-notes.md, us-notes.md, audit-notes.md).
- Working data and pictures: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/ (pairs/ holds the per-lane pairs and the statement ledgers with every hit and miss).
