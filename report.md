# Executive Report for a Campus Store — Week 03

## Executive summary
This analysis covers **36 synthetic orders** over **12 dates**, three categories and two regions.

- Total revenue: **₹513,340**
- Total units sold: **137**
- Number of orders: **36**
- Average order value: **₹14,259.44**
- Highest-revenue category: **Technology**
- Highest-revenue day: **2026-12-10**
- Highest-revenue region: **North**

## Dataset and method
The fictional dataset is stored in `data/sales.csv`. Each row represents one order. Revenue is calculated as quantity multiplied by integer unit price in INR. The dataset was created for this assignment and is not external or real store data.

## 1. Category revenue
| Category | Revenue |
|---|---:|
| Technology | ₹309,500 |\n| Furniture | ₹180,000 |\n| Office Supplies | ₹23,840 |

![Category revenue](charts/category_revenue.png)

**Insight:** Technology generates the highest category revenue. The manager should monitor its stock and replenishment needs.

## 2. Daily revenue
| Date | Revenue |
|---|---:|
| 2026-12-01 | ₹35,450 |\n| 2026-12-02 | ₹33,460 |\n| 2026-12-03 | ₹36,400 |\n| 2026-12-04 | ₹45,500 |\n| 2026-12-05 | ₹39,025 |\n| 2026-12-06 | ₹34,440 |\n| 2026-12-07 | ₹45,280 |\n| 2026-12-08 | ₹44,680 |\n| 2026-12-09 | ₹51,350 |\n| 2026-12-10 | ₹57,745 |\n| 2026-12-11 | ₹43,620 |\n| 2026-12-12 | ₹46,390 |

![Daily revenue](charts/daily_revenue.png)

**Insight:** 2026-12-10 is the highest-revenue date. Daily monitoring can support staffing and stock planning.

## 3. Order revenue distribution
![Order revenue distribution](charts/order_revenue_distribution.png)

**Insight:** The chart shows the spread of order values. Larger Technology and Furniture purchases contribute to higher-value orders.

## 4. Comparison of regional order values
| Region | Orders | Total revenue | Average order value |
|---|---:|---:|---:|
| North | 18 | ₹265,725 | ₹14,762.50 |\n| South | 18 | ₹247,615 | ₹13,756.39 |

![Regional order values](charts/regional_order_values.png)

**Insight:** North has the higher total revenue. The box plot compares individual order-value distributions between regions.

## Manager recommendations
1. Monitor stock levels for Technology, the leading revenue category.
2. Review activity on high-revenue dates and plan staffing accordingly.
3. Compare regional product mix and customer demand to understand revenue differences.
4. Encourage relevant add-on purchases while protecting profit margins.

## Limitations
The dataset is synthetic and small. Costs, discounts, returns and profit margins are not included, so profit cannot be calculated. Findings demonstrate the analysis method and should not be treated as actual store performance.
