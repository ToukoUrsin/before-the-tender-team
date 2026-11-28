# jp-national-pre-tender-notices
- Family us-japan-identifiers (Japan part; the US NIH S10 part had 0 tender pairs and is not converted).
- Events: /bulk2/runs/prompthack-viran/work/us-japan-identifiers/jp/jetro/central.json (31,714 notices of the JETRO central register, 2026). 383 notices of type 04/05 in item classes 22, 31, 24. Date = register publication date.
- Tender side: lab/corpus_extra/jp-jetro-central-notices-2026.jsonl (9333 type-01 tender notices, all classes).
- Match: same agency group + prefecture, and the tender title contains the normalised item name. The earlier matcher also accepted the reverse containment (tender name inside the signal name), so it found a few more.
- Earlier claim: 291 pairs, median 131 days (request for materials) and 56 days (call for comments).
- Skeptic: these are Japan's mandatory pre-tender steps, the same family as an RFI, which Viran already knows; the buyer is only identified to agency group and prefecture, so two universities in one prefecture can be confused; one year of data.
- Bench verdict (card of 28 Nov, read 17:20 UTC): DEAD. 101 of 383 signals scoreable; 91 of 101 followed (90.1%), median lead 76 days. Earlier claim: PROVEN (Japan). Main difference: 90% against 76% claimed, lead 76 against 131 days, but the same ministries and institutes publish a matching notice after 85% of random days, so the bench sees no lift where the earlier write-up said PROVEN.
