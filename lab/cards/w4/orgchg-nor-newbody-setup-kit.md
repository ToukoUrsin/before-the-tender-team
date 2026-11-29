# PARTIAL: Norway: a legally new local-government body (new organisation number) -> it tenders its set-up kit

**Idea.** A body with a new organisation number (merged or split municipality or county, new inter-municipal company or municipal enterprise) should have to tender its own insurance, bank, auditor, payroll and finance systems, occupational health, telephony, logo and travel agency soon after it starts.
**Rule.** If a legally new Norwegian municipality, county, inter-municipal company or municipal enterprise is entered in the Enhetsregisteret, expect its call on Doffin for each set-up kit category (audit, insurance, banking, pension, payroll/HR, finance/ERP system, occupational health, telephony, logo/communication, travel agency) within 549 days of its start of operation.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enhetsregisteret open API (Brønnøysund Register Centre), licence NLOD

**Verdict: PARTIAL.** fails: hit rate (8.0%, 95% interval 6.2% to 10% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.31 (95% interval 0.88 to 1.95) over a baseline of 6.1%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.08 (95% interval 0.74 to 1.57) over a baseline of 7.4%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 940 in the file, 650 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.0%: 52 of 650 (95% interval 6.2% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.1% (organisation level; after the signal: 8.0%; n=650) |
| Baseline 2: matched organisations without the signal | 7.4% (228 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 1.31 (95% interval 0.88 to 1.95) |
| Lift over matched organisations | 1.08 (95% interval 0.74 to 1.57) |
| Lead time (signal to tender) | median 657.5 days; middle half 534.8 to 792.2; 100% at least 30 days ahead (n=52) |
| Real tenders in scope | 13776; caught 62 (0.4%); missed 13714 |
| Of those in Viran's dataset | 183 in scope, 0 caught |

## What to tune: how long after the start of the new body we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 650 | 6.2% (40) | 0.4% (48 of 13776) | 1.37 |
| balanced | 549 | 650 | 8.0% (52) | 0.4% (62 of 13776) | 1.31 |
| wide | 730 | 650 | 11% (70) | 0.6% (86 of 13776) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 650 scoreable signals (need 30)
- FAIL **hit rate**: 8.0%, 95% interval 6.2% to 10% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.31 (95% interval 0.88 to 1.95) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.08 (95% interval 0.74 to 1.57) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 657.5 days (need 30)
- PASS **holds after the cut date**: cut 2020-12-23: before 5.2% (24 of 460), after 15% (28 of 190)

## Leakage
- Signals with any linked tender: 105. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2020-12-23: before 5.2% (24 of 460), after 15% (28 of 190). Holds.

## Organisations
- 94 organisations in the signals, 66 found as buyers in the corpus (25 exact name, 1 by name inside name, 1 by key words, 39 by national id); 28 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-01-28: Sogndal kommune 922121893, New municipality entered in Enhetsregisteret on 2019-01-28 (starts operating 2020-01-01): expect its call for finance or ERP system (922121893). [source](https://data.brreg.no/enhetsregisteret/api/enheter/922121893)  
  **Predicted** If a legally new Norwegian municipality, county, inter-municipal company or municipal enterprise is entered in the Enhetsregisteret, expect its call on Doffin for each set-up kit category (audit, insurance, banking, pension, payroll/HR, finance/ERP system, occupational health, telephony, logo/communication, travel agency) within 549 days of its start of operation. Window closes 2021-07-03.  
  **Happened** 2020-07-03, 522 days later: Sogndal kommune 922121893, Verktøy for rapportering, analyse, planlegging og verksemdsstyring. [doffin:2020-317575](https://doffin.no/notices/2020-317575)
- **Saw** 2022-09-21: Vestfold fylkeskommune 929882385, New county municipality entered in Enhetsregisteret on 2022-09-21 (starts operating 2024-01-01): expect its call for insurance or insurance brokerage (929882385). [source](https://data.brreg.no/enhetsregisteret/api/enheter/929882385)  
  **Predicted** If a legally new Norwegian municipality, county, inter-municipal company or municipal enterprise is entered in the Enhetsregisteret, expect its call on Doffin for each set-up kit category (audit, insurance, banking, pension, payroll/HR, finance/ERP system, occupational health, telephony, logo/communication, travel agency) within 549 days of its start of operation. Window closes 2025-07-03.  
  **Happened** 2024-11-16, 787 days later: Vestfold fylkeskommune 929882385, Forsikring for elever mv.. [doffin:2024-116474](https://doffin.no/notices/2024-116474)
- **Saw** 2022-10-22: Troms fylkeskommune 930068128, New county municipality entered in Enhetsregisteret on 2022-10-22 (starts operating 2024-01-01): expect its call for travel agency or hotel agreement (930068128). [source](https://data.brreg.no/enhetsregisteret/api/enheter/930068128)  
  **Predicted** If a legally new Norwegian municipality, county, inter-municipal company or municipal enterprise is entered in the Enhetsregisteret, expect its call on Doffin for each set-up kit category (audit, insurance, banking, pension, payroll/HR, finance/ERP system, occupational health, telephony, logo/communication, travel agency) within 549 days of its start of operation. Window closes 2025-07-03.  
  **Happened** 2024-01-09, 444 days later: Troms fylkeskommune 930068128, Anbudskonkurranse på kjøp av reisebyråtjenester for Troms fylkeskommune. [doffin:2024-100282](https://doffin.no/notices/2024-100282)
- **Saw** 2022-10-25: FINNMARK FYLKESKOMMUNE 830090282, New county municipality entered in Enhetsregisteret on 2022-10-25 (starts operating 2024-01-01): expect its call for payroll, HR system or recruitment services (830090282). [source](https://data.brreg.no/enhetsregisteret/api/enheter/830090282)  
  **Predicted** If a legally new Norwegian municipality, county, inter-municipal company or municipal enterprise is entered in the Enhetsregisteret, expect its call on Doffin for each set-up kit category (audit, insurance, banking, pension, payroll/HR, finance/ERP system, occupational health, telephony, logo/communication, travel agency) within 549 days of its start of operation. Window closes 2025-07-03.  
  **Happened** 2025-02-15, 844 days later: FINNMARK FYLKESKOMMUNE 830090282, Anskaffelse av rekrutteringsbyrå for ansettelse av ny fylkeskommunedirektør i Finnmark fylkeskommune. [doffin:2025-102221](https://doffin.no/notices/2025-102221)
- **Saw** 2023-01-04: Akershus fylkeskommune 930580783, New county municipality entered in Enhetsregisteret on 2023-01-04 (starts operating 2024-01-01): expect its call for finance or ERP system (930580783). [source](https://data.brreg.no/enhetsregisteret/api/enheter/930580783)  
  **Predicted** If a legally new Norwegian municipality, county, inter-municipal company or municipal enterprise is entered in the Enhetsregisteret, expect its call on Doffin for each set-up kit category (audit, insurance, banking, pension, payroll/HR, finance/ERP system, occupational health, telephony, logo/communication, travel agency) within 549 days of its start of operation. Window closes 2025-07-03.  
  **Happened** 2024-10-16, 651 days later: Anskaffelser i Akershus, Buskerud og Østfold KO 932593688, ERP system. [doffin:2024-114759](https://doffin.no/notices/2024-114759)

Signals with no tender (false alarms): 2017-12-14 Indre Østfold kommune 920123899 (920123899); 2018-09-12 TØNSBERG KOMMUNE 921383681 (921383681); 2020-07-04 ØSTFOLD AVFALLSSORTERING IKS 924961821 (924961821).
Tenders with no signal (misses): [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [ted:824856-2026](https://ted.europa.eu/en/notice/-/detail/824856-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-02 to 2026-11-28; plus lab/corpus_extra/orgchg-nor-doffin-competitions-2017-2026.jsonl (118096 tenders). Thresholds: lab/bench.py, top of file.
