# Council audio ("Ears") — proof file
Checked 2026-11-28, 12:39–13:20 EET. Every case below was checked today unless marked "not checked".

## Verdict
PARTIAL: transcripts work and catch buyer intent 3 to 230 days before the TED notice, but for formal council decisions the written agenda is just as early. Only the oral Q&A and spoken presentations give lead the documents do not.

## Rule
1. Pull YouTube auto-captions (fi-orig) of every aluevaltuusto and large-city valtuusto meeting within 1 day of the meeting.
2. Flag sentences matching `tarjouspyyn|kilpailut|hankint|edetään kilpailutukseen|julkaista uus` within 300 s of a CPV object word (laite, kuvaus, järjestelmä, proteesi, sänky...).
3. Highest value: the kyselytunti (question hour) answers given by the procurement director or hyvinvointialuejohtaja ("we will publish a new invitation to tender early next year"). These are not in the minutes.
4. Short lead: an agenda item "tarjouspyynnön hyväksyminen – X" means a TED notice for X in 3 to 8 days. It is in the esityslista too, so read the agenda; the audio adds nothing there.
5. Contact: the county's procurement director / procurement company (e.g. Tuomi Logistiikka for Pirkanmaa, Etelä-Pohjanmaa, Kanta-Häme) when a spoken "re-tender" or "next year we buy" mentions instrument or medtech objects.

## Sources
- 16 wellbeing-county YouTube channels with council videos (Pirkanmaa, Keski-Suomi, Etelä-Pohjanmaa, Kymenlaakso, Oma Häme [none since 2024-09], Päijät-Häme, Etelä-Karjala, Etelä-Savo, Siun sote, Lappi, Vantaa-Kerava, Länsi-Uusimaa, Itä-Uusimaa, Keusote, Soite, Pohjanmaa). There are no YouTube council videos for Varha, Kainuu, Pohjois-Savo or Pohde. HUS and Helsinki use the Helsinki-kanava (not fetched).
- Cities: Espoo, Oulu, Jyväskylä, Vantaa, Lahti, Pori, and Tampere via a third-party channel.
- Boards (aluehallitus/kaupunginhallitus) meet closed: no audio. Only the councils are public.
- Captions: yt-dlp auto-subs, fi-orig, json3. The box IP gets the YouTube bot check, so yt-dlp runs through the home SOCKS proxy 127.0.0.1:1084 (no login).
- Tenders: TED search API, buyer-country FIN, published 2024-11-01 onward, competition+planning, 17,453 notices (W/ted_fi.jsonl), plus Viran notices.parquet.
- Minutes: Pirkanmaa aluevaltuusto 3.11.2025 pöytäkirja https://pirha.cloudnc.fi/download/noname/{21b67a7a-666c-4aeb-ad8b-62c7a25d8b61}/71217 (page https://pirha.cloudnc.fi/fi-FI/Toimielimet/Aluevaltuusto/Kokous_3112025).

## Measured numbers
- 358 council videos (2024-09 onward) selected from 23 channels. 315 had captions fetched; the rest are unavailable, upcoming or blocked.
- Automatic tender-first test: 2,216 TED notices of those 20 bodies, each with captions from ≤540 days before. 970 (44%) have a distinctive title word in earlier captions. This is mostly noise: the word match alone is not a signal.
- Hand-checked: about 30 auto and keyword hits. 13 pairs are kept (table). 3 auto hits were rejected as wrong context (Etelä-Savo "läpivalaisu" figurative; Kymenlaakso 239391-2025; Keski-Suomi "hammashoidon" generic).
- Etelä-Karjala "tarjouspyynnön hyväksyminen" agenda items: 5 found in audio. 4 of 4 checkable were followed by a TED notice for the same object in 3, 6, 6 and 8 days. The 5th (2024-09-03) falls before the TED window: not checked. The sote-keskus competition approval was followed by its CN in 7 days.
- Spoken "we will tender X" statements with a later TED notice: 4 (95, 86, 21 and 204/231 days). Misses or unmatched: 3 (Jyväskylä vet on-call, Etelä-Savo cone-beam CT, Etelä-Karjala patient-information system). These may be below threshold or on Hilma only: not checked on Hilma.
- Audio vs minutes: in 1 of 1 checked case (Pirkanmaa 3.11.2025, 36-page pöytäkirja) the oral procurement answer is absent from the minutes. Agenda vs audio for the tarjouspyyntö items: same information, agenda earlier (about 1 week before the meeting).

