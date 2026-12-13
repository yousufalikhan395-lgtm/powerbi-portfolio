"""
Generate two freelance-ready Power BI portfolio projects:
  1) Global E-commerce Sales & Customer Analytics (2023-2025)
  2) Banking Loan Portfolio & Risk Analytics (2022-2025)
Outputs per project: data/*.csv + *.xlsx (star schema), DAX, Power Query M,
build guide, README with real insights, and matplotlib preview dashboards.
Run: python generate_projects.py
"""
import os, textwrap
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

rng = np.random.default_rng(42)
ROOT = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(ROOT, "01-ecommerce-sales")
P2 = os.path.join(ROOT, "02-banking-loans")
for d in [P1, P2]:
    os.makedirs(os.path.join(d, "data"), exist_ok=True)
    os.makedirs(os.path.join(d, "preview"), exist_ok=True)

# ---------- helpers ----------
def make_date_dim(start, end):
    dates = pd.date_range(start, end, freq="D")
    df = pd.DataFrame({"Date": dates})
    df["Year"] = df["Date"].dt.year
    df["Quarter"] = "Q" + df["Date"].dt.quarter.astype(str)
    df["YearQuarter"] = df["Year"].astype(str) + " " + df["Quarter"]
    df["MonthNum"] = df["Date"].dt.month
    df["MonthName"] = df["Date"].dt.strftime("%b")
    df["YearMonth"] = df["Date"].dt.strftime("%Y-%m")
    df["DayOfWeek"] = df["Date"].dt.strftime("%a")
    df["IsWeekend"] = df["Date"].dt.dayofweek >= 5
    return df

def save_all(df_map, folder, xlsx_name):
    for name, df in df_map.items():
        df.to_csv(os.path.join(folder, "data", f"{name}.csv"), index=False)
    with pd.ExcelWriter(os.path.join(folder, "data", xlsx_name), engine="openpyxl") as w:
        for name, df in df_map.items():
            df.to_excel(w, sheet_name=name, index=False)
    print(folder, {k: len(v) for k, v in df_map.items()})

def style_ax(ax, title=None):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.25)
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold")
    if title: ax.tick_params(labelsize=9)

NAVY, TEAL, ORANGE, GREY, PURPLE = "#1f3864", "#0e7c7b", "#e67e22", "#7f8c8d", "#6c3483"
def new_fig(title, subtitle=""):
    fig, ax = plt.subplots(figsize=(16, 9)); fig.patch.set_facecolor("#f4f6f9"); ax.axis("off")
    fig.text(0.03, 0.94, title, fontsize=22, fontweight="bold", color=NAVY)
    fig.text(0.03, 0.905, subtitle, fontsize=11, color="#555555")
    fig.text(0.97, 0.03, "Power BI Portfolio Preview  •  Simulated data for demonstration", ha="right", fontsize=8, color="#888888")
    return fig

def sub_ax(fig, rect, title):
    ax = fig.add_axes(rect); style_ax(ax, title); ax.set_facecolor("white"); return ax

def kpi_cards(fig, cards):
    for i, (label, val, note) in enumerate(cards):
        ax = fig.add_axes([0.03 + i * 0.24, 0.78, 0.225, 0.10]); ax.axis("off"); ax.set_facecolor("white")
        ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor="white", edgecolor="#d5d8dc"))
        ax.text(0.06, 0.72, label.upper(), fontsize=9, color=TEAL, fontweight="bold", transform=ax.transAxes)
        ax.text(0.06, 0.38, val, fontsize=20, fontweight="bold", color=NAVY, transform=ax.transAxes)
        ax.text(0.06, 0.10, note, fontsize=8, color="#666666", transform=ax.transAxes)

money = FuncFormatter(lambda x, p: f"${x/1e6:.1f}M" if abs(x) >= 1e6 else f"${x:,.0f}")
pct = FuncFormatter(lambda x, p: f"{x:.0f}%")

