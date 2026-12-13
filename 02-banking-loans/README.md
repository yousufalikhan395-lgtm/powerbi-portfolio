# Project 2 — Banking Loan Portfolio & Risk Analytics

✅ **Built & verified in Power BI Desktop:** open **`BankingLoans.pbix`** (1.06 MB) — dashboard loads with live data ($1bn disbursed, 9,500 loans, 7.7% defaults). Real Desktop screenshots are in `preview/desktop/`. The `BUILD_GUIDE.md` below documents how it was built if you ever need to rebuild it.

A freelance-ready Power BI dashboard: star-schema model (5 tables), 20+ DAX measures
(risk KPIs, NPL, YoY disbursement, credit-band risk), 3 report pages.

## What's inside
| File | Purpose |
|---|---|
| `data/banking_loans_workbook.xlsx` | Import this ONE file in Power BI (5 sheets) |
| `data/*.csv` | Same tables as CSV (alternative import) |
| `dax_measures.dax` | Paste-ready measures with formats |
| `powerquery_M.txt` | Optional cleaning/query reference |
| `BUILD_GUIDE.md` | 30-min step-by-step (import → model → DAX → visuals → publish) |
| `preview/desktop/*.png` (real Desktop renders) | Finished-dashboard look — upload to Upwork/GitHub/Behance |

## Data (simulated, realistic — risk correlates with credit score by construction)
- `fact_loans`: 9,500 loans, Jan 2022–Dec 2025 — principal, rate, EMI, tenure, status, DPD, outstanding
- `dim_borrower`: 4,200 borrowers (occupation, credit score + band, region)
- `dim_branch`: 18 branches across 5 regions · `dim_loan_product`: 5 loan types · `dim_date`: 1,461 days

## Headline numbers (verify in your .pbix after building)
- Total disbursed **$1.48B**, loans **9,500**, avg loan **$156,244**, avg rate **10.3%**
- Disbursement YoY **+9.3%** (2025 vs 2024) · Default rate **7.7%** · NPL outstanding **$58.3M**
- Default by credit band: Poor 18.8% · Fair 11.4% · Good 5.7% · Excellent 2.7%
- Default by loan type: Personal 9.3% · Business 9.0% · Education 7.1% · Home 6.7% · Auto 5.8%
- Status mix: Active 7,572 · Closed 1,196 · Defaulted 732

## Skills this project proves to a client
Financial-services domain modelling · risk KPI design (default/NPL/late rates) ·
credit-band & vintage analysis · branch leaderboard with conditional formatting ·
DAX time intelligence · executive-ready formatting for a banking audience.
