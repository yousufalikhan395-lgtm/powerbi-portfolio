# Project 1 — Build Guide (30 minutes in Power BI Desktop)

Final design you are recreating: see `preview/desktop/*.png` (real Desktop renders).
Data file to import: `data/ecommerce_sales_workbook.xlsx` (4 sheets = 4 tables).
CSV copies are also in `data/` if you prefer importing files one by one.

## 1. Import data (3 min)
1. Open Power BI Desktop → **Home > Get Data > Excel workbook** → pick `ecommerce_sales_workbook.xlsx`.
2. In the Navigator, tick all 4 sheets (`fact_sales`, `dim_customer`, `dim_product`, `dim_date`) → **Load** (not Transform, data is already clean).
3. You now have a star schema. Check the **Model view** (left icon bar) — drag relationships if Power BI did not auto-detect them:

```
dim_customer[CustomerID]  ──1:*── fact_sales[CustomerID]
dim_product[ProductID]    ──1:*── fact_sales[ProductID]
dim_date[Date]            ──1:*── fact_sales[OrderDate]
```
Set each relationship: Cardinality **Many-to-one (*:1)**, Cross filter **Single**. Click any direction arrow → **Make primary** on the fact side if prompted. Hide the ID key columns on each dimension (right-click column > Hide) so report users only see friendly fields.

## 2. Types & date table (3 min)
1. **Data/Model view:** set `fact_sales[OrderDate]` and `dim_date[Date]` / `dim_customer[CustomerSince]` to **Date**.
2. Percent columns (`DiscountPct`) → format as Percentage.
3. Select `dim_date` table → **Table tools > Mark as date table** → choose `Date`. ⚠️ Required, or every YoY/MTD measure errors.

Optional Power Query hygiene (data is pre-cleaned, but clients love seeing this):
`Transform data` → select `fact_sales` → set types, `Trim` text columns, remove duplicates on `OrderID`. The M for reference is in `powerquery_M.txt`.

## 3. DAX measures (10 min)
Open `dax_measures.dax`. Copy **one measure at a time**: **Modeling > New measure** → paste → Enter. Apply the format noted in the comment under each measure (right-hand Properties pane > Format). Create all of them — grouped in the file as: Core KPIs, Time Intelligence, Share/Mix, Customer, Product.

## 4. Build the 3 report pages (15 min)
Canvas: **View > Page size 16:9**. Add slicers on the right of each page (Year from `dim_date`, Region, Category, Channel) — slicers filter every visual on the page automatically.

**Page 1 — Executive Overview** (match `preview/desktop/Executive Overview.png`)
- 4 Card visuals (top row): `Total Sales`, `Total Profit`, `Total Orders`, `Return Rate %`
- Line chart: Axis `dim_date[YearMonth]`, Values `Total Sales`
- Clustered **bar** (horizontal): `dim_product[Category]` → `Total Sales`, sorted descending
- Horizontal bar: `fact_sales[Region]` → `Total Sales`
- Donut (optional 4th visual): `fact_sales[Channel]` → `Total Sales`

**Page 2 — Customer Analytics** (`preview/desktop/Customer Analytics.png`)
- Bar: `dim_customer[Segment]` → `Total Sales`
- Bar: `Customer Tier` (calculated column/measure above) → count of customers (table visual also fine)
- Bar: Top 10 customers — Table visual with `CustomerName`, `Customer LTV`, `Customer Orders`, sorted by LTV desc, visual header filter → Top 10 by LTV
- Bar: `dim_customer[AcquisitionChannel]` → `Total Sales`

**Page 3 — Product & Profitability** (`preview/desktop/Product and Profitability.png`)
- Bar: `dim_product[Category]` → `Profit Margin %`
- Bar: discount buckets — first add a calculated column on `fact_sales`:
  `Discount Bucket = SWITCH(TRUE(), fact_sales[DiscountPct] <= 0.05, "0-5%", fact_sales[DiscountPct] <= 0.15, "5-15%", fact_sales[DiscountPct] <= 0.25, "15-25%", "25%+")`
  then bar `Discount Bucket` → `Profit Margin %`
- Scatter: X `dim_product[ListPrice]`, Y `Total Units Sold`, Size `Total Profit`, Legend `Category`
- Table: Top products by `Total Sales` (visual filter Top 10)

## 5. Format like a pro (5 min)
- **Format pane > Style:** preset `Plain` / dark header; set page background to a very light grey, visuals white.
- Theme colours: navy `#1F3864`, teal `#0E7C7B`, orange `#E67E22` (see preview PNGs). Apply via Format > Visual > Colors > Add custom colour.
- Every KPI card: Format > Callout value → bold, large; Category label → small caps look.
- Titles ON for every visual (clients skim titles, not axes). Add a text box title on each page: "Global E-commerce — Executive Overview".
- **View > Page navigation buttons** (optional, impressive): Insert > Buttons > Blank on Page 1 linking to Page 2/3.

## 6. Save & publish (2 min)
1. **File > Save as** → `01_ecommerce_sales_dashboard.pbix`
2. To share online: create a free account at app.powerbi.com → **Publish** (automatic prompt after first save) → your report gets a shareable link + embed code. See master `../README.md` → "Publishing & getting hired".

## Key insights to write under the dashboard / in your proposal
- Sales grew **$4.56M (2024) → $5.66M (2025), +24.1% YoY**, yet most growth is Q4-led (Nov–Dec spike) — recommend earlier Q4 campaign ramp-up.
- **Electronics = $5.64M (41% of sales)** but the **lowest margin (24.1%)**; Beauty is only $0.9M yet **41.6% margin** — biggest profit lever is shifting mix/bundles toward Beauty & Home & Living.
- North America leads ($5.32M); Latin America is smallest ($0.56M) — expansion candidate, not yet a problem.
- **Return rate 4.2%** overall; check the Category slicer on Page 3 to see if Fashion returns drive it.
- Top-10% "Champion" customers (LTV ≥ $31.6k) — protect them with loyalty offers before competitors poach them.
