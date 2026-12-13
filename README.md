# Power BI Portfolio — E-commerce & Banking Dashboards

![Power BI](https://img.shields.io/badge/Power%20BI-Desktop%202.160-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Measures%20%26%20Time%20Intelligence-2E7D32?style=for-the-badge)

Two production-ready Power BI dashboards with live data embedded — download a `.pbix`,
open it in Power BI Desktop (free), and explore. No setup needed.

---

## 🌤️ Project 1 — E-commerce Sales & Customer Analytics (light theme)

![E-commerce Executive Overview](01-ecommerce-sales/preview/desktop/Executive%20Overview.png)

**File:** [`01-ecommerce-sales/EcommerceSales.pbix`](01-ecommerce-sales/EcommerceSales.pbix) (1.22 MB) · **Data:** [`01-ecommerce-sales/data/`](01-ecommerce-sales/data/)

**Pages:** Executive Overview · Customer Analytics · Product & Profitability

- $13.71M sales · $3.96M profit (28.9% margin) · 22,000 orders · +24.1% YoY · 4.2% return rate
- Electronics = 41% of sales but lowest margin (24.1%); Beauty earns the best margin (41.6%) — the key profit lever
- Customer LTV tiering (Champions / Loyal / Regular / At Risk), discount-vs-margin analysis

![Customer Analytics](01-ecommerce-sales/preview/desktop/Customer%20Analytics.png)

![Product & Profitability](01-ecommerce-sales/preview/desktop/Product%20and%20Profitability.png)

## 🌙 Project 2 — Banking Loan Portfolio & Risk Analytics (dark theme)

![Banking Portfolio Overview](02-banking-loans/preview/desktop/Portfolio%20Overview.png)

**File:** [`02-banking-loans/BankingLoans.pbix`](02-banking-loans/BankingLoans.pbix) (1.04 MB) · **Data:** [`02-banking-loans/data/`](02-banking-loans/data/)

**Pages:** Portfolio Overview · Risk & Defaults · Branch & Customer Performance

- $1.48B disbursed · 9,500 loans · 10.33% avg rate · 7.7% default rate · $58.3M NPL outstanding
- Credit band separates risk sharply: Poor (<620) defaults at 18.8% vs Excellent (740+) at 2.7%
- Home Loans dominate disbursement ($918M); Personal Loans carry the highest default rate (9.3%)

![Risk and Defaults](02-banking-loans/preview/desktop/Risk%20and%20Defaults.png)

![Branch and Customer Performance](02-banking-loans/preview/desktop/Branch%20and%20Customer%20Performance.png)

---

## What's inside

```
power-bi-portfolio/
├── 01-ecommerce-sales/
│   ├── EcommerceSales.pbix      ← dashboard (open this)
│   ├── data/                    Excel workbook + CSV datasets
│   └── preview/desktop/         screenshots of all 3 pages
└── 02-banking-loans/
    ├── BankingLoans.pbix        ← dashboard (open this)
    ├── data/                    Excel workbook + CSV datasets
    └── preview/desktop/         screenshots of all 3 pages
```

Each `.pbix` contains the complete semantic model — star schema (fact + dimensions,
date table), 28–29 DAX measures (KPIs, YoY/MTD/YTD time intelligence, margin & risk
ratios, LTV tiers), and a 3-page report with live data.

## How to open / publish

1. Download a `.pbix` file and open it in **Power BI Desktop** (free from Microsoft) — everything works immediately.
2. To publish online: in Desktop click **Publish**, sign in free at [app.powerbi.com](https://app.powerbi.com), then share the report link.

## Data note

All datasets are **simulated for portfolio demonstration**, modelled to behave like
real-world data (seasonality, growth trends, credit-risk correlations).

---

*Dashboards built end-to-end: data modelling → DAX → report design → Desktop verification.* 💼