## Cases
| # | Buyer | Meeting / video (timestamp) | Quote (translated) | Tender (TED) | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | Pirkanmaa hva | 2025-11-03 https://www.youtube.com/watch?v=CChCBaIVFrs&t=1749s | procurement director, kyselytunti: "we intend to publish a new invitation to tender right at the start of the year" (omaishoidon vapaat / vammaisten lyhytaikainen huolenpito, after the price-cutter tender) | 87730-2026, 2026-02-06 "…lyhytaikaisen huolenpidon palvelujen hankinta / Uudelleen avaus 2026" https://ted.europa.eu/en/notice/-/detail/87730-2026 | 95 | same buyer + same object; tender text names the reopening. Not in the minutes. Confirmed 2026-02-16 https://www.youtube.com/watch?v=0QnCw3bQWas&t=616s "a new tender is open now" |
| 2 | Etelä-Karjala hva | 2025-01-28 https://www.youtube.com/watch?v=Nm4sLWdcQcQ&t=1420s | new sote centre, Kahilanniemi, ~90 M€: "then we proceed to tendering" | PIN 543802-2025, 2025-08-20 https://ted.europa.eu/en/notice/-/detail/543802-2025 ; CN 604453-2025, 2025-09-16 https://ted.europa.eu/en/notice/-/detail/604453-2025 | 204 / 231 | same buyer + same object |
| 3 | Etelä-Karjala hva | 2025-09-09 https://www.youtube.com/watch?v=rkJOQux7kFY&t=1613s | council approves launching the main-contractor competition (project-management contract, price/quality 50–70/30–50) | CN 604453-2025, 2025-09-16 | 7 | tender text names the same object (agenda also had it) |
| 4 | Etelä-Pohjanmaa hva | 2026-06-15 https://www.youtube.com/watch?v=GRoHm-xkfjY&t=8117s | "the audit tender is now going to the invitation-to-tender stage" | 619430-2026, 2026-09-09, audit services 2027–2031 https://ted.europa.eu/en/notice/-/detail/619430-2026 | 86 | same buyer + same object |
| 5 | Etelä-Karjala hva | 2024-12-10 budget https://www.youtube.com/watch?v=9_lsd5dXqSU&t=8113s | "rollout of speech recognition" | 799397-2024, 2024-12-31 "Puheentunnistusratkaisun hankinta" https://ted.europa.eu/en/notice/-/detail/799397-2024 | 21 | same buyer + same object |
| 6 | Etelä-Karjala hva | 2024-12-10 budget https://www.youtube.com/watch?v=9_lsd5dXqSU&t=8053s | "two heavy rescue vehicles will be bought next year" | 37179-2026, 2026-01-19 rescue dept. aerial-platform truck body works https://ted.europa.eu/en/notice/-/detail/37179-2026 | 405 | inferred (same object class, not the same item) |
| 7 | Etelä-Karjala hva | 2025-03-04 https://www.youtube.com/watch?v=JjpJ-XLZTYY&t=3356s | item 8 "approval of the invitation to tender – henkilökohtainen apu A1 2025" | 154963-2025, 2025-03-10 https://ted.europa.eu/en/notice/-/detail/154963-2025 | 6 | tender text names the same object (agenda earlier) |
| 8 | Etelä-Karjala hva | 2025-04-08 https://www.youtube.com/watch?v=o4KLiUF0gjs&t=1415s | item 9 "approval of the invitation to tender – vammaisten henkilöiden asumispalvelut A2 2025" | 249473-2025, 2025-04-16 https://ted.europa.eu/en/notice/-/detail/249473-2025 | 8 | tender text names the same object (agenda earlier) |
| 9 | Etelä-Karjala hva | 2025-09-09 https://www.youtube.com/watch?v=rkJOQux7kFY&t=3931s | item 11 "approval of the invitation to tender – mielenterveys- ja päihdepalvelujen asumispalvelut" | 598460-2025, 2025-09-12 https://ted.europa.eu/en/notice/-/detail/598460-2025 | 3 | tender text names the same object (agenda earlier) |
| 10 | Etelä-Karjala hva | 2026-09-08 https://www.youtube.com/watch?v=clCzDv_R0_o&t=5088s | item 7: elderly housing provider register + yhteisöllinen asuminen invitation to tender | 631036-2026, 2026-09-14 "Ikääntyneiden asumispalvelut" https://ted.europa.eu/en/notice/-/detail/631036-2026 | 6 | tender text names the same object (agenda earlier) |
| 11 | Keski-Suomi hva | 2025-12-09 budget https://www.youtube.com/watch?v=kq11hoWGiB0&t=18682s | councillor asks that each hankintasuunnitelma item (X-ray device at end of life, maternity beds, ENT exam table) be approved separately | 622137-2026, 2026-09-09 "Osastokuvauslaitteet" https://ted.europa.eu/en/notice/-/detail/622137-2026 | 274 | inferred (X-ray class; hankintasuunnitelma is a written annex, so it is not audio-only) |
| 12 | Jyväskylä | 2025-12-08 https://www.youtube.com/watch?v=qj-JQ6K3NAI&t=2872s | vet on-call service tender "early 2026" | none found in TED FI (Hilma not checked) | – | miss / not checked |
| 13 | Etelä-Savo hva | 2024-10-07 https://www.youtube.com/watch?v=IglMauCPMlQ&t=14743s | cone-beam CT for Savonlinna, ~€100k | none in TED FI (likely below EU threshold; Hilma not checked) | – | miss / not checked |

