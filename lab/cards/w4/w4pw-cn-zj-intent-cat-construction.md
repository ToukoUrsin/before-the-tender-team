# PROVEN: China (Zhejiang): procurement intentions, construction, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 9986 in the file, 8480 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 6415 of 8480 (95% interval 75% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 76%; n=8301) |
| Baseline 2: matched organisations without the signal | 0.0% (324 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 2.95 (95% interval 2.84 to 3.07) |
| Lift over matched organisations | 1645.00 (95% interval 609.82 to 4437.41) |
| Lead time (signal to tender) | median 48.0 days; middle half 30.0 to 77.0; 75% at least 30 days ahead (n=6415) |
| Real tenders in scope | 49957; caught 7523 (15%); missed 42434 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 9765 | 63% (6185) | 12% (6210 of 49957) | 3.84 |
| balanced | 180 | 8480 | 76% (6415) | 15% (7523 of 49957) | 2.95 |
| wide | 365 | 5468 | 79% (4332) | 16% (7877 of 49957) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8480 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 75% to 77% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.95 (95% interval 2.84 to 3.07) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1645.00 (95% interval 609.82 to 4437.41) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-14: before 75% (4432 of 5936), after 78% (1983 of 2544)

## Leakage
- Signals with any linked tender: 7826. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 309 (4.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-14: before 75% (4432 of 5936), after 78% (1983 of 2544). Holds.

## Organisations
- 2936 organisations in the signals, 2777 found as buyers in the corpus (2772 exact name, 0 by name inside name, 5 by key words, 0 by national id); 159 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-01: 宁海县潘天寿小学, 宁海县潘天寿小学运动场等维修工程 | B99000000其他建筑工程 (TALBOOGAQX1VJETNROPNGA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=TAlboOGAqX1VjetnROPNGA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-09-28.  
  **Happened** 2025-06-17, 77 days later: 宁海县潘天寿小学, 关于宁海县潘天寿小学运动场等维修工程的竞争性磋商公告[宁海童氏工程管理咨询有限公司]. [zj:eCO8SSlEDfhWXpOxOWDdrg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=eCO8SSlEDfhWXpOxOWDdrg%3D%3D)
- **Saw** 2025-04-27: 宁波市北仑区人民政府梅山街道办事处, 梅山街道方门历史围填海区块拆除工程 | B02099900其他水利工程施工 (HY3ACOCDPPW5NWF2KBZCRG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=HY3AcocdPpw5nWF2KbZCrg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-10-24.  
  **Happened** 2025-05-27, 30 days later: 宁波市北仑区人民政府梅山街道办事处, 关于宁波市北仑区人民政府梅山街道办事处梅山街道方门历史围填海区块拆除工程的竞争性磋商公告[宁波明联工程项目管理有限公司]. [zj:zXH2LsuD1lFo3ObfSovtfw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=zXH2LsuD1lFo3ObfSovtfw%3D%3D)
- **Saw** 2025-07-01: 宁波市鄞州区人民政府梅墟街道办事处, 原梅墟街道服务中心等9处腾空房屋拆除工程 | B03030000拆除工程 (VK4LMESVL7EMVRPI1TFNTG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=vk4LMESVL7emVrpi1TFnTg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-12-28.  
  **Happened** 2025-08-18, 48 days later: 宁波市鄞州区人民政府梅墟街道办事处, 关于原梅墟街道服务中心等9处腾空房屋拆除工程的竞争性磋商公告[浙江天诚工程咨询有限公司]. [zj:f0rrPm85JmcKL/8DKVtYNA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=f0rrPm85JmcKL%2F8DKVtYNA%3D%3D)
- **Saw** 2026-01-07: 诸暨市应店街镇人民政府, 诸暨市应店街镇2026年400万元以下水利工程招标代理服务采购项目（更正） | C11040000工程项目管理服务 (CVMIWVE99YPBEELPQSSOMW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=cVMiWve99yPBEelpQSSOmw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-07-06.  
  **Happened** 2026-01-19, 12 days later: 诸暨市应店街镇人民政府, 关于诸暨市应店街镇2026年400万元以下水利工程招标代理服务采购项目的公开招标公告[浙江智拓项目管理有限公司]. [zj:ZYbELGZpj8nbSCMf5sfRvw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ZYbELGZpj8nbSCMf5sfRvw%3D%3D)
- **Saw** 2026-03-11: 浙江交通技师学院, 校园湖滨景观改造项目 | B07000000装修工程 (F7IAPXEW/8QLNRUFJIY1JQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F7iapXeW%2F8qLNruFjiY1JQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-09-07.  
  **Happened** 2026-06-29, 110 days later: 浙江交通技师学院, 关于浙江交通技师学院校园湖滨景观改造项目的竞争性磋商公告[金华市恒信招标代理有限公司]. [zj:emmaCdMWuchC8A3gLtD1DQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=emmaCdMWuchC8A3gLtD1DQ%3D%3D)

Signals with no tender (false alarms): 2025-01-02 平湖市乍浦镇人民政府 (4NV2A+DFFT3JJ5FV50G88G==); 2025-05-13 浙江机电职业技术大学 (Y/K2H2QA0XUGOORY0TFNUG==); 2025-12-02 长兴县公路与运输管理中心 (OF0NIQVJ7VXEKDP/U/WVOQ==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:WUov5P8b3g/sg9534Y4buQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WUov5P8b3g%2Fsg9534Y4buQ%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
