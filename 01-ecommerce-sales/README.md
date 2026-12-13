# Project 1 — Global E-commerce Sales & Customer Analytics

✅ **Built & verified in Power BI Desktop:** open **`EcommerceSales.pbix`** (1.22 MB) — dashboard loads with live data ($14M sales, 22K orders). Real Desktop screenshots are in `preview/desktop/`. The `BUILD_GUIDE.md` below documents how it was built if you ever need to rebuild it.

A freelance-ready Power BI dashboard: star-schema model (4 tables), 20+ DAX measures
(incl. YoY/MTD/YTD time intelligence, LTV tiers, margin analytics), 3 report pages.

## What's inside
| File | Purpose |
|---|---|
| `data/ecommerce_sales_workbook.xlsx` | Import this ONE file in Power BI (4 sheets) |
| `data/*.csv` | Same tables as CSV (alternative import) |
| `dax_measures.dax` | Paste-ready measures with formats |
| `powerquery_M.txt` | Optional cleaning/query reference |
| `BUILD_GUIDE.md` | 30-min step-by-step (import → model → DAX → visuals → publish) |
| `preview/desktop/*.png` (real Desktop renders) | What the finished dashboard looks like — upload these to Upwork/GitHub/Behance |

## Data (simulated, realistic)
- `fact_sales`: 22,000 order lines, Jan 2023–Dec 2025 — sales, profit, cost, discount, channel, returns
- `dim_customer`: 600 customers (segment, country/region/city, acquisition channel)
- `dim_product`: 120 products, 5 categories (Electronics, Fashion, Home & Living, Beauty, Sports)
- `dim_date`: 1,096 days with Year/Quarter/Month/YearMonth

## Headline numbers (verify in your .pbix after building)
- Total sales **$13.71M**, profit **$3.96M**, margin **28.9%**, orders **22,000**, AOV **$623**
- Sales YoY **+24.1%** (2025 vs 2024); return rate **4.2%**
- Top category: **Electronics ($5.64M)** · Top region: **North America ($5.32M)**
- Margin by category: Beauty 41.6% > Home & Living 32.2% > Sports 30.4% > Fashion 29.1% > Electronics 24.1%

## Skills this project proves to a client
Star-schema modelling · Power Query · DAX time intelligence (DATEADD, TOTALYTD, DATESINPERIOD) ·
DIVIDE-safe KPIs · slicers & Top-N · customer LTV tiering · discount-vs-margin analysis · report formatting.