# ============================================================
# PROJECT 1 — E-COMMERCE
# ============================================================
FIRST = ["Aarav","Maya","Liam","Sofia","Noah","Emma","Arjun","Priya","Lucas","Aisha","Ethan","Olivia","Kabir","Isabella","Rohan","Ananya","James","Meera","Oliver","Sara","Vikram","Neha","Daniel","Tara","Adam","Leah","Rahul","Zoya","Chris","Isha"]
LAST = ["Sharma","Patel","Smith","Garcia","Khan","Johnson","Brown","Wilson","Mehta","Taylor","Reddy","Anderson","Nair","Thomas","Gupta","White","Iyer","Harris","Kumar","Martin","Singh","Clark","Das","Lewis","Rao","Walker","Menon","Hall","Young","King"]
COUNTRIES = [("United States","North America",0.30),("India","APAC",0.20),("United Kingdom","Europe",0.12),("Germany","Europe",0.10),("United Arab Emirates","Middle East",0.08),("Canada","North America",0.08),("Australia","APAC",0.07),("Brazil","Latin America",0.05)]
SEGMENTS = [("Consumer",0.55),("Corporate",0.20),("Home Office",0.15),("Reseller",0.10)]
CHANNELS_ACQ = ["Organic","Paid Ads","Social Media","Referral","Email Campaign"]

def pick(pairs, n):
    labels = [p[0] for p in pairs]; w = np.array([p[-1] for p in pairs], float); w = w / w.sum()
    return rng.choice(labels, size=n, p=w)

n_cust = 600
country_region = {c: r for c, r, _ in COUNTRIES}
cust_country = pick([(c, r, w) for c, r, w in COUNTRIES], n_cust)
cust_segment = pick(SEGMENTS, n_cust)
CITIES = {"United States":["New York","Los Angeles","Chicago","Houston"],"India":["Mumbai","Delhi","Bengaluru","Hyderabad"],"United Kingdom":["London","Manchester","Birmingham"],"Germany":["Berlin","Munich","Hamburg"],"United Arab Emirates":["Dubai","Abu Dhabi"],"Canada":["Toronto","Vancouver","Montreal"],"Australia":["Sydney","Melbourne","Brisbane"],"Brazil":["São Paulo","Rio de Janeiro"]}
dim_customer1 = pd.DataFrame({
    "CustomerID": [f"CUST-{i:04d}" for i in range(1, n_cust+1)],
    "CustomerName": [f"{rng.choice(FIRST)} {rng.choice(LAST)}" for _ in range(n_cust)],
    "Gender": rng.choice(["Female","Male"], n_cust, p=[0.48,0.52]),
    "Age": np.clip(rng.normal(38, 12, n_cust), 18, 75).astype(int),
    "Segment": cust_segment,
    "Country": cust_country,
    "Region": [country_region[c] for c in cust_country],
    "City": [rng.choice(CITIES[c]) for c in cust_country],
    "AcquisitionChannel": rng.choice(CHANNELS_ACQ, n_cust),
    "CustomerSince": pd.to_datetime("2022-01-01") + pd.to_timedelta(rng.integers(0, 1000, n_cust), unit="D"),
})
dim_customer1["CustomerSince"] = dim_customer1["CustomerSince"].dt.strftime("%Y-%m-%d")

CATS = {
 "Electronics": (["Smartphones","Laptops","Audio","Wearables"], ["NovaTech","PixelCore","SoundWave"], (90,1100), 0.68),
 "Fashion": (["Clothing","Footwear","Accessories"], ["UrbanThread","VogueLine","StrideCo"], (25,220), 0.58),
 "Home & Living": (["Furniture","Kitchen","Decor"], ["CasaNest","Hearth&Co","ArtHaus"], (30,650), 0.60),
 "Beauty": (["Skincare","Personal Care","Fragrance"], ["GlowLab","PureSkin","AromaOne"], (15,140), 0.52),
 "Sports & Outdoors": (["Fitness","Outdoor","Cycling"], ["ActivePeak","TrailX","FitGear"], (30,380), 0.62),
}
prod_rows, pid = [], 1
for cat, (subs, brands, (lo,hi), cost_ratio) in CATS.items():
    for i in range(24):
        price = round(float(rng.uniform(lo, hi)), 2)
        prod_rows.append({"ProductID": f"PRD-{pid:03d}", "ProductName": f"{rng.choice(brands)} {rng.choice(subs)} {i+1:02d}",
                          "Category": cat, "SubCategory": rng.choice(subs), "Brand": rng.choice(brands),
                          "UnitCost": round(price*cost_ratio*rng.uniform(0.92,1.05),2), "ListPrice": price}); pid += 1
dim_product1 = pd.DataFrame(prod_rows)

