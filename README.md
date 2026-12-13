# Power BI Portfolio — E-commerce & Banking Dashboards

![Power BI](https://img.shields.io/badge/Power%20BI-Desktop%202.160-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Measures%20%26%20Time%20Intelligence-2E7D32?style=for-the-badge)
![PBIP](https://img.shields.io/badge/PBIP-TMDL%20%2B%20PBIR-1F3864?style=for-the-badge)

Two production-ready Power BI dashboards built from modelled star schemas, with
live data, DAX measures, and two contrasting design styles — a light retail theme
and a dark finance theme.

**Just download a `.pbix` file and open it in Power BI Desktop (free) — the dashboards load instantly with data.**

---

## Project 1 — Global E-commerce Sales & Customer Analytics 🌤️ Light theme

![E-commerce Executive Overview](01-ecommerce-sales/preview/desktop/Executive%20Overview.png)

**Pages:** Executive Overview · Customer Analytics · Product & Profitability

- $13.71M sales · $3.96M profit (28.9% margin) · 22,000 orders · +24.1% YoY · 4.2% return rate
- Electronics drives 41% of sales but has the lowest margin (24.1%); Beauty earns the best margin (41.6%) — the key profit lever
- Customer LTV tiering (Champions / Loyal / Regular / At Risk), discount-vs-margin analysis
- **Open:** [`01-ecommerce-sales/EcommerceSales.pbix`](01-ecommerce-sales/EcommerceSales.pbix) (1.22 MB)
- **Details:** [Project 1 README →](01-ecommerce-sales/README.md)

## Project 2 — Banking Loan Portfolio & Risk Analytics 🌙 Dark theme

![Banking Portfolio Overview](02-banking-loans/preview/desktop/Portfolio%20Overview.png)

**Pages:** Portfolio Overview · Risk & Defaults · Branch & Customer Performance

- $1.48B disbursed · 9,500 loans · 10.33% avg rate · 7.7% default rate · $58.3M NPL outstanding
- Credit band is the strongest risk separator: Poor (<620) defaults at 18.8% vs Excellent (740+) at 2.7%
- Home Loans dominate disbursement ($918M); Personal Loans carry the highest default rate (9.3%)
- **Open:** [`02-banking-loans/BankingLoans.pbix`](02-banking-loans/BankingLoans.pbix) (1.04 MB)
- **Details:** [Project 2 README →](02-banking-loans/README.md)

---

## Tech stack & skills demonstrated

- **Semantic modelling:** star schemas (fact + dimensions, date table, single-direction relationships)
- **DAX (57 measures total):** time intelligence (YoY/MTD/YTD, rolling 12M, cumulative), KPI design with `DIVIDE`, margin/risk ratios, rankings, LTV tiers
- **Power Query (M):** CSV ingestion with typed columns, header promotion, boolean/date conversions
- **Report design:** KPI cards, slicer-ready layouts, conclusion-first page structure, light + dark theming (custom theme palettes, page/container backgrounds)
- **Engineering:** datasets and PBIP projects (TMDL + PBIR text definitions) generated reproducibly with Python (`generate_projects.py`, `generate_pbip.py`), validated with Microsoft's PBIR validator, rendered and saved in Power BI Desktop

## Repository structure

```
power-bi-portfolio/
├── 01-ecommerce-sales/
│   ├── EcommerceSales.pbix            ← client-ready file (open this)
│   ├── EcommerceSales.pbip            ← source project (TMDL/PBIR text)
│   ├── data/                          Excel workbook + CSV tables
│   ├── dax_measures.dax               all measures, paste-ready
│   ├── BUILD_GUIDE.md                 step-by-step build documentation
│   └── preview/desktop/               real Power BI Desktop screenshots
├── 02-banking-loans/                  (same structure, dark theme)
├── generate_projects.py               regenerates the datasets + preview charts
└── generate_pbip.py                   regenerates the PBIP projects (banking = dark theme)
```

## How to open

1. Download the `.pbix` for the project you want and open it in **Power BI Desktop** (free from Microsoft) — data is embedded, everything works immediately.
2. Prefer editable source? Open the `.pbip` file instead. If you move the PBIP folder, update the single `DataFolder` parameter in `*.SemanticModel/definition/expressions.tmdl` to your local `data/` path, then refresh once in Desktop.
3. To publish online: in Desktop click **Publish**, sign in free at [app.powerbi.com](https://app.powerbi.com), and share the report link.

## Data note

All datasets are **simulated for portfolio demonstration** (seeded generation in `generate_projects.py`), modelled to behave like real-world sales/loan data — seasonality, growth trends, and credit-risk correlations included.

---

*Dashboards built end-to-end: data modelling → DAX → report design → Desktop verification. Open a `.pbix` above to explore them live.* 💼
