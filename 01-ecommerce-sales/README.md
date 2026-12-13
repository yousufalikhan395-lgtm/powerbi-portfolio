# Project 1 — Global E-commerce Sales & Customer Analytics

Light-themed Power BI dashboard (white cards, navy/teal charts) covering sales performance,
customer value, and product profitability across 22,000 orders (Jan 2023 – Dec 2025).

![Executive Overview](preview/desktop/Executive%20Overview.png)

**▶ Open it:** download [`EcommerceSales.pbix`](EcommerceSales.pbix) (1.22 MB) and open in Power BI Desktop — data embedded, works instantly.
Source version: `EcommerceSales.pbip` (TMDL/PBIR text project).

## Pages
1. **Executive Overview** — KPI cards (sales, profit, orders, return rate), monthly sales trend, sales by category & region
2. **Customer Analytics** — sales by segment/country/acquisition channel, customer LTV table
3. **Product & Profitability** — profit margin by category, profit by channel, top-products table

## Key insights
- Sales grew $4.56M (2024) → $5.66M (2025), **+24.1% YoY**, yet most growth is Q4-led (Nov–Dec spike)
- **Electronics = $5.64M (41% of sales)** but the **lowest margin (24.1%)**; Beauty is small yet **41.6% margin** — the biggest profit lever is shifting mix/bundles toward Beauty & Home & Living
- North America leads ($5.32M); Latin America is smallest ($0.56M) — expansion candidate
- **Return rate 4.2%** overall
- Top-10% "Champion" customers (LTV ≥ $31.6k) — protect with loyalty offers

## Verified numbers (Power BI Desktop)
| Metric | Value |
|---|---|
| Total sales | $13.71M |
| Total profit | $3.96M (28.9% margin) |
| Orders / AOV | 22,000 / $623 |
| YoY growth (2025 vs 2024) | +24.1% |
| Return rate | 4.2% |

## Model & data (simulated)
- `fact_sales`: 22,000 order lines — sales, profit, cost, discount, channel, payment, returns
- `dim_customer`: 600 customers (segment, country/region/city, acquisition channel)
- `dim_product`: 120 products, 5 categories · `dim_date`: 1,096 days (2023–2025)

## Skills demonstrated
Star-schema modelling · Power Query · DAX time intelligence (`DATEADD`, `TOTALYTD`, `DATESINPERIOD`) · `DIVIDE`-safe KPIs · customer LTV tiering · discount-vs-margin analysis · executive report formatting

## Files
| File | Purpose |
|---|---|
| `EcommerceSales.pbix` | Finished dashboard — open this |
| `EcommerceSales.pbip` + `*.Report/` + `*.SemanticModel/` | Editable source project (PBIR/TMDL) |
| `data/ecommerce_sales_workbook.xlsx` + `data/*.csv` | Modelled datasets (Excel import or CSV partitions) |
| `dax_measures.dax` | 29 measures, paste-ready with formats |
| `powerquery_M.txt` | Power Query cleaning reference |
| `BUILD_GUIDE.md` | Step-by-step build documentation |
| `preview/desktop/*.png` | Real Power BI Desktop renders of all 3 pages |