# weighted dates: growth + Q4 spike
all_dates = pd.date_range("2023-01-01", "2025-12-31", freq="D")
wts = np.array([(0.75 if d.year==2023 else 1.0 if d.year==2024 else 1.22) * (1.5 if d.month in (11,12) else 1.15 if d.month in (6,7) else 1.0) for d in all_dates], float)
wts /= wts.sum()
N1 = 22000
order_dates = rng.choice(all_dates, size=N1, p=wts)
cust_idx = rng.integers(0, n_cust, N1)
# corporate/reseller buy more & larger baskets
seg_map = dict(zip(dim_customer1.CustomerID, dim_customer1.Segment))
prod_idx = rng.integers(0, len(dim_product1), N1)
quantities = np.where(rng.random(N1) < 0.15, rng.integers(3, 12, N1), rng.integers(1, 4, N1))
cat_lookup = dim_product1.set_index("ProductID")
chosen_prod = dim_product1.iloc[prod_idx]
discount = np.clip(rng.normal(0.12, 0.09, N1), 0, 0.35)
discount = np.where(chosen_prod.Category.values=="Fashion", np.clip(discount+0.07,0,0.4), discount)
unit_price = chosen_prod.ListPrice.values * (1-discount) * rng.uniform(0.97,1.03,N1)
unit_cost = chosen_prod.UnitCost.values
net_sales = np.round(quantities*unit_price, 2); cost_amt = np.round(quantities*unit_cost, 2)
CHANNELS = ["Online Store","Mobile App","Retail Store","Marketplace"]
chan_w = np.array([0.42,0.33,0.15,0.10])
fact_sales1 = pd.DataFrame({
    "OrderID": [f"ORD-{i:06d}" for i in range(1, N1+1)],
    "OrderDate": pd.to_datetime(order_dates).strftime("%Y-%m-%d"),
    "CustomerID": dim_customer1.CustomerID.values[cust_idx],
    "ProductID": chosen_prod.ProductID.values,
    "Region": dim_customer1.Region.values[cust_idx],
    "Channel": rng.choice(CHANNELS, N1, p=chan_w),
    "Quantity": quantities,
    "ListPrice": chosen_prod.ListPrice.values,
    "DiscountPct": np.round(discount,4),
    "UnitPrice": np.round(unit_price,2),
    "UnitCost": unit_cost,
    "NetSales": net_sales,
    "CostAmount": cost_amt,
    "Profit": np.round(net_sales-cost_amt,2),
    "TaxAmount": np.round(net_sales*0.08,2),
    "PaymentMethod": rng.choice(["Credit Card","Debit Card","UPI","Net Banking","Cash on Delivery"], N1, p=[0.38,0.24,0.18,0.12,0.08]),
    "IsReturn": rng.choice(["No","Yes"], N1, p=[0.96,0.04]),
})
dim_date1 = make_date_dim("2023-01-01", "2025-12-31")
p1 = {"dim_date": dim_date1, "dim_customer": dim_customer1, "dim_product": dim_product1, "fact_sales": fact_sales1}
save_all(p1, P1, "ecommerce_sales_workbook.xlsx")

# insights (real, from generated data)
fs = fact_sales1.copy(); fs["OrderDate"] = pd.to_datetime(fs["OrderDate"])
tot_sales, tot_profit = fs.NetSales.sum(), fs.Profit.sum()
margin = tot_profit/tot_sales*100; orders = fs.OrderID.nunique(); aov = tot_sales/orders
y24 = fs[fs.OrderDate.dt.year==2024].NetSales.sum(); y25 = fs[fs.OrderDate.dt.year==2025].NetSales.sum()
yoy = (y25-y24)/y24*100
by_cat = fs.merge(dim_product1[["ProductID","Category"]], on="ProductID").groupby("Category").NetSales.sum().sort_values(ascending=False)
by_region = fs.groupby("Region").NetSales.sum().sort_values(ascending=False)
ret_rate = (fs.IsReturn=="Yes").mean()*100
print(f"P1 sales=${tot_sales:,.0f} profit=${tot_profit:,.0f} margin={margin:.1f}% orders={orders:,} AOV=${aov:,.0f} YoY={yoy:.1f}% returns={ret_rate:.1f}%")
print(" topcat", by_cat.index[0], by_cat.iloc[0]); print(" topregion", by_region.index[0])

