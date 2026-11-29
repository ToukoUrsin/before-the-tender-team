# Listen, wider: tenders announced aloud in public meetings (w3-meetings-wide)

Status: 2026-11-28 20:56 UTC. Final state of this run. Pairs: w3-meetings-wide-pairs.csv (267 rows).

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
3. A hand check then reads the caption text at the timestamp and the tender record. A pair is kept only if the tender was published after the meeting, by the same buyer (or its purchasing body), for the same object.
4. The join rule is one sentence: same buyer and same object, tender published after the statement.
5. For each pair the written minutes of that meeting were looked up to see whether the statement is also there.

## The numbers (2026-11-28 20:56 UTC)
- New verified pairs: **267** (target was 50), in 8 countries.
- How early: median **83 days** from the spoken sentence to the tender notice (quartiles 22 and 176; shortest 2, longest 696).
- Lead distribution: 1-30 d: 81, 31-90 d: 56, 91-180 d: 67, 181-365 d: 40, over 365 d: 23.
- How often right, three measures:
  - Statements the lanes checked by hand: 398 of 542 were followed by the tender = **73 %** (144 misses; 55 more were too recent to judge and 121 could not be checked against any tender source). This figure is biased upward: the lanes read the promising statements first.
  - Fixed random sample, no selection (70 statements labelled announced, drawn with a fixed seed): 32 followed by the tender, 15 not = **68 %**; 12 were not a real announcement and 11 could not be checked. Median lead of the hits 138 days. In 24 of the 32 hits the spoken sentence was the first public trace (= **51 %** of the judged statements); in 8 a written notice of the same purchase was already public.
  - Fully automatic, no reading: of 2916 statements the model labelled announced or approval, 602 (21 %) got a later notice of the same buyer for the same object in the tender data we hold. This is a floor: purchases below the EU threshold and on local portals are mostly outside that data.
- Baseline: the same 2916 statements tested against a wrong buyer of the same country matched a later notice 22 times (**0.8 %**).
- Only said aloud: the minutes were found and read for 256 pairs. In 26 of them the sentence is not in the minutes and in 18 only partly; in 103 it is in the minutes and in 109 in the agenda papers. Minutes not found for 11.
- Kind of statement: meeting decides to launch the tender 149, officer presentation or update 42, remark in debate 42, answer to a question 34. Medical devices or instruments among the pairs: 2.
- Independent audit (a second agent re-read the caption and the tender record of each pair; the last batches (45 United Kingdom pairs, 24 pairs from Denmark, Ireland, Estonia and Finland) were read by a model under the same rules; its United Kingdom rejections were checked against the notice index by script and 4 of its other verdicts were corrected by hand after reading the tender record): 229 confirmed, 38 kept but flagged weak in the note column, 41 rejected and removed, 0 not yet audited. Of the removed pairs 39 were true statement-then-tender cases in which a written notice of the same purchase (market dialogue, pipeline or prior information notice, or an earlier tender round) was already public before the meeting, so the spoken sentence was not the first public trace; they are listed with the reason in w3-meetings-wide/excluded_pairs.csv.

| Country | Pairs | Median lead, days |
|---|---|---|
| United Kingdom | 60 | 114 |
| Denmark | 58 | 58 |
| United States | 36 | 98 |
| Norway | 35 | 85 |
| Estonia | 30 | 35 |
| Sweden | 20 | 28 |
| Finland | 16 | 169 |
| Ireland | 12 | 143 |

Median lead by written record: in the agenda papers: 77 days (n=109); in the minutes: 80 days (n=103); only said aloud (not in the minutes): 136 days (n=26); partly in the minutes: 69 days (n=18); minutes not found: 150 days (n=11).

Median lead by kind of statement: meeting decides to launch the tender: 59 days (n=149); answer to a question: 103 days (n=34); officer presentation or update: 138 days (n=42); remark in debate: 129 days (n=42).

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

## The pairs that were only said aloud (44)
The minutes of these meetings were read and do not carry the sentence (or carry only part of it). Longest lead first.

