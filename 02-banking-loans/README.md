# Project 2 — Banking Loan Portfolio & Risk Analytics

Dark executive-themed Power BI dashboard (deep-navy background, gold KPIs, light-blue charts)
covering loan disbursement, credit risk, and branch performance across 9,500 loans (Jan 2022 – Dec 2025).

![Portfolio Overview](preview/desktop/Portfolio%20Overview.png)

**▶ Open it:** download [`BankingLoans.pbix`](BankingLoans.pbix) (1.04 MB) and open in Power BI Desktop — data embedded, works instantly.
Source version: `BankingLoans.pbip` (TMDL/PBIR text project).

## Pages
1. **Portfolio Overview** — KPI cards (disbursed, loans, avg rate, default rate), disbursement trend, by loan type & status
2. **Risk & Defaults** — default rate by credit band / loan type / vintage year, loan-type risk table
3. **Branch & Customer Performance** — disbursement by region, loans by occupation, branch leaderboard table

## Key insights
- Portfolio disbursed **$1.48B** (avg $156,244/loan, 10.3% avg rate), disbursement **+9.3% YoY**
- **Home Loans dominate ($918M, 62%)**; Personal Loans are small but riskiest (**9.3% defaults**), Business Loans 9.0%
- Credit band separates risk sharply: **Poor (<620) 18.8% defaults vs Excellent (740+) 2.7%** — tighten Poor-band limits or add pricing premium
- Overall default rate **7.7%**, NPL outstanding **$58.3M** (732 defaulted loans, 7,572 active)

## Verified numbers (Power BI Desktop)
| Metric | Value |
|---|---|
| Total disbursed | $1.48B |
| Loans issued / avg loan | 9,500 / $156,244 |
| Avg interest rate | 10.33% |
| Default rate / NPL | 7.7% / $58.3M |
| Disbursement YoY | +9.3% |

Default by credit band: Poor 18.8% · Fair 11.4% · Good 5.7% · Excellent 2.7%
Default by loan type: Personal 9.3% · Business 9.0% · Education 7.1% · Home 6.7% · Auto 5.8%

## Model & data (simulated — risk correlates with credit score by construction)
- `fact_loans`: 9,500 loans — principal, rate, EMI, tenure, status, days-past-due, outstanding
- `dim_borrower`: 4,200 borrowers (occupation, credit score + band, region)
- `dim_branch`: 18 branches / 5 regions · `dim_loan_product`: 5 loan types · `dim_date`: 1,461 days (2022–2025)

## Skills demonstrated
Financial-services domain modelling · risk KPI design (default/NPL/late rates) · credit-band & vintage analysis · branch leaderboard · DAX time intelligence · dark-theme executive reporting

## Files
| File | Purpose |
|---|---|
| `BankingLoans.pbix` | Finished dashboard (dark theme) — open this |
| `BankingLoans.pbip` + `*.Report/` + `*.SemanticModel/` | Editable source project (PBIR/TMDL) |
| `data/banking_loans_workbook.xlsx` + `data/*.csv` | Modelled datasets (Excel import or CSV partitions) |
| `dax_measures.dax` | 28 measures, paste-ready with formats |
| `powerquery_M.txt` | Power Query cleaning reference |
| `BUILD_GUIDE.md` | Step-by-step build documentation |
| `preview/desktop/*.png` | Real Power BI Desktop renders of all 3 pages |