# RFM for preview page 2
cust_agg = fs.groupby("CustomerID").agg(Recency=("OrderDate", lambda s: (fs.OrderDate.max()-s.max()).days),
    Frequency=("OrderID","nunique"), Monetary=("NetSales","sum")).reset_index()
cust_agg["SegmentRFM"] = np.where(cust_agg.Monetary >= cust_agg.Monetary.quantile(0.9), "Champions",
    np.where(cust_agg.Monetary >= cust_agg.Monetary.quantile(0.7), "Loyal Customers",
    np.where(cust_agg.Frequency >= 8, "Potential Loyalists", "Needs Attention")))
rfm = cust_agg.groupby("SegmentRFM").Monetary.agg(["count","sum"]).sort_values("sum", ascending=False)
top_cust = cust_agg.merge(dim_customer1[["CustomerID","CustomerName"]], on="CustomerID").nlargest(10,"Monetary")

# --- P1 previews ---
fig = new_fig("Global E-commerce — Executive Overview", "Sales, profit & orders  •  Jan 2023 – Dec 2025  •  Page 1 of 3")
kpi_cards(fig, [("Total Sales", f"${tot_sales/1e6:.1f}M", f"{yoy:+.1f}% YoY (2025 vs 2024)"), ("Total Profit", f"${tot_profit/1e6:.1f}M", f"{margin:.1f}% margin"),
                ("Orders / AOV", f"{orders:,}", f"${aov:,.0f} avg order value"), ("Return Rate", f"{ret_rate:.1f}%", f"{(fs.IsReturn=='Yes').sum():,} returned orders")])
monthly = fs.set_index("OrderDate").resample("ME").NetSales.sum()
ax = sub_ax(fig, [0.055,0.18,0.50,0.52], "Monthly Sales Trend"); ax.plot(monthly.index, monthly.values, color=TEAL, lw=2.2); ax.fill_between(monthly.index, monthly.values, alpha=0.15, color=TEAL); ax.yaxis.set_major_formatter(money); ax.tick_params(axis="x", rotation=45)
ax = sub_ax(fig, [0.60,0.42,0.38,0.28], "Sales by Category"); ax.barh(by_cat.index[::-1], by_cat.values[::-1], color=[NAVY,TEAL,ORANGE,PURPLE,GREY]); ax.xaxis.set_major_formatter(money)
ax = sub_ax(fig, [0.60,0.08,0.38,0.26], "Sales by Region"); ax.barh(by_region.index[::-1], by_region.values[::-1], color=TEAL); ax.xaxis.set_major_formatter(money)
fig.savefig(os.path.join(P1,"preview","page1_executive_overview.png"), dpi=150); plt.close(fig)

fig = new_fig("Customer Analytics", "Who buys, how often, and what they are worth  •  Page 2 of 3")
seg_sales = fs.merge(dim_customer1[["CustomerID","Segment"]], on="CustomerID").groupby("Segment").NetSales.sum().sort_values(ascending=False)
ax = sub_ax(fig, [0.055,0.45,0.42,0.30], "Sales by Customer Segment"); ax.bar(seg_sales.index, seg_sales.values, color=NAVY); ax.yaxis.set_major_formatter(money); ax.tick_params(axis="x", rotation=20)
ax = sub_ax(fig, [0.54,0.45,0.44,0.30], "Revenue by RFM Segment"); ax.bar(rfm.index, rfm["sum"].values, color=ORANGE); ax.yaxis.set_major_formatter(money); ax.tick_params(axis="x", rotation=15)
ax = sub_ax(fig, [0.055,0.08,0.53,0.30], "Top 10 Customers by Lifetime Value"); ax.barh(top_cust.CustomerName[::-1], top_cust.Monetary[::-1], color=TEAL); ax.xaxis.set_major_formatter(money)
acq = fs.merge(dim_customer1[["CustomerID","AcquisitionChannel"]], on="CustomerID").groupby("AcquisitionChannel").NetSales.sum().sort_values()
ax = sub_ax(fig, [0.65,0.08,0.33,0.30], "Sales by Acquisition Channel"); ax.barh(acq.index, acq.values, color=PURPLE); ax.xaxis.set_major_formatter(money)
fig.savefig(os.path.join(P1,"preview","page2_customer_analytics.png"), dpi=150); plt.close(fig)

