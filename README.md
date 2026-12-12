# DSA3050A-673996-Kijiji-Commerce-BI

End-to-end Power BI Business Intelligence solution for **Kijiji Commerce** (synthetic educational retail dataset; not actual customer transactions), developed for **DSA 3050A — Business Intelligence & Data Visualization**.

## Repository Structure
- `data/raw/` — Untouched source CSV files (`orders.csv`, `order_lines.csv`, `products.csv`, `customers.csv`, `stores.csv`, `returns.csv`, `monthly_targets.csv`) and `DATA_DICTIONARY_AND_RULES.txt`.
- `powerbi/Kijiji_Commerce_Management_Report.pbix` — Power BI Desktop model, DAX measures, and 4-page interactive dashboard (+ `Store Detail` drill-through).
- `docs/` — `data_profile.md`, `data_quality_log.md`, `model_design.md`, `dax_measures.md`, `validation_tests.md`, and `executive_summary.pdf`.
- `screenshots/` — Power Query profiling/before-after screenshots, star schema model view, and all four dashboard pages.

## Setup & Refresh Instructions
1. Clone the repository locally and keep `data/raw/` in its relative directory.
2. Open `powerbi/Kijiji_Commerce_Management_Report.pbix` in Power BI Desktop.
3. If prompted for file paths, update the folder path to your local `data/raw/` directory and click **Refresh**.

## Key Findings & Limitations
- **Revenue & Profitability:** Across `11,564` completed orders, Net Revenue is `Ksh820.37M` and Gross Profit is `Ksh199.87M` (`24.36%` gross margin).
- **Returns & Targets:** Return value totals `Ksh40.90M` (`4.71%` unit return rate), while overall store-month revenue attainment stands at `51.66%` (`Ksh820.37M` actual vs. `Ksh1,588.09M` target).
- **Limitations:** Synthetic dataset; targets sit at store-month grain and should not be interpreted across non-target dimensions (such as sales channel or product category); any blank date entries on monthly charts reflect unresolved/missing dates preserved rather than deleted.

## AI Assistance Disclosure
AI assistance was used during this practical examination to structure documentation templates, review DAX/Power Query logic, and organize the reporting workflow. All data cleaning, modeling, validation, and final outputs were executed and verified by the author.