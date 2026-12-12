# Source Data Profile — Kijiji Commerce

## 1. stores.csv
- **Grain:** One row per retail store
- **Keys:** PK: `StoreID` (referenced by `orders.StoreID` and `monthly_targets.StoreID`)
- **Row count & columns (12 rows, 4 columns):** `StoreID`, `StoreName`, `Region`, `StoreType`
- **Sample values:** `S01`, `Nairobi Hub 1`, `Nairobi`, `Retail`
- **Notes / suspected anomalies:** Check for leading/trailing spaces or casing inconsistencies in `StoreName`, `Region`, and `StoreType`.

## 2. products.csv
- **Grain:** One row per product
- **Keys:** PK: `ProductID` (referenced by `order_lines.ProductID`)
- **Row count & columns (120 rows, 7 columns):** `ProductID`, `ProductName`, `Category`, `Subcategory`, `UnitCostKES`, `ListPriceKES`, `Brand`
- **Sample values:** `P001`, `Accessories Item 001`, `Electronics`, `Accessories`, `8468`, `14534.06`, `Kifaru`
- **Notes / suspected anomalies:** Verify `UnitCostKES` and `ListPriceKES` numeric formatting, check for zero/negative values or `UnitCostKES > ListPriceKES`, and trim/clean text fields.

## 3. customers.csv
- **Grain:** One row per customer
- **Keys:** PK: `CustomerID` (referenced by `orders.CustomerID`)
- **Row count & columns (2,200 rows, 5 columns):** `CustomerID`, `CustomerSegment`, `County`, `JoinDate`, `AcquisitionChannel`
- **Sample values:** `C00001`, `Consumer`, `Nakuru`, `2023-11-02`, `Social`
- **Notes / suspected anomalies:** Check `JoinDate` format consistency, trim/clean text fields (`CustomerSegment`, `County`, `AcquisitionChannel`), and check for blanks/duplicates.

## 4. orders.csv
- **Grain:** One row per order
- **Keys:** PK: `OrderID` (referenced by `order_lines.OrderID`) | FKs: `CustomerID`, `StoreID`
- **Row count & columns (12,000 rows, 7 columns):** `OrderID`, `OrderDate`, `CustomerID`, `StoreID`, `SalesChannel`, `PaymentMethod`, `OrderStatus`
- **Sample values:** `O000001`, `2024-05-11`, `C01747`, `S05`, `In-store`, `M-Pesa`, `Completed`
- **Notes / suspected anomalies:** Inspect `OrderDate` for mixed date formats across `01 Jan 2024 – 31 Dec 2025`, and inspect `OrderStatus`, `SalesChannel`, and `PaymentMethod` for whitespace/casing variations. Only `OrderStatus = Completed` qualifies for sales, profit, and revenue.

## 5. order_lines.csv
- **Grain:** One row per order line item
- **Keys:** PK: `LineID` (referenced by `returns.LineID`) | FKs: `OrderID`, `ProductID`
- **Row count & columns (36,073 rows, 7 columns):** `LineID`, `OrderID`, `ProductID`, `Quantity`, `UnitPriceKES`, `DiscountPct`, `ShippingKES`
- **Sample values:** `O000001-L1`, `O000001`, `P017`, `3`, `10090.58`, `''` (blank), `0`
- **Notes / suspected anomalies:** Blank `DiscountPct` values appear (e.g., `O000001-L1`), which represent `0` discount per business rules. Check numeric types, blanks, and extreme/zero values on `Quantity`, `UnitPriceKES`, `DiscountPct`, and `ShippingKES`.

## 6. returns.csv
- **Grain:** One row per return record
- **Keys:** PK: `ReturnID` | FK: `LineID` (references `order_lines.LineID`)
- **Row count & columns (2,353 rows, 5 columns):** `ReturnID`, `LineID`, `ReturnDate`, `ReturnQty`, `ReturnReason`
- **Sample values:** `R00001`, `O000011-L2`, `2025-10-05`, `1`, `Damaged`
- **Notes / suspected anomalies:** Check `ReturnDate` format consistency, `ReturnQty` values/blanks, `ReturnReason` casing/whitespace/nulls, and whether any `ReturnQty` exceeds line `Quantity` or belongs to non-Completed orders.

## 7. monthly_targets.csv
- **Grain:** One row per store per calendar month
- **Keys:** PK: `TargetID` | FK: `StoreID` (references `stores.StoreID`)
- **Row count & columns (288 rows, 4 columns):** `TargetID`, `StoreID`, `MonthStart`, `RevenueTargetKES`
- **Sample values:** `T202401S01`, `S01`, `2024-01-01`, `8145028`
- **Notes / suspected anomalies:** 288 rows matches 12 stores × 24 months (Jan 2024 – Dec 2025). Verify `MonthStart` date formatting, `RevenueTargetKES` numeric values, and avoid summing targets across order lines.