fig = new_fig("Product & Profitability", "Margin, discount impact and best sellers  •  Page 3 of 3")
pm = fs.merge(dim_product1[["ProductID","Category"]], on="ProductID").groupby("Category").agg(S=("NetSales","sum"), P=("Profit","sum")); pm["M"]=pm.P/pm.S*100
ax = sub_ax(fig, [0.055,0.45,0.42,0.30], "Profit Margin % by Category"); ax.bar(pm.index, pm.M.values, color=TEAL); ax.yaxis.set_major_formatter(pct); ax.tick_params(axis="x", rotation=20)
fs["DiscBucket"] = pd.cut(fs.DiscountPct, [0,0.05,0.15,0.25,1.01], labels=["0-5%","5-15%","15-25%","25%+"])
db = fs.groupby("DiscBucket", observed=True).apply(lambda g: g.Profit.sum()/g.NetSales.sum()*100, include_groups=False)
ax = sub_ax(fig, [0.54,0.45,0.44,0.30], "Margin % by Discount Bucket"); ax.bar(db.index.astype(str), db.values, color=ORANGE); ax.yaxis.set_major_formatter(pct)
prod_agg = fs.groupby("ProductID").agg(S=("NetSales","sum"), Q=("Quantity","sum"), P=("Profit","sum")).reset_index().merge(dim_product1[["ProductID","ProductName","ListPrice"]], on="ProductID")
ax = sub_ax(fig, [0.055,0.08,0.53,0.30], "Price vs Units Sold (bubble = profit)"); ax.scatter(prod_agg.ListPrice, prod_agg.Q, s=prod_agg.P/prod_agg.P.max()*250, c=NAVY, alpha=0.55); ax.set_xlabel("List Price ($)"); ax.set_ylabel("Units Sold")
top_p = prod_agg.nlargest(8,"S").sort_values("S")
ax = sub_ax(fig, [0.65,0.08,0.33,0.30], "Top 8 Products by Sales"); ax.barh(top_p.ProductName.str.slice(0,28), top_p.S.values, color=PURPLE); ax.xaxis.set_major_formatter(money)
fig.savefig(os.path.join(P1,"preview","page3_product_profitability.png"), dpi=150); plt.close(fig)

# ============================================================
# PROJECT 2 — BANKING LOANS
# ============================================================
REGIONS_B = ["North","South","East","West","Central"]
CITIES_B = {"North":["Delhi","Lucknow","Jaipur"],"South":["Chennai","Hyderabad","Bengaluru"],"East":["Kolkata","Patna","Bhubaneswar"],"West":["Mumbai","Pune","Ahmedabad"],"Central":["Indore","Bhopal","Nagpur"]}
branch_rows = []
for i in range(18):
    r = REGIONS_B[i % 5]
    branch_rows.append({"BranchID": f"BR-{i+1:02d}", "BranchName": f"{rng.choice(CITIES_B[r])} {'Main' if i%3==0 else 'Branch'} {i+1:02d}",
                        "Region": r, "City": rng.choice(CITIES_B[r]), "BranchManager": f"{rng.choice(FIRST)} {rng.choice(LAST)}",
                        "BranchOpened": int(rng.integers(2005, 2021))})
dim_branch = pd.DataFrame(branch_rows)

n_borrow = 4200
scores = np.clip(rng.normal(705, 70, n_borrow), 520, 860).astype(int)
def band(s): return "Poor (<620)" if s<620 else "Fair (620-679)" if s<680 else "Good (680-739)" if s<740 else "Excellent (740+)"
dim_borrower = pd.DataFrame({
    "CustomerID": [f"BOR-{i:04d}" for i in range(1, n_borrow+1)],
    "CustomerName": [f"{rng.choice(FIRST)} {rng.choice(LAST)}" for _ in range(n_borrow)],
    "Age": np.clip(rng.normal(41, 12, n_borrow), 19, 78).astype(int),
    "Gender": rng.choice(["Female","Male"], n_borrow, p=[0.42,0.58]),
    "Occupation": rng.choice(["Salaried","Self-Employed","Professional","Business Owner","Retired"], n_borrow, p=[0.42,0.22,0.16,0.14,0.06]),
    "Education": rng.choice(["Graduate","Post-Graduate","High School","Diploma"], n_borrow, p=[0.45,0.28,0.17,0.10]),
    "Region": rng.choice(REGIONS_B, n_borrow),
    "CreditScore": scores,
    "CreditBand": [band(s) for s in scores],
    "CustomerSince": (pd.to_datetime("2018-01-01") + pd.to_timedelta(rng.integers(0, 2000, n_borrow), unit="D")).strftime("%Y-%m-%d"),
})

