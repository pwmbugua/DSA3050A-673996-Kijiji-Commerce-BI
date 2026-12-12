# DAX Measures Catalogue — Kijiji Commerce BI

All core metrics are implemented as explicit DAX measures (not calculated columns or implicit auto-sums). Currency values are formatted in **KES** (`Ksh`), rates in **%** (`0.00%`), and order counts as whole numbers.

## 1. Sales Waterfall Measures
- **Gross Sales KES**
  - **Purpose:** Total pre-discount selling value across completed order lines.
  - **Unit & Rules:** KES; restricted to `orders[OrderStatus] = "Completed"`; shipping excluded.
~~~dax
Gross Sales KES =
CALCULATE(
    SUMX(order_lines, order_lines[Quantity] * order_lines[UnitPriceKES]),
    orders[OrderStatus] = "Completed"
)
~~~

- **Discount Amount KES**
  - **Purpose:** Total monetary discount granted on completed order lines (blank discounts treated as `0%`).
  - **Unit & Rules:** KES; `orders[OrderStatus] = "Completed"`.
~~~dax
Discount Amount KES =
CALCULATE(
    SUMX(
        order_lines,
        order_lines[Quantity] * order_lines[UnitPriceKES] * (COALESCE(order_lines[DiscountPct], 0) / 100)
    ),
    orders[OrderStatus] = "Completed"
)
~~~

- **Net Sales Before Returns KES**
  - **Purpose:** Completed order sales net of line-item discounts before deducting returns.
  - **Unit & Rules:** KES; `orders[OrderStatus] = "Completed"`.
~~~dax
Net Sales Before Returns KES = [Gross Sales KES] - [Discount Amount KES]
~~~

## 2. Returns & Profitability Measures
- **Return Value KES**
  - **Purpose:** Positive monetary value of returned merchandise on eligible completed orders, valued at discounted unit selling price.
  - **Unit & Rules:** KES; positive value; restricted to `orders[OrderStatus] = "Completed"`.
~~~dax
Return Value KES =
CALCULATE(
    SUMX(
        returns,
        returns[ReturnQty] * RELATED(order_lines[UnitPriceKES]) * (1 - COALESCE(RELATED(order_lines[DiscountPct]), 0) / 100)
    ),
    orders[OrderStatus] = "Completed"
)
~~~

- **Net Revenue KES**
  - **Purpose:** Primary top-line commercial revenue after subtracting return value exactly once.
  - **Unit & Rules:** KES; shipping excluded; `orders[OrderStatus] = "Completed"`.
~~~dax
Net Revenue KES = [Net Sales Before Returns KES] - [Return Value KES]
~~~

- **COGS KES**
  - **Purpose:** Cost of goods sold for net retained units (`Quantity - ReturnedQty`) on completed order lines.
  - **Unit & Rules:** KES; `orders[OrderStatus] = "Completed"`.
~~~dax
COGS KES =
CALCULATE(
    SUMX(
        order_lines,
        (order_lines[Quantity] - COALESCE(order_lines[ReturnedQty], 0)) * RELATED(products[UnitCostKES])
    ),
    orders[OrderStatus] = "Completed"
)
~~~

- **Gross Profit KES**
  - **Purpose:** Net commercial profit after deducting COGS from Net Revenue.
  - **Unit & Rules:** KES; `orders[OrderStatus] = "Completed"`.
~~~dax
Gross Profit KES = [Net Revenue KES] - [COGS KES]
~~~

- **Gross Margin %**
  - **Purpose:** Percentage profitability ratio of Gross Profit to Net Revenue.
  - **Unit & Rules:** Percentage (`0.00%`); safe division via `DIVIDE`.
~~~dax
Gross Margin % = DIVIDE([Gross Profit KES], [Net Revenue KES], 0)
~~~

## 3. Order & Return Efficiency Measures
- **Completed Orders**
  - **Purpose:** Distinct count of completed customer orders without double-counting multi-line orders.
  - **Unit & Rules:** Integer count; `orders[OrderStatus] = "Completed"`.
~~~dax
Completed Orders =
CALCULATE(
    DISTINCTCOUNT(orders[OrderID]),
    orders[OrderStatus] = "Completed"
)
~~~

- **Average Order Value (AOV)**
  - **Purpose:** Mean net revenue per completed order.
  - **Unit & Rules:** KES; safe division via `DIVIDE`.
~~~dax
Average Order Value = DIVIDE([Net Revenue KES], [Completed Orders], 0)
~~~

- **Return Rate %**
  - **Purpose:** Unit-based return rate measuring returned units as a share of total sold units on completed orders (avoids mixing financial and unit denominators).
  - **Unit & Rules:** Percentage (`0.00%`); `orders[OrderStatus] = "Completed"`.
~~~dax
Return Rate % =
DIVIDE(
    CALCULATE(SUM(returns[ReturnQty]), orders[OrderStatus] = "Completed"),
    CALCULATE(SUM(order_lines[Quantity]), orders[OrderStatus] = "Completed"),
    0
)
~~~

## 4. Target Monitoring & Time Intelligence Measures
- **Target Revenue KES**
  - **Purpose:** Monthly store revenue target summed at store-month grain without transaction-level multiplication.
  - **Unit & Rules:** KES; store-month grain.
~~~dax
Target Revenue KES = SUM(monthly_targets[TargetRevenueKES])
~~~

- **Revenue Attainment %**
  - **Purpose:** Actual Net Revenue achieved as a percentage of Target Revenue.
  - **Unit & Rules:** Percentage (`0.00%`); safe division via `DIVIDE`.
~~~dax
Revenue Attainment % = DIVIDE([Net Revenue KES], [Target Revenue KES], 0)
~~~

- **Target Variance KES**
  - **Purpose:** Monetary surplus or shortfall relative to target (`Actual - Target`).
  - **Unit & Rules:** KES.
~~~dax
Target Variance KES = [Net Revenue KES] - [Target Revenue KES]
~~~

- **Time Intelligence (`MTD Net Revenue KES`, `YTD Net Revenue KES`, `MoM Net Revenue %`, `YoY Net Revenue %`)**
  - **Purpose:** Track cumulative and period-over-period commercial growth along the active `DimDate[Date] -> orders[OrderDate]` timeline using `TOTALMTD`, `DATESYTD`, `DATEADD(..., -1, MONTH/YEAR)`, and `DIVIDE`.

## 5. Three Key Filter-Context Choices
1. **Explicit `CALCULATE(..., orders[OrderStatus] = "Completed")`:** Enforces the mandatory accounting rule inside every sales, return, order-count, and margin measure so cancelled or non-completed orders never contaminate KPIs regardless of external page slicers.
2. **Safe Ratios with `DIVIDE(numerator, denominator, 0)`:** Prevents `Infinity` or division-by-zero errors when slicing by granular store, category, or date combinations with zero target or zero completed revenue.
3. **`USERELATIONSHIP` on `DimDate[Date] -> returns[ReturnDate]`:** Keeps `orders[OrderDate]` as the single active date relationship for commercial performance and target comparisons, while allowing optional return-event timing analysis without ambiguous filter paths.