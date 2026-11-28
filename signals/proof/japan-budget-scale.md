# Japan: hospital budget clause 「重要な資産の取得」 at scale

Researcher: japan-budget-scale. Written 2026-11-28 14:10–14:50 EET (40-min box). Builds on [japan-upstream.md](japan-upstream.md) (6 budgets, hand-read, 24/27). Everything here was checked today unless marked "not checked".

## Verdict
PARTIAL → PROVEN for the rule, not yet at full scale: a parser with no hand-reading read 740 candidate PDFs, found 50 hospital-enterprise budget clauses (27 operators, FY2021–2026, 137 device rows); for FY2026 rows that can be checked against a register, **14 of 21 (67%) were matched by the automatic rule by 26 Nov 2026 (13 correct on hand-check), median 144 days after the bill**, against a **10% baseline** for device classes not in the clause at the same buyers (6.5× lift).

## Rule (plain words)
If a city/prefecture hospital budget bill (病院事業会計予算, Feb–Mar, public before 1 April) names a device in the 「重要な資産の取得」 clause, expect a tender for that device class from the same buyer within the fiscal year (median 4–5 months, 2/3 by month 8). A device class that is NOT in the clause is tendered by the same buyer only 10% of the time in the same window.
**Who to contact:** the hospital bureau's finance/contract section of the operator (e.g. 千葉市病院局 経営管理課, さいたま市立病院 経営企画課 (not checked), 愛知県病院事業庁 管理課 (not checked), 茨城県病院局 経営管理課 (not checked)); organisations only. Contact in March–April, before specs are written (仕様策定).

## Sources (where exactly)
- **Signal:** budget bill PDFs on city/prefecture finance pages; every URL is in `budgets.jsonl` (field `url`) and in the tables below. Date = 「令和N年M月D日提出」 printed in the bill (parsed automatically, field `submitted_near`). Where no 提出日 is printed: Aichi = the prefecture's 財政状況公表 PDF dated 令和8年6月1日 (https://www5.pref.aichi.jp/kofu/8-g6.pdf; this is the date we can defend, the bill itself is earlier, not checked); Ibaraki = PDF CreationDate 2026-02-16 of https://www.pref.ibaraki.jp/somu/zaisei/kanri/documents/r08_1tei_zaiseikouhyou1.pdf (publication date not checked).
- **Discovery (automated):** web search, one query per operator: `{operator} 令和8年度 病院事業会計予算 重要な資産の取得` (88 operators) plus `… 令和7年度 … 器械備品` (70 queries); all PDF hits downloaded; the parser decides which are hospital budgets. Search results: `search_round1.json`, `round*_pdfs.tsv`.
- **Tenders:** JETRO local-government procurement register JSON https://www.jetro.go.jp/XiProcurementSearch/xi_proc_local_ja.json (7,187 notices, 2026-01-05..2026-11-26; fields aid, title, date, agency). Notice page https://www.jetro.go.jp/gov_procurement/local/articles/{aid}.html. Covers prefectures, designated cities and their bodies, WTO-threshold notices only.

## Measured numbers
| Step | Count |
|---|---|
| Candidate PDFs downloaded (3 rounds) | 740 (97 were HTML/not PDF, 10 failed) |
| PDFs with a hospital-budget 「重要な資産の取得」 clause | 111 parsed + 12 clause found but not parsed (e.g. 仙台 R8, 函館 R8: table layout) |
| Unique budget clauses (operator × FY × bill) | **50**, 27 operators, FY2021–FY2026, incl. 2 supplementary (金沢 R7 補正2号, 三次 R8 補正) |
| Rows parsed / device rows | 153 / **137** |
| FY2025+FY2026 device rows | 87 (FY2025 32, FY2026 55) |
| FY2026 rows at a JETRO-covered buyer with a device class | 21 |
| … matched by the rule | **14 (67%)**; 13 correct on hand-check; lead median **144 d** (best-candidate choice) |
| Baseline: device classes NOT in the clause, same 7 buyers, same window | **14/134 = 10%** tendered (vs 13/20 = 65% at class level for clause classes) |
| FY2025 rows at JETRO-covered buyers | 17; only 1 matched (川崎 EHR terminals, 379 d) because the register starts 2026-01-05, so 9 of 12 FY2025 months are invisible. **Not a miss rate.** |

