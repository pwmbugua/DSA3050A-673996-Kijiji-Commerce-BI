# Data Quality Log — Kijiji Commerce

## Issue 1: Mixed Date String Formats in `orders.OrderDate`
- **Table & Field(s):** `orders` — `OrderDate`
- **Detection evidence:** Raw string inspection across all 12,000 order rows revealed mixed date formatting patterns (`DD/MM/YYYY` and `YYYY-MM-DD`).
- **Power Query steps:** Parse `OrderDate` cleanly to `Date` (using locale/date parsing so day and month values are not swapped or dropped).
- **Record impact:** Affects `orders` date parsing across the 12,000 order records.
- **Post-cleaning check:** Verify all `OrderDate` rows convert to valid `Date` values within `01 Jan 2024 – 31 Dec 2025` with zero conversion errors.

## Issue 2: Leading/Trailing Whitespace in `orders.SalesChannel`
- **Table & Field(s):** `orders` — `SalesChannel`
- **Detection evidence:** Automated whitespace scan detected `226` rows in `orders.csv` where `SalesChannel` had un-trimmed leading or trailing spaces.
- **Power Query steps:** Select `SalesChannel` -> **Transform** -> **Format** -> **Trim** (and **Clean**).
- **Record impact:** `226` rows in `orders` (out of 12,000).
- **Post-cleaning check:** Confirm `0` rows have leading/trailing whitespace in `SalesChannel` after transformation.

## Issue 3: Blank `DiscountPct` Values in `order_lines.DiscountPct`
- **Table & Field(s):** `order_lines` — `DiscountPct`
- **Detection evidence:** Scan of 36,073 rows in `order_lines.csv` identified `539` blank/empty entries in `DiscountPct` (e.g., line `O000001-L1`). Per business rule 9, blank discounts represent zero discount.
- **Power Query steps:** Right-click `DiscountPct` -> **Replace Values** (`null`/blank -> `0`), then set data type to numeric (`Decimal Number`).
- **Record impact:** `539` rows in `order_lines` (out of 36,073).
- **Post-cleaning check:** Confirm `0` blank/null values remain in `order_lines[DiscountPct]` and numeric type is active.

## Issue 4: Leading/Trailing Whitespace in `products.Category`
- **Table & Field(s):** `products` — `Category`
- **Detection evidence:** Whitespace scan across `products.csv` (120 rows) identified `3` rows with leading or trailing whitespace in `Category`.
- **Power Query steps:** Select `Category` -> **Transform** -> **Format** -> **Trim** (and **Clean**).
- **Record impact:** `3` rows in `products` (out of 120).
- **Post-cleaning check:** Confirm `0` whitespace-padded `Category` values remain after trimming.

## Issue 5: Text Formatting & Casing Consistency Across Dimension/Fact Text Fields
- **Table & Field(s):** `orders` (`OrderStatus`, `PaymentMethod`), `customers` (`CustomerSegment`, `County`, `AcquisitionChannel`), `products` (`ProductName`, `Subcategory`, `Brand`), `stores` (`StoreName`, `Region`, `StoreType`), `returns` (`ReturnReason`)
- **Detection evidence:** Text columns across lookup and fact tables can contain inconsistent casing or stray control/whitespace characters that split categories or fail exact status checks such as `"Completed"`.
- **Power Query steps:** Apply **Transform -> Format -> Trim** and **Clean** across text fields, and standardize casing on `OrderStatus` (e.g., Capitalize Each Word -> `"Completed"`, `"Cancelled"`).
- **Record impact:** Applied across all relevant text fields in `orders` (12,000 rows), `customers` (2,200 rows), `products` (120 rows), `stores` (12 rows), and `returns` (2,353 rows).
- **Post-cleaning check:** Confirm distinct status and category labels group cleanly with no duplicate labels caused by casing or spaces.

## Issue 6: Date & Target Grain Alignment in `monthly_targets` and `returns`
- **Table & Field(s):** `monthly_targets` (`MonthStart`, `RevenueTargetKES`), `returns` (`ReturnDate`, `ReturnQty`)
- **Detection evidence:** `monthly_targets.csv` contains 288 store-month target records (`MonthStart` strings and `RevenueTargetKES` amounts), and `returns.csv` contains 2,353 return rows (`ReturnDate` strings and `ReturnQty` counts) that must be typed properly for relational modeling and DAX calculations.
- **Power Query steps:** Set `MonthStart` and `ReturnDate` to `Date` type; set `RevenueTargetKES` to `Decimal Number` and `ReturnQty` to `Whole Number` (or `Decimal Number`).
- **Record impact:** `288` rows in `monthly_targets` and `2,353` rows in `returns`.
- **Post-cleaning check:** Confirm zero date or numeric type errors in `monthly_targets` and `returns` prior to loading into the model.