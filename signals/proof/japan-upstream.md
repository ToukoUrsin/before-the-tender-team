# Japan upstream: device lines in the hospital budget clause 「重要な資産の取得」

Researcher: japan-upstream. Written 2026-11-28, about 13:25 to 15:40 EET. Everything below was checked today unless it is marked "not checked".

## Verdict: PROVEN for municipal hospitals (budget clause). Other assigned sources: PARTIAL / not checked.

The hospital budget clause names devices 2 to 12 months before the tender. In 2 complete plans, 16/16 lines were tendered within the fiscal year. Across all 6 plans checked, 24 of 27 named lines (89%) have a tender found. Median lead from budget submission to tender: **162 days** (IQR 94–211, n=25).

## Rule (plain words)
Every Japanese city, town or prefecture that runs a hospital as a local public enterprise (地方公営企業) must put a clause into the hospital budget bill (病院事業会計予算, usually 第10–12条) called 「重要な資産の取得」 (acquisition of important assets). It lists each big asset (the threshold is set by local ordinance, often ¥20m+ for movable assets) **by name and quantity**, e.g. 「ＣＴ装置 1台」. The bill is dated (令和N年M月D日提出) and published as a PDF in Feb–Mar, before the fiscal year starts on 1 April. Each listed device then appears as a tender (一般競争入札 / 公募型プロポーザル) during that fiscal year, usually 3–9 months later. Mid-year supplementary budgets (補正予算) use the same clause and give short-lead signals.
**Who to contact:** the hospital bureau's finance/contract section named on the tender, e.g. 千葉市病院局 経営管理課, 熊本市病院局事務局財務課, 仙台市立病院 経営管理部財産管理課契約管財係, 市立宇和島病院 事務局. Contact organisations only.

## Sources (where exactly the data came from)
- Budget bills (PDF, city finance pages). Every URL is in the cases table and in `japan-upstream/budget_urls.tsv`. The 提出日 is read from the bill's last page (「令和8年2月18日提出」 etc.).
- Hyogo prefecture: assembly committee paper 2026-02-13 (医療機器整備費 5,764,480千円 「アンギオ(姫路)、電子カルテ(加古川)等」) https://web.pref.hyogo.lg.jp/gikai/iinkai/index/joniniinkai/kenko/documents/02-1kekshiryo080213.pdf and 病院局 令和8年度実施計画 (2026-03) https://web.pref.hyogo.lg.jp/bk01/documents/r8_kouzoukaikaku_suishinhousaku_keikaku.pdf
- Iwate 医療局: R8 budget points https://www.pref.iwate.jp/_res/projects/default_project/_page_/001/094/637/r8toshoyosan.pdf 「放射線治療外照射装置等医療器械購入費 3,708百万円」.
- Tenders:
  - JETRO local-government procurement register JSON https://www.jetro.go.jp/XiProcurementSearch/xi_proc_local_ja.json (7,187 notices, 2026-01-05..2026-11-26; prefectures, designated cities and their hospital bureaus). Notice page: `https://www.jetro.go.jp/gov_procurement/local/articles/{aid}.html`.
  - Hospital and city bid pages (Chiba 病院局 /byoin/kikaku/, 市立宇和島病院 /info/bid/, 仙台市立病院 /keiyaku/).
  - Wayback snapshots where Chiba's pages are now 404.

## Measured numbers
| Plan | 提出日 | Lines | Tendered (found) | Window | Note |
|---|---|---|---|---|---|
| 千葉市 R7 (new 幕張海浜病院) | 2025-02-05 | 7 | **7** | FY2025 closed | complete plan, all in FY |
| 千葉市 R8 | 2026-02-18 | 9 | **9** | by 2026-11-06 | complete plan |
| 熊本市 R8 | 2026-02-16 | 3 | 3 | by 2026-11-04 | 1 link inferred (microscope) |
| さいたま市 R8 | 2026-02-03 | 1 | 1 | 2026-07-15 | |
| 宇和島市 R8 | 2026-03-03 | 5 | 3 | FY2026 open | 生理検査, 吉田病院 PACS not found yet |
| 仙台市 R7 | 2025-02-07 | 2 | 1 | FY2025 closed | angio slipped; it reappears in the R8 budget |
| **Total** | | **27** | **24 (89%)** | | |