LOAN_TYPES = {
 "Home Loan":      dict(w=0.28, principal=(80000,600000), tenure=(180,360), base=7.5),
 "Personal Loan":  dict(w=0.24, principal=(3000,35000),   tenure=(12,60),   base=12.5),
 "Auto Loan":      dict(w=0.18, principal=(8000,60000),   tenure=(12,72),   base=9.5),
 "Business Loan":  dict(w=0.22, principal=(20000,400000), tenure=(24,84),   base=11.0),
 "Education Loan": dict(w=0.08, principal=(5000,80000),   tenure=(12,84),   base=8.5),
}
dim_loan_product = pd.DataFrame([{"LoanType": k, "TypicalTenureMonths": f"{v['tenure'][0]}-{v['tenure'][1]}",
    "BaseInterestRatePct": v["base"], "PrincipalRange": f"${v['principal'][0]:,} - ${v['principal'][1]:,}"} for k,v in LOAN_TYPES.items()])

N2 = 9500
dates2_all = pd.date_range("2022-01-01","2025-12-31", freq="D")
w2 = np.array([0.80 if d.year==2022 else 0.95 if d.year==2023 else 1.08 if d.year==2024 else 1.18 for d in dates2_all], float); w2/=w2.sum()
issue_dates = rng.choice(dates2_all, size=N2, p=w2)
borrow_idx = rng.integers(0, n_borrow, N2)
borrower_scores = scores[borrow_idx]
loan_type_names = list(LOAN_TYPES.keys()); loan_w = np.array([LOAN_TYPES[k]["w"] for k in loan_type_names])
chosen_lt = rng.choice(loan_type_names, size=N2, p=loan_w)
principal = np.array([rng.uniform(LOAN_TYPES[t]["principal"][0], LOAN_TYPES[t]["principal"][1]) for t in chosen_lt])
tenure = np.array([int(rng.integers(LOAN_TYPES[t]["tenure"][0], LOAN_TYPES[t]["tenure"][1]+1)) for t in chosen_lt])
rate = np.array([LOAN_TYPES[t]["base"] + (750-s)/100*0.9 for t,s in zip(chosen_lt, borrower_scores)]) + rng.normal(0,0.6,N2)
rate = np.clip(rate, 6.0, 23.0)
r_m = rate/1200
emi = principal * r_m / (1-(1+r_m)**-tenure)
def def_prob(s, t):
    p = 0.18 if s<620 else 0.10 if s<680 else 0.045 if s<740 else 0.018
    if t=="Business Loan": p += 0.03
    if t=="Personal Loan": p += 0.02
    return p
is_default = np.array([rng.random() < def_prob(s,t) for s,t in zip(borrower_scores, chosen_lt)])
def status(i):
    if is_default[i]: return "Defaulted"
    age_m = (pd.Timestamp("2025-12-31") - pd.Timestamp(issue_dates[i])).days // 30
    if age_m < tenure[i]: return "Active"
    return "Closed"
status_arr = np.array([status(i) for i in range(N2)])
late = (status_arr=="Active") & (rng.random(N2) < 0.09)
outstanding = np.where(status_arr=="Defaulted", principal*rng.uniform(0.25,0.8,N2),
                np.where(status_arr=="Active", principal*rng.uniform(0.4,0.95,N2), 0))
