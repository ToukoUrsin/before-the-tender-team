# PROVEN: China (Zhejiang): procurement intentions, it, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 15843 in the file, 13535 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 9272 of 13535 (95% interval 68% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 68%; n=12202) |
| Baseline 2: matched organisations without the signal | 0.6% (253 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 2.75 (95% interval 2.66 to 2.85) |
| Lift over matched organisations | 107.20 (95% interval 86.86 to 132.30) |
| Lead time (signal to tender) | median 60.0 days; middle half 38.0 to 92.0; 86% at least 30 days ahead (n=9272) |
| Real tenders in scope | 66812; caught 10626 (16%); missed 56186 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 15412 | 52% (8034) | 12% (7807 of 66812) | 3.39 |
| balanced | 180 | 13535 | 68% (9272) | 16% (10626 of 66812) | 2.75 |
| wide | 365 | 8929 | 73% (6506) | 17% (11639 of 66812) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 13535 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 68% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.75 (95% interval 2.66 to 2.85) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 107.20 (95% interval 86.86 to 132.30) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-09: before 68% (6406 of 9482), after 71% (2866 of 4053)

## Leakage
- Signals with any linked tender: 11588. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 238 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-09: before 68% (6406 of 9482), after 71% (2866 of 4053). Holds.

## Organisations
- 3991 organisations in the signals, 3765 found as buyers in the corpus (3749 exact name, 0 by name inside name, 16 by key words, 0 by national id); 226 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-27: 绍兴市人民医院, 互联网医院维护项目 | C16070300软件运维服务 (KH/IMNN/TDW8NTGUG1+EHW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=kh%2FImnN%2FTdW8NtgUG1%2BeHw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-09-23.  
  **Happened** 2025-06-27, 92 days later: 绍兴市人民医院, 关于绍兴市人民医院PETCT中文报告维护采购项目的公开招标公告[浙江翔实建设项目管理有限公司]. [zj:tMsZJuujzL8wiTvgS7CpCQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=tMsZJuujzL8wiTvgS7CpCQ%3D%3D)
- **Saw** 2025-04-18: 浙江省人力资源和社会保障信息中心, 全省社保业务稽核风控系统运行维护 | C16070300软件运维服务 (F4TUAYCHXOT3UFJGGUZDW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2FF4tuAyChXOT3uFjgGUzDw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-10-15.  
  **Happened** 2025-06-17, 60 days later: 浙江省人力资源和社会保障信息中心, 关于浙江省人力资源和社会保障信息中心浙江省社会保障卡持卡人员基础信息库运维服务项目公开招标公告[浙江信镧建设工程咨询有限公司]. [zj:qH8KVqlbH2YGi7AwHMsz3w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=qH8KVqlbH2YGi7AwHMsz3w%3D%3D)
- **Saw** 2025-04-30: 浙江师范大学, 知学院教室多媒体设备更新四期项目 | A02019900其他信息化设备 (PYYCUOIXT8X9MJVNMK2ITG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=pYYCuoiXT8X9MJvnmK2iTg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-10-27.  
  **Happened** 2025-05-21, 21 days later: 浙江师范大学, 关于附中校园弱电系统设备更换项目公开招标公告[金华市万全招标代理有限公司]. [zj:DKZQtfYaORgHLEsr7B/c4g==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=DKZQtfYaORgHLEsr7B%2Fc4g%3D%3D)
- **Saw** 2026-01-21: 杭州市余杭区人民政府闲林街道办事处, 2026年度闲林街道党群服务中心运营服务 | C16089900其他运营服务 (WYGNLAXN5AOURCG64PNNAA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WYGnlaxn5AOUrcG64pNnaA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-07-20.  
  **Happened** 2026-02-28, 38 days later: 杭州市余杭区人民政府闲林街道办事处, 关于2026年度闲林街道党群服务中心运营服务的公开招标公告[浙江建友工程咨询有限公司]. [zj:+7ZjOHATFJE1H2897L7kkw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2B7ZjOHATFJE1H2897L7kkw%3D%3D)
- **Saw** 2026-01-27: 浙江建设职业技术学院, 人事管理信息系统 | C16990000其他信息技术服务 (BFPX5FS0SEIH/BY7BKGFLQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bfPX5fS0SeIh%2FBY7BkgFLQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-07-26.  
  **Happened** 2026-06-05, 129 days later: 浙江建设职业技术学院, 关于2026年消息和证书服务的竞争性磋商公告[浙江省成套工程有限公司]. [zj:XMp2f+gEDBKaEK9ynD+qow==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=XMp2f%2BgEDBKaEK9ynD%2Bqow%3D%3D)

Signals with no tender (false alarms): 2025-01-02 海宁市政务服务管理办公室 (0TEDCGSNMVIJ86UD9GYWDA==); 2025-04-28 淳安县第一人民医院医共体 (PG53OSI3OHJKH0VTRFYYQW==); 2025-11-12 宁波市鄞州区数据服务中心 (0U5XDTMK9YIM5X4PCSVU1G==).
Tenders with no signal (misses): [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28; [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:LDaIp680YXyrA5f8tFKL2A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=LDaIp680YXyrA5f8tFKL2A%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