## Open predictions (said in audio, no tender seen in TED by 2026-11-28)
1. Pirkanmaa (via Tuomi Logistiikka, joint with Etelä-Pohjanmaa and Kanta-Häme): breast prosthesis / fitting re-tender. In the 2026-11-02 audio, the Market Court rejected the earlier procurement: https://www.youtube.com/watch?v=ZSHmTMXMFVE&t=16865s. Earlier rounds: 168754-2025 to 636079-2025. Medtech relevant.
2. Etelä-Karjala: client and patient information system tender ("we would like to tender it"), 2024-11-12 https://www.youtube.com/watch?v=gRpbujG2eWM&t=3372s. Related RFI 776669-2025 covers a narrower system.
3. Vantaa-Kerava: strategy to assess replacing the Apotti patient information system, 2025-12-09 https://www.youtube.com/watch?v=c_WSPLiSjWM&t=15465s. Long lead.
4. Länsi-Uusimaa: a new mammography service point, 2026-10-06 https://www.youtube.com/watch?v=4Cd5uh3voOU&t=6481s (Swedish). Low confidence: it may be a service, not a device purchase.
5. Keski-Suomi: maternity beds and ENT examination table from the 2026 hankintasuunnitelma (2025-12-09 audio). Only the X-ray class has appeared on TED.

## Other countries (bodies publishing council recordings; lower bounds)
YouTube search sample (3 queries × 300 results per country, title-filtered, distinct channels; channels with ≥2 videos in brackets): FI 147 (114), SE 103 (79), NO 57 (49), DK 32 (20), DE 203 (94), NL 122 (91), UK 262 (77, noisy).
- UK and Ireland: Public-i webcasts more than 100 councils (vendor claim, web).
- DK: about 70 municipalities stream (news article; not checked in detail).
- DE: a 2021 Dortmund survey found 20 large cities streaming.
- NL: most gemeenten use their own platforms (Notubiz, Company Webcast), which are not on YouTube, so the count is too low. Not checked.
Many bodies use their own players (Helsinki-kanava, Notubiz, Public-i, Sitzungsdienst), which need a per-vendor fetcher.

## Limits
- Boards are closed. Council audio covers only what reaches the council or the question hour, which is mostly large projects, budgets and controversies, not routine equipment buys.
- Most instrument and medtech purchases (devices under about €200k) are never spoken in council. Cases 11 and 13 are the closest.
- For agenda items, audio is not earlier than the esityslista. The unique lead comes only from oral answers and debate.
- The 44% automatic hit rate is noise. Precision needs a human or an LLM to read each hit. No base rate for "spoken intent → tender" was measured beyond the 4 hits and 3 misses above.
- TED only. Hilma national (below-threshold) notices were not checked, so the misses may be false.
- Auto-captions misspell names and numbers. Quotes were checked by reading the caption window, not by listening.
- 43 of 358 videos have no captions (unavailable, upcoming or blocked).

## How to rerun
```
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/council-audio
W=/bulk2/runs/prompthack-viran/work/council-audio
# 1. captions (batch file: "key videoid" per line); needs the home SOCKS proxy on 127.0.0.1:1084
$P/fetch_subs.sh $W/batches/g0.txt $W/subs
# 2. corpus + TED + matcher
python3 -I $P/build_corpus.py          # -> $W/corpus.jsonl
python3 -I $P/ted_fi.py                # -> $W/ted_fi.jsonl (TED API, 2 s/request, 60 s on 429)
python3 -I $P/match.py                 # -> $W/matches.json
# 3. look
python3 -I $P/search.py 'tarjouspyynnön hyväksy|julkaista uus|kilpailutukseen' [key]
python3 -I $P/ctx.py VIDEOID START_SEC DURATION
python3 -I $P/ds_grep.py 'regex'       # Viran dataset, FI
```
