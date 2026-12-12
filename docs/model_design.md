# Model Design — Kijiji Commerce BI

## 1. Schema Overview
This Power BI Desktop data model uses a star-like relational schema built from the seven synthetic Kijiji Commerce CSV files (`orders`, `order_lines`, `products`, `customers`, `stores`, `returns`, and `monthly_targets`) plus a `DimDate` calendar table. All raw CSV files remain untouched in `data/raw/`.

- **Fact Tables:** `orders` (order grain), `order_lines` (order-line grain), `returns` (return-event grain), and `monthly_targets` (store-month grain).
- **Dimension Tables:** `DimDate` (calendar date grain), `products` (`ProductID`), `customers` (`CustomerID`), and `stores` (`StoreID`).

![Model View](../screenshots/model_view.png)

## 2. Relationships, Cardinality & Filter Direction
- `DimDate[Date]` -> `orders[OrderDate]`: **1:* (One-to-Many)**, Single direction, **Active** (primary commercial-performance timeline).
- `DimDate[Date]` -> `returns[ReturnDate]`: **1:* (One-to-Many)**, Single direction, **Inactive** (activated via `USERELATIONSHIP` only when analyzing return-event dates).
- `orders[OrderID]` -> `order_lines[OrderID]`: **1:* (One-to-Many)**, Single direction, **Active** (allows filtering order lines by `OrderStatus = "Completed"`).
- `products[ProductID]` -> `order_lines[ProductID]`: **1:* (One-to-Many)**, Single direction, **Active**.
- `customers[CustomerID]` -> `orders[CustomerID]`: **1:* (One-to-Many)**, Single direction, **Active**.
- `stores[StoreID]` -> `orders[StoreID]`: **1:* (One-to-Many)**, Single direction, **Active**.
- `stores[StoreID]` -> `monthly_targets[StoreID]`: **1:* (One-to-Many)**, Single direction, **Active**.

## 3. Calendar Table (`DimDate`)
- Spans the full reporting date range of `orders` (and `returns`).
- Includes `Date`, `Year`, `Quarter`, `MonthName`, `MonthNumber`, and `YearMonth` (`YYYY-MM`), with month labels sorted chronologically by their numeric/month keys.
- `orders[OrderDate]` drives primary commercial performance (revenue, profit, completed orders, and targets), while `returns[ReturnDate]` is kept separate/inactive unless explicitly called via `USERELATIONSHIP`.

## 4. Granularity & Safety Rules
- **Preventing return multiplication:** Return values are computed from return records/quantities without duplicating order-line revenue rows or subtracting return value more than once.
- **Preventing order double-counting:** Completed orders use `DISTINCTCOUNT(orders[OrderID])` filtered to `OrderStatus = "Completed"`, never row counts of `order_lines`.
- **Preserving store-month targets:** `monthly_targets` sits at store-month grain (`1:*` from `stores`), avoiding transaction-level multiplication. Targets are only meaningful at store/month/period levels supported by that grain and should not be treated as valid across unsupported dimensions like channel or product category.