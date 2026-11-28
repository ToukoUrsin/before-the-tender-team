# Viran: Win before the tender drops

Prize EUR 1,000. Deadline Sun 29.11.2026 15:00. Brief: https://prompthack.aaltoes.com/hackathon-05/challenges/viran

## The challenge, in their words
**Find ways to see a public purchase coming before it is published.**

- By the time a public tender is published, most of it is already decided. The specification is written months earlier, by whoever talked to the buyer first.
- 77 days: median time from a call for tenders to the contract start. Far too late to shape what is bought.
- 1 in 4 EU contracts get a single bid. Incumbents renew uncontested.
- "Everyone, Viran included, only sees the tender once it is public. Their customers need to see it before it exists."
- Their numbers come from 13,406 TED calls for tenders and 1.1M TED awards with a bid count, Dec 2025 - Nov 2026.

Their two example angles:
- A new university building is going up: it will need furniture, lab instruments and AV.
- A weak incumbent's big contract ends next year: the buyer has to tender it again.
- "Your angle: or better, a way to find such angles again and again."
- Bonus: how would a supplier use it to win?

## How it's judged (30 pts)
"We judge creativity, proof on real dated cases, and interpretability (no black boxes). **We don't judge dashboards or tooling.**"

| Criterion | Pts | What they said |
|---|---|---|
| Creativity | 10 | An angle or a source of signal we haven't thought of. Ways to find them automatically. |
| Proof | 10 | Real cases: the signal was public on date X, the tender came on date Y. |
| Interpretability | 10 | We can follow why it flags a tender: explicit rules, playbooks, traceable steps. No black box. |

## Data
- Any public data is allowed.
- Starter set: https://huggingface.co/datasets/viran-ai/win-before-the-tender-drops (gated: accept the terms with name and team, then a read token). Card: materials/HF-DATASET-CARD.md
  - notices.parquet: 28,524 notices of 12,850 procedures, 32 European countries, TED + 90 national portals. notice_type = prior_info / competition / award / modification / cancellation. Lots carry contract_start, contract_end, contract_duration_days; awards carry winner and tenders_received (bid count); ted_fields has max renewals, framework/DPS use, EU funds.
  - documents.parquet: 55,393 files with extracted text for 5,877 tenders (specs, contract drafts, price forms, Q&A). Only procedures from about June 2026.
  - Caveats from the card: TED history starts Dec 2025; tender_id grouping misses some links (a PIN can sit under a different tender_id than its call); values can be framework ceilings or typos; prior_info also contains direct-award announcements.
  - The card's own example query searches documents for "hankesuunnitelm" (Finnish: project plan). A hint at what they consider an upstream signal.
- TED API, no key, all years: https://api.ted.europa.eu/v3/notices/search

## About Viran
Public tender intelligence for suppliers in 80+ countries (viran.ai). Collect every tender, match it to what a company sells, qualify by reading the documents. Their product starts when the tender is public; this challenge is about the step before that.

