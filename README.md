# Power BI Freelance Portfolio — 2 Projects ✅ BUILT & VERIFIED

Both dashboards are **built, loaded with data, and saved by Power BI Desktop itself**.
Just double-click a `.pbix` file to open it — no building steps needed.

## Dashboard previews (real Power BI Desktop renders)

![E-commerce Sales dashboard](01-ecommerce-sales/preview/desktop/Executive%20Overview.png)

![Banking Loans dashboard](02-banking-loans/preview/desktop/Portfolio%20Overview.png)

| Project | Open this | Size |
|---|---|---|
| 1 · E-commerce Sales & Customer Analytics | `01-ecommerce-sales/EcommerceSales.pbix` | 1.22 MB |
| 2 · Banking Loan Portfolio & Risk | `02-banking-loans/BankingLoans.pbix` | 1.06 MB |

Each `.pbix` contains the full semantic model (star schema, 28–29 DAX measures,
relationships) and a 3-page report with live data. The matching `.pbip` project
folders (`*.Report/`, `*.SemanticModel/`) are also included — that's the
GitHub-friendly source version of the same dashboards (open `*.pbip` instead if
you want to edit TMDL/PBIR text files; if you move the PBIP folder, update the
single `DataFolder` parameter in `definition/expressions.tmdl`).

```
power-bi-portfolio/
├── 01-ecommerce-sales/
│   ├── EcommerceSales.pbix          ← START HERE (client-ready file)
│   ├── EcommerceSales.pbip + .Report/ + .SemanticModel/   (source project)
│   ├── data/                        workbook + CSVs the model was built from
│   ├── dax_measures.dax             all measures, paste-ready
│   ├── BUILD_GUIDE.md               how it was built / rebuild steps
│   └── preview/desktop/*.png        REAL Power BI Desktop screenshots (upload these!)
├── 02-banking-loans/                (same structure: BankingLoans.pbix …)
├── generate_projects.py             regenerates datasets + preview charts
└── generate_pbip.py                 regenerates the PBIP projects from data + DAX
```

## Two different design styles
- **E-commerce:** light theme — white cards, navy/teal charts (retail-friendly)
- **Banking:** dark executive theme — deep-navy background, gold KPI numbers, light-blue charts (finance boardroom feel)

## Verified numbers (seen live in Power BI Desktop)
- **E-commerce:** $14M sales ($13.71M exact), $4M profit, 22K orders, 4.2% returns,
  Electronics top category, North America top region, Beauty best margin (41.6%).
- **Banking:** $1bn disbursed ($1.48B exact), 9,500 loans, 10.33% avg rate, 7.7% defaults,
  Home Loans dominate disbursement, Poor credit band defaults 18.8% vs Excellent 2.7%.

## Publishing so clients can see it (pick any)
- **Power BI Service (free):** open the `.pbix` in Desktop → **Publish** → sign in free at
  app.powerbi.com → Share gives you a link + embed code for Upwork/Fiverr/LinkedIn.
- **Send the file:** attach the `.pbix` directly — clients open it in free Power BI Desktop.
- **GitHub:** push this folder (PBIP text files + preview/desktop screenshots read beautifully).
- **Behance/Dribbble:** upload `preview/desktop/*.png` as case-study images with the insights
  from each project's README.

## One small polish note
The table visuals on pages 2–3 show their first column wide; drag the column borders
in Desktop (or widen via Format > Column widths) if you want the measure columns
more prominent. Everything else — KPIs, charts, measures, relationships — is complete.

## One-page pitch you can copy into proposals
> "I build Power BI dashboards that turn raw Excel/CSV data into decision-ready reports —
> star-schema models, DAX KPIs (YoY/MTD, margins, risk rates), and clean executive pages.
> Recent work: an e-commerce sales & customer-LTV dashboard ($13.7M sales analysed,
> +24% YoY) and a banking loan-portfolio risk dashboard ($1.48B disbursed, default/NPL
> tracking by credit band). I can model your data, write the measures, and publish a
> shareable report link you can open anywhere. Happy to build your first page free as a sample."

## Regenerating
`pip install pandas numpy openpyxl matplotlib` → `python generate_projects.py` (data)
→ `python generate_pbip.py` (PBIP projects) → open `.pbip` in Desktop, Refresh, Save As `.pbix`.