- Lead days (budget 提出日 → tender notice/opening), n=25: median **162**, IQR 94–211, range 0–372. Median for imaging and therapy devices (CT/MRI/angio/linac/SPECT/robot): 177.
- Big-ticket lines tendered first: the Chiba R7 linac (¥636.68m) and hybrid-OR angio (¥269.5m) came 65–70 days after the budget. Small consumable-like lines went fastest (Chiba monitors: same day).
- One slip in 27 (Sendai angio). A slip is visible because the line is re-listed in the next year's clause.

## Cases table (both URLs; link type)
| # | Buyer / budget | Budget date | Budget URL | Device line (budget) | Tender date | Tender URL | Lead d | Link type | Note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 千葉市 (Chiba City hospital bureau), R7 budget 第12条 | 2025-02-05 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) | 放射線治療装置（リニアック） (linac), 幕張海浜病院 | 2025-04-11 | [tender](https://www.city.chiba.jp/byoin/kikaku/sinnbyouinnhoushasennchiryousouchi.html) | 65 | same buyer + same object (+site) | application window opens; awarded ¥636.68m |
| 2 | 千葉市 R7 | 2025-02-05 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) | ハイブリッド手術室用Ｘ線血管撮影装置 (hybrid-OR angiography) | 2025-04-16 | [tender](https://www.city.chiba.jp/byoin/kikaku/shinnbyouinnhaiburiddo.html) | 70 | same buyer + same object (+site) | awarded ¥269.5m |
| 3 | 千葉市 R7 | 2025-02-05 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) | ＭＲＩ装置 (MRI) | 2025-05-23 | [tender](http://web.archive.org/web/20260315115549/https://www.city.chiba.jp/byoin/kikaku/sinnbyouinn_mri.html) | 107 | same buyer + same object (+site) | live page now 404; Wayback snapshot 2026-03-15 |
| 4 | 千葉市 R7 | 2025-02-05 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) | 心臓カテーテル用Ｘ線血管撮影装置 (cath-lab angiography) | 2025-08-01 | [tender](http://web.archive.org/web/20260520135548/https://www.city.chiba.jp/byoin/kikaku/shinnbyouinnsinnzouyoukate-teru.html) | 177 | same buyer + same object (+site) | Wayback snapshot |
| 5 | 千葉市 R7 | 2025-02-05 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) | Ｘ線ＣＴ装置 2 (two CT scanners) | 2025-08-01 | [tender](http://web.archive.org/web/20260807103312/https://www.city.chiba.jp/byoin/kikaku/shinnbyouinnxsennctsouchi.html) | 177 | same buyer + same object + same quantity | Wayback snapshot |
| 6 | 千葉市 R7 | 2025-02-05 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) | ＳＰＥＣＴ－ＣＴ装置 (SPECT-CT) | 2025-09-12 | [tender](http://web.archive.org/web/20260519215546/https://www.city.chiba.jp/byoin/kikaku/shinnbyouinnspectct.html) | 219 | same buyer + same object (+site) | Wayback snapshot |
| 7 | 千葉市 R7 | 2025-02-05 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) | Ｘ線一般撮影装置 3 (general X-ray) | 2026-02-12 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/af9a61ac61cb4e34.html) | 372 | same buyer + same object (+site) | JETRO local register |
| 8 | 千葉市 R8 budget 第12条 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 生体情報モニタ (patient monitors), 幕張海浜 | 2026-02-18 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/06e08e94a10e8924.html) | 0 | same buyer + same object (+site) | tender published the day the budget was submitted |
| 9 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 病院情報システム端末 (HIS terminals) | 2026-03-18 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/eb3dc32cc2a50ceb.html) | 28 | same buyer + same object |  |
| 10 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | シーリングペンダント (ceiling pendants) | 2026-04-02 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/3419b1a695fe2628.html) | 43 | same buyer + same object (+site) |  |
| 11 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 手術台 (operating tables) | 2026-05-14 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/dd841a5e7f038f6a.html) | 85 | same buyer + same object (+site) |  |
| 12 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 内視鏡機器 (endoscopy) | 2026-05-28 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/a9c13b6fa6008d4d.html) | 99 | same buyer + same object (+site) | tender: 内視鏡ビデオシステム（消化器内科） |
| 13 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 超音波診断装置 (ultrasound) | 2026-07-02 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/bfc64bedbfc10ab0.html) | 134 | same buyer + same object (+site) |  |
| 14 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | ロボット手術支援装置 (surgical robot) | 2026-08-27 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/bb296e78296ccf6b.html) | 190 | same buyer + same object (+site) | tender: 内視鏡手術支援ロボット |
| 15 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 人工呼吸器 (ventilators) | 2026-09-01 | [tender](https://www.city.chiba.jp/byoin/kikaku/zinkoukokyuukikeishou.html) | 195 | same buyer + same object (+site) | application window opens; ¥1.94m, so maybe only part of the line |
| 16 | 千葉市 R8 | 2026-02-18 | [budget](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf) | 生理検査システム関連機器（青葉病院） (physiology lab system, Aoba Hospital) | 2026-11-06 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/456b462cf8f3d7b8.html) | 261 | same buyer + same object + same site |  |
| 17 | さいたま市 R8 budget 第12条 | 2026-02-03 | [budget](https://www.city.saitama.lg.jp/006/007/011/001/021/p129189_d/fil/reiwa8nendobyouinyosann.pdf) | ＣＴ装置 1台 (CT scanner), さいたま市立病院 | 2026-07-15 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/f8f82998a971929c.html) | 162 | same buyer + same object |  |
| 18 | 熊本市 R8 budget 第12条 (病院事業会計) | 2026-02-16 | [budget](https://www.city.kumamoto.jp/kiji00369192/3_69192_489478_up_i2m0hbqd.pdf) | 据置型デジタル式循環器用Ｘ線透視診断装置 (cardiac angiography), 熊本市民病院 | 2026-06-10 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/1b8db8c3140d6979.html) | 114 | same buyer + same object, renamed (tender: 血管造影Ｘ線診断装置) |  |
| 19 | 熊本市 R8 | 2026-02-16 | [budget](https://www.city.kumamoto.jp/kiji00369192/3_69192_489478_up_i2m0hbqd.pdf) | 超音波画像診断装置 (ultrasound) | 2026-11-04 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/9caf990f734ad991.html) | 261 | same buyer + same object |  |
| 20 | 熊本市 R8 | 2026-02-16 | [budget](https://www.city.kumamoto.jp/kiji00369192/3_69192_489478_up_i2m0hbqd.pdf) | 眼科手術用顕微鏡 (ophthalmic surgical microscope) | 2026-11-04 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/ce8fc94282276cdd.html) | 261 | inferred (tender says only 手術顕微鏡) |  |
| 21 | 仙台市 R7 budget 第12条 | 2025-02-07 | [budget](https://www.city.sendai.jp/yosandaichi/shise/zaise/zaimu/zaise/sendaishi/yosan/r7terekai/r7-1/index/documents/05_byouinn_giann.pdf) | 核医学診断システム (nuclear medicine, SPECT/CT), 仙台市立病院 | 2025-08-08 | [tender](https://hospital.city.sendai.jp/keiyaku/spect-ct.html) | 182 | same buyer + same object |  |
| 22 | 宇和島市 R8 budget 第11条 | 2026-03-03 | [budget](https://www.city.uwajima.ehime.jp/uploaded/life/127104_572467_misc.pdf) | 頭腹部用血管Ｘ線撮影装置 (head/abdomen angiography), 市立宇和島病院 | 2026-06-05 | [tender](https://www.uwajima-mh.jp/info/bid/39095) | 94 | same buyer + same object | public proposal (公募型プロポーザル) start; price cap ¥295m (要領 PDF https://www.uwajima-mh.jp/info/wp-content/uploads/2026/06/4e110ea427a0b2f9f16088d9d12ef3ac.pdf) |
| 23 | 宇和島市 R8 | 2026-03-03 | [budget](https://www.city.uwajima.ehime.jp/uploaded/life/127104_572467_misc.pdf) | 汎用超音波画像診断装置 (ultrasound) | 2026-07-17 | [tender](https://www.uwajima-mh.jp/info/wp-content/uploads/2026/07/e49b12165a73273ebfa2b9227ff37158.pdf) | 136 | same buyer + same object (exact name) | results sheet M26016 states 公示 2026-07-17 |
| 24 | 宇和島市 R8 | 2026-03-03 | [budget](https://www.city.uwajima.ehime.jp/uploaded/life/127104_572467_misc.pdf) | 医用画像管理システム (PACS) | 2026-09-30 | [tender](https://www.uwajima-mh.jp/info/wp-content/uploads/2026/09/6e5e45460acf254e9cf2e70ba464bc57.pdf) | 211 | same buyer + same object | date is bid opening (notice date not printed), so lead is an upper bound |
| 25 | 兵庫県病院局: committee paper on the R8 budget, 医療機器整備費 「アンギオ(姫路)」 | 2026-02-13 | [budget](https://web.pref.hyogo.lg.jp/gikai/iinkai/index/joniniinkai/kenko/documents/02-1kekshiryo080213.pdf) | アンギオ (angiography), はりま姫路総合医療センター | 2026-09-18 | [tender](https://www.jetro.go.jp/gov_procurement/local/articles/e5a11a750296c4cb.html) | 217 | same buyer + same object + same site | also in 令和8年度実施計画 (2026-03) https://web.pref.hyogo.lg.jp/bk01/documents/r8_kouzoukaikaku_suishinhousaku_keikaku.pdf |

Inferred, not counted in the rate: the 兵庫県立がんセンター rebuild line (県立がんセンター建替整備費, R8) → JETRO 2026-09-18 リニアック [66c699ac49c21220](https://www.jetro.go.jp/gov_procurement/local/articles/66c699ac49c21220.html), IVR-CT [185f77ceaf674848](https://www.jetro.go.jp/gov_procurement/local/articles/185f77ceaf674848.html), ハイエンドCT [4af78a88aa92993e](https://www.jetro.go.jp/gov_procurement/local/articles/4af78a88aa92993e.html), 密封小線源 [c6e79bb06ee34c8f](https://www.jetro.go.jp/gov_procurement/local/articles/c6e79bb06ee34c8f.html). Delivery is 2028-01; the budget names a building, not the devices. Iwate R8 「放射線治療外照射装置等」 → JETRO 2026-02-27 線形加速器システム [44a5ee3bf50b3b12](https://www.jetro.go.jp/gov_procurement/local/articles/44a5ee3bf50b3b12.html) (岩手県立中央病院): the exact date of the budget document was not checked, and the lead is only days.

## Open predictions (budget line public, no tender found as of 2026-11-28; window ends 2027-03-31 unless noted)
| Buyer | Budget (提出日) | Device lines to expect as tenders | Contact (organisation) |
|---|---|---|---|
| 仙台市立病院 | R8 (2026-02-06) [pdf](https://www.city.sendai.jp/yosandaichi/shise/zaise/zaimu/zaise/sendaishi/yosan/r8terekai/r8-1/index/documents/05_r8byouinn_giann.pdf) | 人工心肺装置 (heart-lung machine), 血管造影装置 (angio, carried over from R7), フラットパネルディテクタ (flat-panel detector) | 経営管理部財産管理課契約管財係 |
| 函館市 (市立函館病院) | R8 (2026-02-25) [pdf](https://www.city.hakodate.hokkaido.jp/docs/2026021700055/file_contents/gian-14.pdf) | 核医学診断用SPECT装置, 超音波診断装置 | 函館市病院局 |
| 敦賀市 (市立敦賀病院) | R8 (2026-02-25) [pdf](https://www.city.tsuruga.lg.jp/uploaded/attachment/9736.pdf) | 眼科用手術顕微鏡, 生理検査システム, 内視鏡システム | 市立敦賀病院 事務局 |
| 美郷町 (西郷病院) | R8 (2026-03-06) [pdf](https://www.town.miyazaki-misato.lg.jp/kiji0031283/3_1283_6692_up_80rhxyvq.pdf) | 全身用X線CT 1台 | 美郷町 |
| 大崎市 (大崎市民病院) | R8 (date not checked) [pdf](https://www.city.osaki.miyagi.jp/material/files/group/2/05_R8_1_teirei_siryou4.pdf) | 生理機能検査システム, 透析液供給システム, X線一般撮影装置, 手術映像管理システム etc. | 大崎市病院事業 |
| 三次市 (市立三次中央病院) | 補正 (2026-08-28) [pdf](https://www.city.miyoshi.hiroshima.jp/uploaded/attachment/34026.pdf) | 眼科ファイリングシステム, デジタルX線TVシステム (short lead) | 市立三次中央病院 |
| 市立宇和島病院 / 吉田病院 | R8 (2026-03-03) | 生理検査システム, 医用画像管理システム (吉田) | 市立宇和島病院 |
| 福山市民病院 | R8 (2026-02-20) [pdf](https://www.fc-hosp.jp/uploaded/attachment/2728.pdf) | 「医療機器 9品目」 (not named in the clause) | 福山市民病院 |
| 兵庫県病院局 | R8 plan (2026-03) | リニアック（西宮）, ハイブリッドER（西宮） (new Nishinomiya hospital; may be FY2027) | 兵庫県病院局 |

Count: 9 buyers, about 22 named device lines plus Fukuyama's 9 unnamed ones. FY2027 (令和9年度) bills appear Feb–Mar 2027; rerun the script then.

## Other countries
- **Taiwan:** proven separately by draft-spec public display (公開閱覽): 91% follow, median 18 days. See east-asia-prespec.md. A Taiwan budget-clause analogue was not checked.
- **Korea:** quick check, 2 searches. National university hospital and 지방의료원 equipment lists appear only in news, e.g. 강릉의료원 기능보강사업 2026 「장비 29종 26.6억」 (nocutnews 6452819) and 전북대병원 planning a new MRI and SPECT-CT for H2 2026 (dailymedi 935345). No itemised budget document was found. 장비심의위원회 minutes were not checked. Status: news-level signal only; no hard source found.
- **Same legal source elsewhere (not checked today):** asset lists like this exist where public hospitals are budget entities and budgets go to an assembly. Likely candidates: Korea's 지방의료원 (budgets approved by provinces), and Taiwan's municipal hospitals (市立聯合醫院 budgets in city council 預算書).

## Limits
- The clause has a value threshold, so only big items appear. Some buyers give only a count (Fukuyama 「9品目」) or a building (がんセンター). Hamamatsu, Yokohama and Fujieda had no usable clause.
- Prefectures (都道府県立病院) rarely itemise in the bill; device names appear only in committee papers or plans (Hyogo, Iwate).
- The JETRO local register covers only prefectures, designated cities and above-threshold notices, and only 2026 notices. Small cities' tenders (Uwajima, Tsuruga, Hakodate) had to be read from hospital pages. Not found ≠ not tendered.
- Lead uses the 提出日 vs the tender notice date. Chiba R7 uses the application-window start. Uwajima PACS uses bid opening, so its lead is an upper bound.
- Search-engine harvest saturates (the same ~15 PDFs come back). Scale needs a city-by-city crawl of finance pages (about 600 municipal hospital operators).
- Not done in the time box: 機種選定委員会 minutes (one search, nothing), MEXT 設備マスタープラン vs the JETRO central register (example plan found: https://rac.tut.ac.jp/org03/files/facility_master_plan_2025.pdf, not matched), AMED/JST large equipment.

## How to rerun
```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/japan-upstream
mkdir -p /bulk2/runs/prompthack-viran/work/japan-upstream/rerunN
python3 -I jp_budget_clause.py /bulk2/runs/prompthack-viran/work/japan-upstream/rerunN budget_urls.tsv
```
- The script downloads each budget PDF, runs pdftotext, cuts the 「重要な資産の取得」 clause and reads the 提出日. It then loads the JETRO local JSON and prints, for each budget line, the register notices dated after 提出日 that share a device keyword.
- The buyer filter is still manual: pick the candidate whose title or delivery place names the same hospital. Most PDFs parse, but on some (Chiba, Kumamoto) the clause or date parse fails because the layout is spaced; read those by hand.
- For FY2027, add the 令和9年度 bills to budget_urls.tsv in March 2027.
- Search seeds that worked: `"重要な資産の取得" 病院事業会計予算 令和8年度 装置 filetype:pdf`.
