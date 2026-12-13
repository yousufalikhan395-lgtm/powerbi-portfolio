# Project 2 — Build Guide (30 minutes in Power BI Desktop)

Final design you are recreating: see `preview/desktop/*.png` (real Desktop renders).
Data file to import: `data/banking_loans_workbook.xlsx` (5 sheets = 5 tables).

## 1. Import data (3 min)
1. Open Power BI Desktop → **Home > Get Data > Excel workbook** → `banking_loans_workbook.xlsx`.
2. Navigator → tick all 5 sheets → **Load**.
3. Model view — set these relationships if not auto-detected (Many-to-one `*:1`, Single cross-filter):

```
dim_borrower[CustomerID]    ──1:*── fact_loans[CustomerID]
dim_branch[BranchID]        ──1:*── fact_loans[BranchID]
dim_date[Date]              ──1:*── fact_loans[IssueDate]
dim_loan_product[LoanType]  ──1:*── fact_loans[LoanType]
```
Hide ID keys on dimensions.

## 2. Types & date table (3 min)
1. `fact_loans[IssueDate]`, `dim_date[Date]`, `dim_borrower[CustomerSince]` → **Date**.
2. Select `dim_date` → **Table tools > Mark as date table** → `Date`. ⚠️ Required for YoY/MTD measures.
3. Optional hygiene in **Transform data**: trim text, remove duplicates on `LoanID` (see `powerquery_M.txt`).

## 3. DAX measures (10 min)
Open `dax_measures.dax`, paste one at a time via **Modeling > New measure**, apply formats noted in comments. Groups: Core KPIs, Risk KPIs, Time Intelligence, Mix/Share, Borrower/Credit.

## 4. Build the 3 report pages (15 min)
Canvas **16:9**. Slicers right side of each page: Year (`dim_date`), Region (`dim_branch`), Loan Type, Credit Band (`dim_borrower`).

**Page 1 — Portfolio Overview** (`preview/desktop/Portfolio Overview.png`)
- 4 Cards: `Total Disbursed`, `Loans Issued`, `Avg Interest Rate %`, `Default Rate %`
- Line/Area: Axis `dim_date[YearMonth]`, Values `Total Disbursed`
- Horizontal bar: `fact_loans[LoanType]` → `Total Disbursed`
- Column: `fact_loans[LoanStatus]` → loan count (use a `Loan Count by Status` via COUNTROWS visual or just Loans Issued with status on axis of a table visual)

**Page 2 — Risk & Defaults** (`preview/desktop/Risk and Defaults.png`)
- Bar: `dim_borrower[CreditBand]` → `Default Rate %` (add conditional formatting data bars)
- Bar: `fact_loans[LoanType]` → `Default Rate %`
- Scatter: X `Principal`, Y `InterestRatePct`, Legend `IsDefault`, Size `Loans Issued`
- Column: `dim_date[Year]` → `Default Rate %` (vintage view)

**Page 3 — Branch & Customer** (`preview/desktop/Branch and Customer Performance.png`)
- Table: `BranchName`, `Total Disbursed`, `Loans Issued`, `Default Rate %` — sort by Disbursed desc, Top 10 via visual filter
- Bar: `dim_borrower[Occupation]` → `Loans Issued`
- Bar: `dim_branch[Region]` → `Total Disbursed`
- Bar: `dim_branch[Region]` → `Default Rate %`

## 5. Format like a pro (5 min)
- Page background light grey, visuals white, `Plain` style preset.
- Theme: navy `#1F3864`, teal `#0E7C7B`, orange `#E67E22`, risk red `#C0392B` for default visuals.
- Titles on every visual; page title text box "Banking Loan Portfolio — Overview" etc.
- Optional but hire-winning: **Insert > Buttons > Blank** page-nav buttons (Page 1 ↔ 2 ↔ 3), and conditional formatting (colour scales) on the Page 3 branch table's Default Rate column.

## 6. Save & publish (2 min)
1. **File > Save as** → `02_banking_loans_dashboard.pbix`
2. Publish free at app.powerbi.com (Publish button) for a shareable link. Full publish/portfolio instructions in `../README.md`.

## Key insights to write under the dashboard / in your proposal
- Portfolio disbursed **$1.48B across 9,500 loans (avg $156,244, avg rate 10.3%)**, disbursement **+9.3% YoY**.
- **Home Loans dominate disbursement ($918M, 62%)**; Personal Loans are small ($44M) but carry the **highest default rate (9.3%)** — same for Business Loans (9.0%).
- Credit band is the strongest risk separator: **Poor (<620) defaults at 18.8% vs Excellent (740+) at 2.7%** — recommend tightening Poor-band limits or pricing +150–200 bps.
- Overall **default rate 7.7%**, NPL outstanding **$58.3M**; 732 loans defaulted, 7,572 still active.
- Use Page 3 branch table in proposals: it instantly shows top disbursers *and* whether growth came with risk.