fact_loans = pd.DataFrame({
    "LoanID": [f"LN-{i:05d}" for i in range(1, N2+1)],
    "IssueDate": pd.to_datetime(issue_dates).strftime("%Y-%m-%d"),
    "CustomerID": dim_borrower.CustomerID.values[borrow_idx],
    "BranchID": rng.choice(dim_branch.BranchID.values, N2),
    "LoanType": chosen_lt,
    "Principal": np.round(principal,2),
    "InterestRatePct": np.round(rate,2),
    "TenureMonths": tenure,
    "MonthlyEMI": np.round(emi,2),
    "TotalRepayable": np.round(emi*tenure,2),
    "InterestIncome": np.round(emi*tenure-principal,2),
    "CreditScoreAtIssue": borrower_scores,
    "Collateral": rng.choice(["Property","Vehicle","None - Unsecured","Business Assets","Education Guarantee"], N2),
    "Purpose": rng.choice(["Home Purchase","Debt Consolidation","Vehicle Purchase","Business Expansion","Higher Education","Refinance","Medical"], N2),
    "LoanStatus": status_arr,
    "IsDefault": np.where(is_default, "Yes", "No"),
    "IsLate": np.where(late, "Yes", "No"),
    "DaysPastDue": np.where(late, rng.integers(1,91,N2), np.where(is_default, rng.integers(91,720,N2), 0)),
    "OutstandingPrincipal": np.round(outstanding,2),
})
dim_date2 = make_date_dim("2022-01-01", "2025-12-31")
p2 = {"dim_date": dim_date2, "dim_borrower": dim_borrower, "dim_branch": dim_branch, "dim_loan_product": dim_loan_product, "fact_loans": fact_loans}
save_all(p2, P2, "banking_loans_workbook.xlsx")

fl = fact_loans.copy(); fl["IssueDate"] = pd.to_datetime(fl["IssueDate"])
tot_disb = fl.Principal.sum(); n_loans = len(fl); def_rate = (fl.IsDefault=="Yes").mean()*100
avg_loan = fl.Principal.mean(); avg_rate = fl.InterestRatePct.mean()
npl = fl.loc[fl.IsDefault=="Yes","OutstandingPrincipal"].sum()
by_type = fl.groupby("LoanType").agg(N=("LoanID","count"), P=("Principal","sum"), D=("IsDefault", lambda s:(s=="Yes").mean()*100)).sort_values("P", ascending=False)
by_band = fl.merge(dim_borrower[["CustomerID","CreditBand"]], on="CustomerID").groupby("CreditBand").agg(N=("LoanID","count"), D=("IsDefault", lambda s:(s=="Yes").mean()*100))
y24d = fl[fl.IssueDate.dt.year==2024].Principal.sum(); y25d = fl[fl.IssueDate.dt.year==2025].Principal.sum()
yoy2 = (y25d-y24d)/y24d*100
print(f"P2 disbursed=${tot_disb:,.0f} loans={n_loans:,} default={def_rate:.1f}% avg=${avg_loan:,.0f} rate={avg_rate:.1f}% NPL=${npl:,.0f} YoY={yoy2:.1f}%")
print(by_type); print(by_band)

# --- P2 previews ---
fig = new_fig("Banking Loan Portfolio — Overview", "Disbursement, yield & portfolio health  •  Jan 2022 – Dec 2025  •  Page 1 of 3")
kpi_cards(fig, [("Total Disbursed", f"${tot_disb/1e9:.2f}B", f"{yoy2:+.1f}% YoY disbursement"), ("Loans Issued", f"{n_loans:,}", f"avg ${avg_loan:,.0f} per loan"),
                ("Avg Interest Rate", f"{avg_rate:.1f}%", "portfolio yield driver"), ("Default Rate", f"{def_rate:.1f}%", f"${npl/1e6:.0f}M outstanding (NPL)")])
monthly2 = fl.set_index("IssueDate").resample("ME").Principal.sum()
ax = sub_ax(fig, [0.055,0.18,0.50,0.52], "Monthly Disbursement Trend"); ax.plot(monthly2.index, monthly2.values, color=TEAL, lw=2.2); ax.fill_between(monthly2.index, monthly2.values, alpha=0.15, color=TEAL); ax.yaxis.set_major_formatter(money); ax.tick_params(axis="x", rotation=45)
ax = sub_ax(fig, [0.60,0.42,0.38,0.28], "Disbursement by Loan Type"); ax.barh(by_type.index[::-1], by_type.P.values[::-1], color=[NAVY,TEAL,ORANGE,PURPLE,GREY]); ax.xaxis.set_major_formatter(money)
status_counts = fl.LoanStatus.value_counts()
ax = sub_ax(fig, [0.60,0.08,0.38,0.26], "Loans by Status"); ax.bar(status_counts.index, status_counts.values, color=NAVY); ax.tick_params(axis="x", rotation=15)
fig.savefig(os.path.join(P2,"preview","page1_portfolio_overview.png"), dpi=150); plt.close(fig)

