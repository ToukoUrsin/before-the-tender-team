# purchase-invoices-consultant-start
- Events: signals/proof/purchase-invoices/episodes.csv (written by pair.py from /bulk2/runs/prompthack-viran/work/purchase-invoices/th.parquet, 19.2m invoice rows).
- 90 engagement starts, 79 'mature' (earlier text says 79). Buyer = hankintayksikko (state) or ylaorganisaatio (cities, counties) as the dataset names it.
- Date: invoice date + 30 days, marked estimated; the window is 335 days so the end point equals the earlier 365 days from the invoice. Some rows carry a month-start date instead of the true day.
- Earlier claim: 6/79 (8%), median lead 56 days from the invoice; lift 2.3x over other months.
- Join caveat: the consultancy is named in the notice's contact point (mail domain), not in the title or description. If the bench searches title and description only, it will find almost nothing; that would be a limit of the join, not a refutation.
- Skeptic: many corpus-era starts are before 2023 (tender corpus starts 2023-01-02); TED before 2023 was read through the API by the earlier run.
- Bench (card written 16:57 UTC on 2026-11-28): PARTIAL. 67 of 90 signals scoreable; a matching tender followed 0% (0/67); same organisations on random days 0%; lift 1.00 (0.02 to 49.68); median lead None days. Difference from the earlier claim: earlier 6 of 79 (8%); bench 0% (0/67): the consultancy is named in the notice's contact field, which the bench text (title, lots, description) does not hold, so the outcome cannot be expressed. Not a test of the idea.