Hand-check (all 15 auto-matched rows; fewer than 20 exist): 13 correct object; 1 correct but the earliest candidate was wrong (千葉 生理検査: earliest hit 2026-04-23 is a reception system, the right one is 2026-11-06, so its lead is understated); 1 wrong (千葉 シーリングペンダント matched 手術台/無影灯 via the broad OR class; the real pendant tender 3419b1a695fe2628 of 2026-04-02 is in japan-upstream). Precision ≈ 13–14/15.
Known recall loss of the automatic rule vs hand reading: 熊本 angio (parser split the row → class missed; tender 2026-06-10 exists), 千葉 ventilator (tender only on the city page). With those, FY2026 checkable rows: 16/21 (76%).

## Cases (signal → tender, both URLs)
Auto-matched pairs (rule: same buyer + same device class + tender date ≥ bill date and ≤ 31 Mar FY+1). New relative to japan-upstream: rows marked NEW.
| Buyer | Budget date | Budget URL | Device (budget) | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|---|
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 生理検査システム関連機器( 青葉病院 ) 1 (physiology lab system) | 2026-11-06 | [生理検査システム 一式](https://www.jetro.go.jp/gov_procurement/local/articles/456b462cf8f3d7b8.html) | 261 | same buyer + same object |
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 病院情報システム端末 ((仮称)幕張海浜病院) 1 (hospital IT / EHR) | 2026-03-18 | [病院情報システム用追加端末](https://www.jetro.go.jp/gov_procurement/local/articles/eb3dc32cc2a50ceb.html) | 28 | same buyer + same object |
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | ロボット手術支援装置 ((仮称)幕張海浜病院) 1 (surgical robot) | 2026-08-27 | [内視鏡手術支援ロボット](https://www.jetro.go.jp/gov_procurement/local/articles/bb296e78296ccf6b.html) | 190 | same buyer + same object |
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 生体情報モニタ ((仮称)幕張海浜病院) 1 (patient monitoring) | 2026-02-18 | [生体情報モニタ](https://www.jetro.go.jp/gov_procurement/local/articles/06e08e94a10e8924.html) | 0 | same buyer + same object |
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | シーリングペンダント ((仮称)幕張海浜病院) 1 (OR equipment) | 2026-04-02 | [シーリングペンダント](https://www.jetro.go.jp/gov_procurement/local/articles/3419b1a695fe2628.html) | 43 | WRONG on hand-check (class too broad); real pendant tender: see japan-upstream #10 |
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 超音波診断装置 ((仮称)幕張海浜病院) 1 (ultrasound) | 2026-07-02 | [超音波画像診断装置](https://www.jetro.go.jp/gov_procurement/local/articles/bfc64bedbfc10ab0.html) | 134 | same buyer + same object |
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 内視鏡機器 ((仮称)幕張海浜病院) 1 (endoscopy) | 2026-05-28 | [内視鏡ビデオシステム（消化器内科）](https://www.jetro.go.jp/gov_procurement/local/articles/a9c13b6fa6008d4d.html) | 99 | same buyer + same object |
| 千葉市 | 2026-02-18 | [pdf](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 手術台 ((仮称)幕張海浜病院) 1 (OR equipment) | 2026-05-14 | [手術台](https://www.jetro.go.jp/gov_procurement/local/articles/dd841a5e7f038f6a.html) | 85 | same buyer + same object |
| さいたま市 NEW | 2026-02-03 | [pdf](https://www.city.saitama.lg.jp/006/007/011/001/021/p129189_d/fil/reiwa8nendobyouinyosann.pdf) | CT装置 (CT scanner) | 2026-07-15 | [コンピューター断層診断装置の購入](https://www.jetro.go.jp/gov_procurement/local/articles/f8f82998a971929c.html) | 162 | same buyer + same object |
| 熊本市 | 2026-02-16 | [pdf](https://www.city.kumamoto.jp/kiji00369192/3_69192_489478_up_i2m0hbqd.pdf) | 眼科手術用顕微鏡 (surgical microscope) | 2026-11-04 | [手術顕微鏡](https://www.jetro.go.jp/gov_procurement/local/articles/ce8fc94282276cdd.html) | 261 | same buyer + same object |
| 熊本市 | 2026-02-16 | [pdf](https://www.city.kumamoto.jp/kiji00369192/3_69192_489478_up_i2m0hbqd.pdf) | 超音波画像診断装置 (ultrasound) | 2026-11-04 | [汎用超音波画像診断装置](https://www.jetro.go.jp/gov_procurement/local/articles/9caf990f734ad991.html) | 261 | same buyer + same object |
| 川崎市 NEW | 2025-02-13 | [pdf](https://www.city.kawasaki.jp/830-1/cmsfiles/contents/0000173/173696/r7_yosan.pdf) | 総合医療情報システム端末 (hospital IT / EHR) | 2026-02-27 | [市立川崎病院電子カルテシステム用端末の調達](https://www.jetro.go.jp/gov_procurement/local/articles/dbee1562cae393f0.html) | 379 | same buyer + same object |
| 茨城県 NEW | 2026-02-16 (PDF CreationDate) | [pdf](https://www.pref.ibaraki.jp/somu/zaisei/kanri/documents/r08_1tei_zaiseikouhyou1.pdf) | 電子カルテシステム (hospital IT / EHR) | 2026-04-16 | [県立中央病院統合医療情報システム　１式](https://www.jetro.go.jp/gov_procurement/local/articles/51b46238153ef0a5.html) | 59 | same buyer + same object |
| 愛知県県立 NEW | 2026-06-01 (財政状況公表; bill date not checked) | [pdf](https://www5.pref.aichi.jp/kofu/8-g6.pdf) | ガンマカメラシステム一式 (SPECT / gamma camera) | 2026-10-23 | [X線ＣＴ組合せ型ＳＰＥＣＴ装置　一式](https://www.jetro.go.jp/gov_procurement/local/articles/21793b8ec5375e89.html) | 144 | same buyer + same object |
| 愛知県県立 NEW | 2026-06-01 (財政状況公表; bill date not checked) | [pdf](https://www5.pref.aichi.jp/kofu/8-g6.pdf) | 人工心肺装置一式 (heart-lung machine) | 2026-11-10 | [人工心肺装置　一式](https://www.jetro.go.jp/gov_procurement/local/articles/6bc251587cc6313d.html) | 162 | same buyer + same object |

Best candidate per row = the matched notice whose title shares the longest substring with the budget line, then the earliest. Correct FY2026 pairs: 13, lead median **144 days** (range 0–261).

Counter-example (honest): 岐阜市民病院 R8 bill (2026-03-05, [pdf](https://www.city.gifu.lg.jp/_res/projects/default_project/_page_/001/038/434/r80304gian_byouin.pdf)) lists 超電導磁気共鳴診断装置 (MRI); the MRI tender spec was already out, file dated 令和7年12月24日 by its name 071224 (page date not checked) (https://gifu-hp.jp/data/media/gifu-hp/page/bid/wto/r07/071224_02.pdf, delivery 2027-01-11). The budget line here confirms a tender already running: negative lead (−71 d). Big devices delivered next FY can be tendered before the bill.

## Open predictions (FY2026 clause rows, no tender found as of 2026-11-28)
26 rows. Window: by 31 Mar 2027 (end of FY2026); slips reappear in the R9 (FY2027) bill in Feb–Mar 2027.
| Buyer | Budget | Device | URL | Status | Expected window |
|---|---|---|---|---|---|
| 熊本市 | R8 (2026-02-16) | その他医療情報システム一式 (hospital IT / EHR) | [pdf](https://www.city.kumamoto.jp/kiji00369192/3_69192_489478_up_i2m0hbqd.pdf) | JETRO register checked to 2026-11-26: none | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 宇和島市 | R8 (2026-03-03) | 医療機械生理検査システム (physiology lab system) | [pdf](https://www.city.uwajima.ehime.jp/uploaded/life/127104_572467_misc.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 市立敦賀 | R8 (2026-02-25) | 眼科用手術顕微鏡 (surgical microscope) | [pdf](https://www.city.tsuruga.lg.jp/uploaded/attachment/9736.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 市立敦賀 | R8 (2026-02-25) | 生理検査システム (physiology lab system) | [pdf](https://www.city.tsuruga.lg.jp/uploaded/attachment/9736.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 市立敦賀 | R8 (2026-02-25) | 内視鏡システム (endoscopy) | [pdf](https://www.city.tsuruga.lg.jp/uploaded/attachment/9736.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 美郷町国民健康保険 | R8 (2026-03-06) | 全身用X線CT診断装置 (CT scanner) | [pdf](https://www.town.miyazaki-misato.lg.jp/kiji0031283/3_1283_6692_up_80rhxyvq.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 大崎市 | R8 (2026-03-01) | 生理機能検査システム一式 (physiology lab system) | [pdf](https://www.city.osaki.miyagi.jp/material/files/group/2/05_R8_1_teirei_siryou4.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 大崎市 | R8 (2026-03-01) | 透析液供給システム一式 (dialysis supply) | [pdf](https://www.city.osaki.miyagi.jp/material/files/group/2/05_R8_1_teirei_siryou4.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 大崎市 | R8 (2026-03-01) | X線一般撮影装置一式 (X-ray system) | [pdf](https://www.city.osaki.miyagi.jp/material/files/group/2/05_R8_1_teirei_siryou4.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 三次市 | R8 (2026-08-28) | デジタル X 線 TV システム (X-ray fluoroscopy (TV)) | [pdf](https://www.city.miyoshi.hiroshima.jp/uploaded/attachment/34026.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 稲沢市 | R8 (2026-03-04) | 臨床化学自動分析装置一式 (lab analyzer) | [pdf](https://www.city.inazawa.aichi.jp/cmsfiles/contents/0000005/5502/r8_tousyo_byouin.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 稲沢市 | R8 (2026-03-04) | 乳房X線撮影装置一式 (mammography) | [pdf](https://www.city.inazawa.aichi.jp/cmsfiles/contents/0000005/5502/r8_tousyo_byouin.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 川口市 | R8 (2026-02-24) | 生体情報モニタリングシステム一式 (patient monitoring) | [pdf](https://www.city.kawaguchi.lg.jp/material/files/group/9/13_R8_byouinn.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 岐阜市 | R8 (2026-03-05) | 超電導磁気共鳴診断装置一式 (MRI) | [pdf](https://www.city.gifu.lg.jp/_res/projects/default_project/_page_/001/038/434/r80304gian_byouin.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 岐阜市 | R8 (2026-03-05) | デジタル式乳房用X線撮影装置一式 (mammography) | [pdf](https://www.city.gifu.lg.jp/_res/projects/default_project/_page_/001/038/434/r80304gian_byouin.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 川崎市 | R8 (2026-02-12) | 人工心肺装置 (heart-lung machine) | [pdf](https://www.city.kawasaki.jp/830-1/cmsfiles/contents/0000173/173696/r8_yosan.pdf) | JETRO register checked to 2026-11-26: none | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 川崎市 | R8 (2026-02-12) | 全身用X線CT診断装置 (CT scanner) | [pdf](https://www.city.kawasaki.jp/830-1/cmsfiles/contents/0000173/173696/r8_yosan.pdf) | JETRO register checked to 2026-11-26: none | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 川崎市 | R8 (2026-02-12) | 多目的デジタルX線透視装置 (X-ray fluoroscopy (TV)) | [pdf](https://www.city.kawasaki.jp/830-1/cmsfiles/contents/0000173/173696/r8_yosan.pdf) | JETRO register checked to 2026-11-26: none | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 群馬県 | R8 (2026-02-16) | 医療情報システム一式 (hospital IT / EHR) | [pdf](https://www.pref.gunma.jp/uploaded/attachment/690193.pdf) | JETRO register checked to 2026-11-26: none | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 庄原市国民健康保険 | R8 (2026-02-20) | 電子カルテシステム一式 (hospital IT / EHR) | [pdf](https://www.city.shobara.hiroshima.jp/gikai/479e8a433b697a26ba53b217ab9e0794.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 小樽市 | R8 (2026-03-01) | X線TVシステム一式 (X-ray fluoroscopy (TV)) | [pdf](https://www.city.otaru.lg.jp/docs/2025102700021/file_contents/R08yosan_syo.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 茅ヶ崎市 | R8 (2026-02-24) | 診断用 X線装置三式 (X-ray system) | [pdf](https://www.city.chigasaki.kanagawa.jp/_res/projects/default_project/_page_/001/066/725/R8yosannsyo.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 金沢市 | R8 (2026-02-10) | X線CT診断装置 1 (CT scanner) | [pdf](https://www4.city.kanazawa.lg.jp/material/files/group/16/r8nendotousyogiansyo.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 池田市 | R8 (2026-02-27) | 手術支援ロボット一式 (surgical robot) | [pdf](https://www.city.ikeda.osaka.jp/material/files/group/42/R08byoin-yosan.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 豊中市 | R8 (2026-02-24) | 手術ナビゲーションシステム 1 (OR equipment) | [pdf](https://www.city.toyonaka.osaka.jp/joho/zaisei/yosan/r8yosan.files/r8yosan.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |
| 豊中市 | R8 (2026-02-24) | 内視鏡カメラ光源システム 1 (endoscopy) | [pdf](https://www.city.toyonaka.osaka.jp/joho/zaisei/yosan/r8yosan.files/r8yosan.pdf) | not checked (city/hospital page) | Dec 2026 – Mar 2027 (median lead 116–162 d already passed) |

Plus from japan-upstream (not re-parsed: table layout): 仙台市立病院 R8 人工心肺装置, 血管造影装置, FPD; 函館 R8 SPECT, 超音波.
Short-lead (supplementary budget, 補正予算): 三次市 R8 補正 (2026-08-28) デジタルX線TVシステム, 眼科ファイリングシステム; 金沢市 R7 補正2号 (2026-02-10) MRI (paired with the land purchase for the hospital move). Tenders for these: not checked. Supplementaries are rare in the sample (2 of 50 clauses), so they add few signals.

## Other countries
Not checked today. Same legal pattern (itemised capital-asset list in an assembly-approved hospital budget): Korea 지방의료원 budgets approved by provinces; Taiwan municipal hospital budgets (市立聯合醫院) in city council 預算書. See japan-upstream.md and east-asia-prespec.md.

## Limits
- Tender side is the bottleneck: JETRO covers only prefectures/designated cities and only 2026; 15 of 27 operators are ordinary cities (豊中, 池田, 岐阜, 町田, 稲沢 …) whose tenders sit on their own pages — not auto-checked, so their FY2026 rows are listed as open, not as misses.
- FY2026 window is only ~8 of 12 months, so 67% is a lower bound for the fiscal-year rate.
- Prefectures (愛知, 茨城, 群馬) list 1–3 lines; many prefectures put no device names in the bill. Designated cities that moved hospitals to 地方独立行政法人 (大阪, 神戸, 京都, 広島, 福岡, 北九州, 名古屋…) no longer publish this clause.
- Search-based discovery found 27 of ~600 operators; coverage of the full 850-hospital list needs a crawl of each finance page (not done).
- Below-threshold tenders are on hospital pages, not JETRO: e.g. 川崎市病院局 publishes its own 入札公告 PDFs (https://www.city.kawasaki.jp/830-1/category/345-1-0-0-0-0-0-0-0-0.html, files 08-NN-MMDD.pdf; only the 5 current ones are linked: IABP 2026-11-25, PCR装置 2026-10-26 …). Its R8 clause rows (人工心肺, CT, X線透視) were not found there or on JETRO: not checked further.
- Class-level matching: same buyer + same class could be another hospital of the same operator (e.g. 茨城 EHR matched 3 hospitals' 統合医療情報システム).

## How to rerun
```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/japan-budget-scale
W=/bulk2/runs/prompthack-viran/work/japan-budget-scale
curl -s -A Mozilla/5.0 -o $W/jetro/local.json https://www.jetro.go.jp/XiProcurementSearch/xi_proc_local_ja.json
bash fetch.sh round1_pdfs.tsv $W/pdf1; bash fetch.sh round2_pdfs.tsv $W/pdf2; bash fetch.sh round0_pdfs.tsv $W/pdf0
python3 -I parse_budgets.py round0_pdfs.tsv $W/pdf0 parsed0.jsonl
python3 -I parse_budgets.py round1_pdfs.tsv $W/pdf1 parsed1.jsonl
python3 -I parse_budgets.py round2_pdfs.tsv $W/pdf2 parsed2.jsonl
python3 -I dedupe.py parsed0.jsonl parsed1.jsonl parsed2.jsonl > budgets.jsonl
python3 -I match_jetro.py budgets.jsonl $W/jetro/local.json m2     # m2_rows.jsonl, m2_baseline.jsonl
python3 -I stats.py budgets.jsonl m2_rows.jsonl $W/jetro/local.json
```
New PDF lists come from web search (`search_round1.json`); for FY2027 run the same queries with 令和9年度 in March 2027.