| Buyer | What | Said | Tender | Lead, days | Stream | Tender notice |
|---|---|---|---|---|---|---|
| Länsi-Uudenmaan hyvinvointialue | Transport services for older and disabled people | 2023-02-14 | 2024-11-14 | 639 | https://www.youtube.com/watch?v=DAVoxHaTWlQ&t=3226s | https://ted.europa.eu/en/notice/-/detail/694136-2024 |
| Orkland kommune | Winter maintenance (snow clearing and gritting) of the municipal road  | 2024-12-17 | 2026-05-04 | 503 | https://orkland.kommunetv.no/archive/207?caseId=5081 | https://ted.europa.eu/en/notice/-/detail/302181-2026 |
| Akaan kaupunki | New 8-group daycare centre in Toijala, design-and-build contract | 2024-11-13 | 2026-03-30 | 502 | https://www.youtube.com/watch?v=4PGmJKWWPDA&t=14758s | https://ted.europa.eu/en/notice/-/detail/214794-2026 |
| Länsi-Uudenmaan hyvinvointialue | Day and work activity services for disabled people | 2023-09-26 | 2025-01-30 | 492 | https://www.youtube.com/watch?v=2VDF7FWtiDw&t=3403s | https://ted.europa.eu/en/notice/-/detail/66282-2025 |
| City of Wichita (KS) | Construction of the new fire station at Pawnee and Maize (Fire Station | 2025-04-08 | 2026-06-10 | 428 | https://wichitaks.granicus.com/player/clip/4603?view_id=2&entrytime=8236 | https://wichita.bonfirehub.com/opportunities/239401 |
| Hillsborough County (FL) | New drinking water plant (One Water programme), construction manager a | 2025-06-11 | 2026-07-10 | 394 | https://hillsboroughcounty.granicus.com/player/clip/1109?view_id=1&entrytime=2214 | https://hillsboroughcounty.bonfirehub.com/opportunities/235519 |
| Rhondda Cynon Taf County Borough Council | Care and support service at the new Bronllwyn residential care home fo | 2025-07-07 | 2026-07-14 | 372 | https://rctcbc.public-i.tv/core/portal/webcast_interactive/997334/start_time/870000 | https://www.find-tender.service.gov.uk/Notice/066220-2026 |
| Kymenlaakson hyvinvointialue | Purchased doctor services (dynamic supplier register) | 2026-03-03 | 2026-10-19 | 230 | https://www.youtube.com/watch?v=OUBPUcpWBMg&t=13889s | https://ted.europa.eu/en/notice/-/detail/722501-2026 |
| Oppdal kommune | "Inn på tunet" (the farm as a learning arena for children and young pe | 2025-06-26 | 2026-01-06 | 194 | https://oppdal.kommunetv.no/archive/38?caseId=1728 | https://www.doffin.no/notices/2026-100160 |
| Solrød Kommune | Statutory audit services for the municipality | 2025-02-26 | 2025-09-04 | 190 | https://solrod.kommune-tv.dk/watch/9736?t=1h21m56s | https://ted.europa.eu/en/notice/-/detail/578733-2025 |
| Länsi-Uudenmaan hyvinvointialue | Unified client and patient information system | 2023-09-26 | 2024-03-28 | 184 | https://www.youtube.com/watch?v=2VDF7FWtiDw&t=1186s | https://ted.europa.eu/en/notice/-/detail/185920-2024 |
| Pirkanmaan hyvinvointialue | Housing services for disabled people | 2024-02-12 | 2024-08-07 | 177 | https://www.youtube.com/watch?v=zGdTSuPbjaw&t=482s | https://ted.europa.eu/en/notice/-/detail/475270-2024 |
| Pirkanmaan hyvinvointialue | Rehabilitative day activity for older people | 2025-04-29 | 2025-10-07 | 161 | https://www.youtube.com/watch?v=dON36DW-6rM&t=9636s | https://ted.europa.eu/en/notice/-/detail/655677-2025 |
| Hamar kommune (jointly with Ringsaker kommune) | Digital water meters with software for all households | 2025-01-22 | 2025-06-24 | 153 | https://hamar.kommunetv.no/archive/183?caseId=4914 | https://ted.europa.eu/en/notice/-/detail/402573-2025 |
| Gran kommune | User-controlled personal assistance (BPA): new service concession | 2026-06-04 | 2026-11-02 | 151 | https://gran.kommunetv.no/archive/445?caseId=12423 | https://ted.europa.eu/en/notice/-/detail/756815-2026 |
| Akaan kaupunki | Electricity supply | 2024-11-13 | 2025-04-03 | 141 | https://www.youtube.com/watch?v=4PGmJKWWPDA&t=22591s | https://ted.europa.eu/en/notice/-/detail/216548-2025 |
| Rogaland fylkeskommune | New framework agreement for food and beverages | 2025-12-09 | 2026-04-28 | 140 | https://rogfk.kommunetv.no/archive/197?caseId=10748 | https://ted.europa.eu/en/notice/-/detail/290703-2026 |
| City of Bend (OR) | Butler Market Road / Boyd Acres Road intersection, built with Butler M | 2026-05-13 | 2026-09-30 | 140 | https://bend.granicus.com/player/clip/878?view_id=9&entrytime=2050 | https://bendoregon.bonfirehub.com/opportunities/252243 |
| Gran kommune | Barrier laundry services (outsourcing of the municipal laundry service | 2025-10-23 | 2026-03-04 | 132 | https://gran.kommunetv.no/archive/423?caseId=11607 | https://ted.europa.eu/en/notice/-/detail/151274-2026 |
| Dublin City Council | Property agent to let the additional office space at Camden Yard | 2026-05-11 | 2026-09-14 | 126 | https://dublincity.public-i.tv/core/portal/webcast_interactive/1086900/start_time/5184000 | https://ted.europa.eu/en/notice/-/detail/631475-2026 |
| Lier kommune | Performance audit (forvaltningsrevisjon) and ownership control service | 2025-02-11 | 2025-06-17 | 126 | https://lier.kommunetv.no/archive/149?caseId=4732 | https://ted.europa.eu/en/notice/-/detail/389275-2025 |
| Gran kommune | Construction of the town-centre square and park (Gran sentrum - torg o | 2026-09-02 | 2026-11-26 | 85 | https://gran.kommunetv.no/archive/450?caseId=12641 | https://www.doffin.no/notices/2026-118436 |
| Kempeleen kunta | New upper secondary school, design-and-build contract | 2025-12-08 | 2026-02-26 | 80 | https://www.youtube.com/watch?v=Cu_4SKHBwuk&t=1767s | https://ted.europa.eu/en/notice/-/detail/134638-2026 |
| Karlskrona kommun | Language training places (språkträningsplatser) run by external provid | 2023-12-21 | 2024-03-06 | 76 | https://karlskrona.kommunetv.se/archive/302?caseId=2234 | https://ted.europa.eu/en/notice/-/detail/136474-2024 |
| City of Bend (OR) | Parking management and enforcement services | 2025-09-10 | 2025-11-17 | 68 | https://bend.granicus.com/player/clip/845?view_id=9&entrytime=4190 | https://bendoregon.bonfirehub.com/opportunities/210419 |
| Dun Laoghaire-Rathdown County Council | Construction of The Metals Green public park, Harbour Road, Dun Laogha | 2026-03-09 | 2026-05-11 | 63 | https://dlrcoco.public-i.tv/core/portal/webcast_interactive/1076710/start_time/8636000 | https://ted.europa.eu/en/notice/-/detail/319631-2026 |
| Dublin City Council | 16 large truck-mounted road sweepers (single-party supply framework, d | 2026-07-29 | 2026-09-29 | 62 | https://dublincity.public-i.tv/core/portal/webcast_interactive/1106628/start_time/3467000 | https://ted.europa.eu/en/notice/-/detail/668934-2026 |
| Southend-on-Sea City Council | Play area design and refurbishment at Belfairs Park (parks programme,  | 2026-06-18 | 2026-08-11 | 54 | https://southend.public-i.tv/core/portal/webcast_interactive/1095645/start_time/2454000 | https://www.find-tender.service.gov.uk/Notice/076082-2026 |
| Hasvik kommune | Demolition of a municipal building at Aspelundveien 3A and a new build | 2024-05-14 | 2024-06-28 | 45 | https://hasvik.kommunetv.no/archive/16?caseId=622 | https://www.doffin.no/notices/2024-111801 |
| Gran kommune | Jaren school: technical upgrade after the new school structure (contra | 2025-08-28 | 2025-10-11 | 44 | https://gran.kommunetv.no/archive/417?caseId=11340 | https://www.doffin.no/notices/2025-114608 |
| Lahden kaupunki | Audit of the city, its subsidiaries and foundations | 2023-09-04 | 2023-10-16 | 42 | https://www.youtube.com/watch?v=xMc9MJ73vt4&t=921s | https://ted.europa.eu/en/notice/-/detail/626089-2023 |
| City of Bend (OR) | Airport air traffic control tower: procurement and installation of com | 2024-05-15 | 2024-06-26 | 42 | https://bend.granicus.com/player/clip/802?view_id=9&entrytime=9216 | https://bendoregon.bonfirehub.com/opportunities/142316 |
| City of Wichita (KS) | Golf course irrigation system replacement (Auburn Hills and Tex Consol | 2026-03-03 | 2026-04-03 | 31 | https://wichitaks.granicus.com/player/clip/4759?view_id=2&entrytime=8650 | https://wichita.bonfirehub.com/opportunities/226736 |
| Vordingborg Kommune | Design team services (totalrådgivning) for the joint coastal and flood | 2026-10-07 | 2026-11-03 | 27 | https://vordingborg.kommune-tv.dk/watch/11880?t=1h14m21s | https://ted.europa.eu/en/notice/-/detail/763819-2026 |
| Espoon kaupunki | Cleaning services, Leppävaara and Tapiola areas | 2026-06-08 | 2026-06-26 | 18 | https://www.youtube.com/watch?v=-b_39soqd4U&t=3454s | https://ted.europa.eu/en/notice/-/detail/439118-2026 |
| Mäntsälän kunta | Rented modular daycare building on the Anttila daycare site (five grou | 2026-06-08 | 2026-06-25 | 17 | https://www.youtube.com/watch?v=euZlNxG5jHE&t=7027s | https://www.hankintailmoitukset.fi/fi/public/procedure/34737/enotice/52505/ |
| Hjerteregionen (collaboration of Hammerfest, Hasvik and Måsøy municipalities; Hammerfest kommune is the contracting party) | Website for the Hjerteregionen collaboration (hjerteregionen.no) | 2025-05-14 | 2025-05-29 | 15 | https://hasvik.kommunetv.no/archive/23?caseId=925 | https://www.doffin.no/notices/2025-108442 |
| City of Bend (OR) | Commercial market analysis (restaurant, retail, neighbourhood commerci | 2026-01-14 | 2026-01-29 | 15 | https://bend.granicus.com/player/clip/861?view_id=9&entrytime=2230 | https://bendoregon.bonfirehub.com/opportunities/219039 |
| City of Bend (OR) | Real estate broker services (city's agent of record) | 2024-09-18 | 2024-10-02 | 14 | https://bend.granicus.com/player/clip/816?view_id=9&entrytime=7866 | https://bendoregon.bonfirehub.com/opportunities/154175 |
| Herefordshire Council | Replacement lift at Hereford Town Hall | 2026-04-30 | 2026-05-13 | 13 | https://www.youtube.com/watch?v=V_u4gV5IFDQ&t=426s | https://www.find-tender.service.gov.uk/Notice/044055-2026 |
| Randaberg kommune | New Randaberg stadium: two artificial-grass pitches and a clubhouse/gr | 2026-05-07 | 2026-05-20 | 13 | https://randaberg.kommunetv.no/archive/749?caseId=11980 | https://ted.europa.eu/en/notice/-/detail/344556-2026 |
| Hadsel kommune | Innlandet school: new modular school building (building contract and g | 2026-09-24 | 2026-10-06 | 12 | https://hadsel.kommunetv.no/archive/94 | https://www.doffin.no/notices/2026-115505 |
| Alver kommune (notice published by an insurance broker acting for the municipality) | public occupational pension scheme for the municipality's employees: c | 2026-05-21 | 2026-06-01 | 11 | https://alver.kommunetv.no/archive/409?caseId=14205 | https://ted.europa.eu/en/notice/-/detail/371186-2026 |
| Hillsborough County (FL) | County self-funded group health plan (employee healthcare services), r | 2024-09-04 | 2024-09-10 | 6 | https://hillsboroughcounty.granicus.com/player/clip/954?view_id=1&entrytime=7636 | https://hillsboroughcounty.bonfirehub.com/opportunities/153363 |

## What it covers so far
- Recordings read (bodies with at least one caption file / caption files): United Kingdom 95 / 5730; Denmark 74 / 1482; Finland 106 / 1006; Norway 67 / 974; Sweden 52 / 862; United States 22 / 231; Ireland 3 / 159; Estonia 1 / 20.
- Finland: the wellbeing counties and the large cities that stream on YouTube, plus smaller municipalities found there; Hilma is the tender source, so purchases below the EU threshold can be paired too. Helsinki's council recordings sit on the city's own channel without captions and were not read.
- Denmark: municipalities and regions on Dansk Kommune-TV. Norway: municipalities and counties on kommunetv.no. Sweden: municipalities and regions on YouTube and kommunetv.se.
- United Kingdom and Ireland: Public-i webcasts and YouTube channels. United States: city councils and county commissions with closed captions (Granicus, YouTube) and a public bid portal.
- Estonia: Tartu city council. The recordings have no usable captions, so the audio was transcribed here (open speech model, about 6 times faster than real time on a rented CPU machine). The tender end is TED plus the open data of the Estonian procurement register, which also holds notices below the EU threshold.

## Does the spoken timing hold?
Of the hand-checked statements that were followed by their tender, 94 gave a time for the launch ("this autumn", "early next year", "now"). 52 tenders (55 %) came inside the stated window, 39 came later (median 66 days after the window closed) and 3 earlier. A model turned the spoken words into a date window; the comparison with the tender date is arithmetic. 136 more statements gave a time for something else (contract start, contract period, completion). Rows: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/pairs/timing_check.csv.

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
- Hand check of the model join (fixed random draw, seed 20261128): of 25 "followed" rows 24 were the right notice and 1 was the sibling notice of the right one (left and right river bank; the right notice also exists, 81 days after the sitting). Of 15 "no notice" rows none had a tender we missed. Reading our own transcripts turned up one more wrong join: the 2026-03-19 item "a procurement in the waste field" was joined to the waste stations tender, but what the presenter describes aloud is cleaning around the waste collection points, tendered 166 days later (a pair in the CSV).
- Limits: the register's open data misses some notices that are on TED (the 2025 lifeguard tender is a hand-checked pair but "no notice" in the census), so 62 % is a floor. A yearly service can match next year's notice, which raises both the share and the baseline. The census rows are model-joined; only the Estonian pairs in the CSV are hand-checked. The register index holds almost no prior information notices, so an earlier written notice cannot be fully ruled out there.
- Not explored: the city also publishes a yearly procurement plan on the same site (the page "hankeplaan"), a written planning trace that may lead the council item.
- Files: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/ee/census.tsv (one row per item with the stream link, the draft link and the matched notice), census_stats.json, agenda_items.tsv; scripts ee_agenda.py, ee_census.py, ee_census_stats.py.

## Denmark: a census of agenda titles
Dansk Kommune-TV cuts every recording into chapters, one per agenda item, each with its title and start second. We took every chapter title with the word "udbud" (tender) in the 1,477 recordings we hold from 69 municipalities and regions (2024-2026): 350 items. A model sorted them: 135 are the body launching a procurement of its own, 141 are land or property sales, 23 policy, 18 results, 33 other. Each of the 135 was joined to the TED tender notices of the same buyer by a model that never saw the dates.
- 111 of the 135 are old enough to judge (meeting before June 2026). 52 of the 111 (47 %) were followed by the tender notice within a year; 3 more later; 47 had no notice on TED; 9 had the notice already out in the 120 days before the meeting (mostly award decisions).
- Lead from the meeting to the notice (the 52): median 44 days, middle half 12 to 105 days, shortest 2, longest 337.
- Baseline: the same items against the notices of another Danish buyer matched 9 of 135 (6.7 %).
- Cross-check: 24 of the 52 are tenders that were already hand-checked pairs in the CSV, found independently through the captions; 1 more had been removed by the audit.
- Closed items: 33 of the 135 are closed-door items. Nothing is said in public, but the title is on the public agenda ("Lukket: Udbud af vagtydelser"). 11 of the 25 old enough to judge were followed by the tender notice within a year (for example Herlev, closed item on guard services on 2025-06-11, tender 423652-2025 on 2025-07-01).
- Hand check of the model join (fixed random draw, seed 20261128): of 25 "followed" rows 24 were the right notice and 1 was wrong; in 2 of the 24 a written notice had come before the meeting (a cancelled first round, a prior information notice). Of 15 "no notice" rows 3 did have a tender, each published under another buyer name (a waste company's subsidiary, a neighbouring municipality leading a joint tender, a purchasing body), so the 47 % misses joint tenders. In 3 of the 25 rows the census took a re-publication, so its lead was 7 to 11 days too long.
- The 17 census hits that were not yet pairs were then checked one by one against the captions and live TED: 9 became pairs in the CSV, 4 point at tenders that were already pairs, 2 had a written notice first and the rest were wrong or loose joins. Leftovers are harder than the random draw: 5 of these 17 joins were wrong or could not be proven.
- Limits: TED only, so tenders below the EU threshold are missing and 47 % is a floor. 25 rows per class is a small sample. Notes: w3-meetings-wide/census-check-notes.md; rows: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/pairs/census_check.csv.
- Files: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/dk_census/census.tsv (one row per item with the recording link at the item's start and the matched notice), census_stats.json; scripts dk_census.py, dk_census_stats.py.

![The two agenda-item censuses](/bulk2/runs/prompthack-viran/work/w3-meetings-wide/img/census.png)

## What failed (measured)
- YouTube captions at scale: after about 1,900 captions in one hour YouTube put a bot check on our home connection; data-centre machines were blocked after a few dozen requests each (234 captions against 4,935 blocked requests). Captions now come in at a slow, steady pace, so the YouTube countries are a sample, not a census.
- Estonian captions: DEAD (Tartu recordings have no automatic captions, or the Estonian speech is captioned as Finnish). Solved by own transcription; Tallinn's sittings are in the city's own system and were not read.
- Public caption mirrors (Invidious, Piped) and YouTube's transcript endpoint: no captions returned.
- US school boards: DEAD in this run (no board with both captions and a readable bid portal was paired).
- Tender sources we could not read by machine: udbud.dk (Denmark), Irish eTenders below the threshold, Swedish notices below the EU threshold (not on TED), Public Contracts Scotland, Sell2Wales, several US bid portals. Doffin national notices (Norway) were read one by one for 13 pairs, not in bulk. Statements that would need these sources are counted as "could not be checked", not as misses.
- Norwegian agenda portals built as script-only applications (Elements, ACOS and some municipal sites) could not be read by a plain fetch, so several Norwegian pairs have "minutes not found".
- Joint tenders hide the buyer: a tender run by a purchasing body, a waste company or a neighbouring municipality is published under that name, and a search under the council's own name misses it (3 of 15 checked Danish "no notice" items).
- Re-publications: a changed notice gets a new number and date. The audit moved four tender dates back to the first publication and removed one pair whose first publication was on the meeting day.
- The web search budget of the lane ran out in the evening; later checks used direct fetches of known sites only.
- Tartu: one sitting (2026-05-21) was not transcribed before the run ended; its census items are not pairs.
- Minutes sites behind a bot wall (moderngov.co.uk and some others): the written record of those UK pairs is "minutes not found".
- 17 Public-i sites have webcasts without subtitle files.
- A market consultation or a planning notice alone is not counted as a tender: such cases are in the ledger as misses.
- Written first: the largest single reason for removing a true statement-then-tender case. In the United Kingdom the Procurement Act notices (pipeline, preliminary market engagement and planned procurement notices) often come months before the council item, so there the recording is rarely the first public trace of a large contract. Measured in the second United Kingdom and Ireland round: of 69 checked statements whose purchase did reach the tender portal, 43 (62 %) had a written notice of the same purchase before the meeting. These count as statements followed by a tender, but not as pairs.
- The United Kingdom notice index we built starts in January 2024 and holds 2024 only in part: planning notices from 2023 could not be searched, and 4 pairs with a 2024 tender are flagged weak because their notice is not in the index. Find a Tender's own pages refused the box (403) and rate-limited the home connection.
- Edinburgh's minutes site and Surrey's webcast site did not answer; the candidate lists for the United Kingdom and Ireland were read to the end.

## Files
- Pairs: w3-meetings-wide-pairs.csv (same columns as submission/proof_table.csv). The note column carries the quote, the written-record status with the minutes link, and the join.
- Pairs removed by the audit, with the reason: w3-meetings-wide/excluded_pairs.csv. Audit rows: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/pairs/audit*.csv (audit3 and audit4 are the model-assisted passes; scripts audit3.py, audit4.py).
- Fixed random sample: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/pairs/sample_draw.csv, sample_result.csv, sample_result_fi.csv; notes in w3-meetings-wide/sample-notes.md.
- Scripts and lane notes: w3-meetings-wide/ (TOOLS.md describes the pipeline; nordic-notes.md, ukie-notes.md, us-notes.md, audit-notes.md, watch-notes.md, census-check-notes.md, hunt-notes.md).
- Working data and pictures: /bulk2/runs/prompthack-viran/work/w3-meetings-wide/ (pairs/ holds the per-lane pairs and the statement ledgers with every hit and miss).