fig = new_fig("Risk & Defaults", "Where credit risk concentrates  •  Page 2 of 3")
order = ["Poor (<620)","Fair (620-679)","Good (680-739)","Excellent (740+)"]
bb = by_band.reindex([o for o in order if o in by_band.index])
ax = sub_ax(fig, [0.055,0.45,0.42,0.30], "Default Rate % by Credit Band"); ax.bar(bb.index, bb.D.values, color="#c0392b"); ax.yaxis.set_major_formatter(pct); ax.tick_params(axis="x", rotation=20)
ax = sub_ax(fig, [0.54,0.45,0.44,0.30], "Default Rate % by Loan Type"); ax.bar(by_type.index, by_type.D.values, color=ORANGE); ax.yaxis.set_major_formatter(pct); ax.tick_params(axis="x", rotation=20)
sample = fl.sample(1200, random_state=1)
ax = sub_ax(fig, [0.055,0.08,0.53,0.30], "Interest Rate vs Principal (red = default)"); ax.scatter(sample.Principal, sample.InterestRatePct, c=np.where(sample.IsDefault=="Yes","#c0392b","#0e7c7b"), alpha=0.55, s=18); ax.set_xlabel("Principal ($)"); ax.set_ylabel("Interest Rate (%)")
vint = fl.assign(YM=fl.IssueDate.dt.strftime("%Y")).groupby("YM").agg(N=("LoanID","count"), D=("IsDefault", lambda s:(s=="Yes").mean()*100))
ax = sub_ax(fig, [0.65,0.08,0.33,0.30], "Vintage: Default % by Issue Year"); ax.bar(vint.index.astype(str), vint.D.values, color=PURPLE); ax.yaxis.set_major_formatter(pct)
fig.savefig(os.path.join(P2,"preview","page2_risk_defaults.png"), dpi=150); plt.close(fig)

fig = new_fig("Branch & Customer Performance", "Distribution network and borrower mix  •  Page 3 of 3")
br = fl.groupby("BranchID").agg(N=("LoanID","count"), P=("Principal","sum"), D=("IsDefault", lambda s:(s=="Yes").mean()*100)).sort_values("P", ascending=False).head(10)
ax = sub_ax(fig, [0.04,0.45,0.55,0.30], "Top 10 Branches by Disbursement"); ax.barh(br.index[::-1], br.P.values[::-1], color=NAVY); ax.xaxis.set_major_formatter(money)
occ = fl.merge(dim_borrower[["CustomerID","Occupation"]], on="CustomerID").groupby("Occupation").agg(N=("LoanID","count"), D=("IsDefault", lambda s:(s=="Yes").mean()*100)).sort_values("N")
ax = sub_ax(fig, [0.65,0.45,0.33,0.30], "Loans by Occupation"); ax.barh(occ.index, occ.N.values, color=TEAL)
reg = fl.merge(dim_branch[["BranchID","Region"]], on="BranchID").groupby("Region").agg(P=("Principal","sum"), D=("IsDefault", lambda s:(s=="Yes").mean()*100)).sort_values("P", ascending=False)
ax = sub_ax(fig, [0.055,0.08,0.42,0.30], "Disbursement by Region"); ax.bar(reg.index, reg.P.values, color=ORANGE); ax.yaxis.set_major_formatter(money)
ax = sub_ax(fig, [0.54,0.08,0.44,0.30], "Default Rate % by Region"); ax.bar(reg.index, reg.D.values, color="#c0392b"); ax.yaxis.set_major_formatter(pct)
fig.savefig(os.path.join(P2,"preview","page3_branch_customer.png"), dpi=150); plt.close(fig)

# ---------- store stats for docs ----------
stats = dict(p1_sales=tot_sales, p1_profit=tot_profit, p1_margin=margin, p1_orders=orders, p1_aov=aov, p1_yoy=yoy,
             p1_topcat=by_cat.index[0], p1_topcat_val=by_cat.iloc[0], p1_topregion=by_region.index[0], p1_topregion_val=by_region.iloc[0],
             p1_ret=ret_rate, p2_disb=tot_disb, p2_loans=n_loans, p2_def=def_rate, p2_avg=avg_loan, p2_rate=avg_rate, p2_npl=npl, p2_yoy=yoy2)
import json
with open(os.path.join(ROOT, "stats.json"), "w") as f: json.dump(stats, f, indent=2, default=float)
print("DONE stats:", stats)
