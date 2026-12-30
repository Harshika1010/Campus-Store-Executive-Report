from pathlib import Path
import csv
from collections import defaultdict
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
with (ROOT/"data"/"sales.csv").open(newline="",encoding="utf-8") as f:
    sales=list(csv.DictReader(f))
for r in sales:
    r["quantity"]=int(r["quantity"]); r["unit_price_inr"]=int(r["unit_price_inr"])
    r["revenue"]=r["quantity"]*r["unit_price_inr"]
assert len(sales)>=30
assert len({r["order_date"] for r in sales})>=7
assert len({r["category"] for r in sales})>=3
assert len({r["region"] for r in sales})>=2

cat=defaultdict(int); day=defaultdict(int); region=defaultdict(list)
for r in sales:
    cat[r["category"]]+=r["revenue"]; day[r["order_date"]]+=r["revenue"]; region[r["region"]].append(r["revenue"])
total=sum(r["revenue"] for r in sales); qty=sum(r["quantity"] for r in sales)
out=ROOT/"charts"; out.mkdir(exist_ok=True)

plt.figure(figsize=(8,5)); plt.bar(cat.keys(),cat.values()); plt.title("Revenue by Product Category"); plt.xlabel("Category"); plt.ylabel("Revenue (INR)"); plt.xticks(rotation=12,ha="right"); plt.tight_layout(); plt.savefig(out/"category_revenue.png",dpi=150); plt.close()
dates=sorted(day)
plt.figure(figsize=(9,5)); plt.plot(dates,[day[d] for d in dates],marker="o"); plt.title("Daily Revenue"); plt.xlabel("Date"); plt.ylabel("Revenue (INR)"); plt.xticks(rotation=35,ha="right"); plt.tight_layout(); plt.savefig(out/"daily_revenue.png",dpi=150); plt.close()
values=[r["revenue"] for r in sales]
plt.figure(figsize=(8,5)); plt.hist(values,bins=8,edgecolor="black"); plt.title("Order Revenue Distribution"); plt.xlabel("Order Revenue (INR)"); plt.ylabel("Number of Orders"); plt.tight_layout(); plt.savefig(out/"order_revenue_distribution.png",dpi=150); plt.close()
regs=sorted(region)
plt.figure(figsize=(8,5)); plt.boxplot([region[x] for x in regs],labels=regs); plt.title("Comparison of Regional Order Values"); plt.xlabel("Region"); plt.ylabel("Order Revenue (INR)"); plt.tight_layout(); plt.savefig(out/"regional_order_values.png",dpi=150); plt.close()

catrows="\\n".join(f"| {k} | ₹{v:,.0f} |" for k,v in sorted(cat.items(),key=lambda x:x[1],reverse=True))
dayrows="\\n".join(f"| {d} | ₹{day[d]:,.0f} |" for d in dates)
regrows="\\n".join(f"| {x} | {len(region[x])} | ₹{sum(region[x]):,.0f} | ₹{sum(region[x])/len(region[x]):,.2f} |" for x in regs)
topcat=max(cat,key=cat.get); topday=max(day,key=day.get); topreg=max(regs,key=lambda x:sum(region[x]))
report=f"""# Executive Report for a Campus Store — Week 03

## Executive summary
This analysis covers **{len(sales)} synthetic orders** over **{len(dates)} dates**, three categories and two regions.

- Total revenue: **₹{total:,.0f}**
- Total units sold: **{qty}**
- Number of orders: **{len(sales)}**
- Average order value: **₹{total/len(sales):,.2f}**
- Highest-revenue category: **{topcat}**
- Highest-revenue day: **{topday}**
- Highest-revenue region: **{topreg}**

## Dataset and method
The fictional dataset is stored in `data/sales.csv`. Each row represents one order. Revenue is calculated as quantity multiplied by integer unit price in INR. The dataset was created for this assignment and is not external or real store data.

## 1. Category revenue
| Category | Revenue |
|---|---:|
{catrows}

![Category revenue](charts/category_revenue.png)

**Insight:** {topcat} generates the highest category revenue. The manager should monitor its stock and replenishment needs.

## 2. Daily revenue
| Date | Revenue |
|---|---:|
{dayrows}

![Daily revenue](charts/daily_revenue.png)

**Insight:** {topday} is the highest-revenue date. Daily monitoring can support staffing and stock planning.

## 3. Order revenue distribution
![Order revenue distribution](charts/order_revenue_distribution.png)

**Insight:** The chart shows the spread of order values. Larger Technology and Furniture purchases contribute to higher-value orders.

## 4. Comparison of regional order values
| Region | Orders | Total revenue | Average order value |
|---|---:|---:|---:|
{regrows}

![Regional order values](charts/regional_order_values.png)

**Insight:** {topreg} has the higher total revenue. The box plot compares individual order-value distributions between regions.

## Manager recommendations
1. Monitor stock levels for {topcat}, the leading revenue category.
2. Review activity on high-revenue dates and plan staffing accordingly.
3. Compare regional product mix and customer demand to understand revenue differences.
4. Encourage relevant add-on purchases while protecting profit margins.

## Limitations
The dataset is synthetic and small. Costs, discounts, returns and profit margins are not included, so profit cannot be calculated. Findings demonstrate the analysis method and should not be treated as actual store performance.
"""
(ROOT/"report.md").write_text(report,encoding="utf-8")
print("Orders:",len(sales))
print("Dates:",len(dates))
print("Categories:",len(cat))
print("Regions:",len(region))
print("Total revenue: ₹{:,.0f}".format(total))
print("Total units:",qty)
print("Average order value: ₹{:,.2f}".format(total/len(sales)))
print("Four required charts generated successfully.")
print("report.md generated successfully.")
