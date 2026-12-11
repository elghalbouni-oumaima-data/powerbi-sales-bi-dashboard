# Data Catalog — Sales Analytics Power BI Project

> **Source:** `rapport.pbix` (uploaded Power BI report).
>
> **Scope note:** This catalog is based on the semantic-model table names visible in the PBIX model diagram, report definitions, and embedded DAX queries. The PBIX's internal model storage did not expose a complete, authoritative column-by-column schema in this inspection. Therefore, columns explicitly referenced in the report/DAX are listed as confirmed; other descriptions are functional descriptions inferred from table names and report usage. Validate exact column names and data types in Power BI Model view before using this as a technical schema contract.

## 1. Model overview

The model contains **18 tables**:

- **7 business/data tables**: dimensions and fact table.
- **11 calculation/support tables**: measure containers, field parameter, ranking/selector tables, and customer segmentation.

### Core analytical model

| Table | Model role | Purpose |
|---|---|---|
| `fact_sales` | Fact table | Central sales transaction-line table; stores sales amounts, costs, quantities, and keys to dimensions. |
| `dim_date` | Dimension | Calendar/fiscal date dimension used for time filtering and time-intelligence calculations. |
| `dim_customer` | Dimension | Customer attributes and customer key used for customer analysis. |
| `dim_Reseller` | Dimension | Reseller attributes and reseller key used for reseller analysis. |
| `dim_Product` | Dimension | Product attributes, including product/category/SKU fields used for product and profitability analysis. |
| `dim_sales_territory` | Dimension | Geographic attributes used to analyze sales by territory/country. |
| `dim_sales_order` | Dimension | Sales-order attributes, including sales channel (Internet/Reseller) referenced by DAX. |

## 2. Core tables — data dictionary

### 2.1 `fact_sales`

**Business definition:** Central fact table at sales-line grain. Each row represents a sales order line (confirm the exact grain against the source system).

**Confirmed columns referenced by report/DAX:**

| Column | Description | Notes |
|---|---|---|
| `CustomerKey` | Customer foreign key | DAX uses `-1` as a placeholder/unknown key for reseller transactions. |
| `ResellerKey` | Reseller foreign key | DAX uses `-1` as a placeholder/unknown key for Internet/customer transactions. |

**Measures and calculations using this table:** revenue, gross margin, quantity sold, distinct orders, customer orders, reseller orders, new/returning customers, and reseller/customer segmentation.

**Data-quality notes:**
- Embedded DAX comments state that reseller sales rows have `CustomerKey = -1`.
- Embedded DAX comments state that Internet sales rows have `ResellerKey = -1`.
- Exclude placeholder key `-1` when counting real customers or resellers.
- Do not count sales lines as orders. Use a distinct order identifier for order counts.

**Additional fields:** The complete field list and exact data types should be verified in Model view. The uploaded PBIX inspection confirmed the two keys above but did not expose a complete column schema.

### 2.2 `dim_date`

**Business definition:** Date dimension used to filter sales by calendar and fiscal periods.

**Confirmed usage:**
- `dim_date[Date]` is used to derive the minimum and maximum selected dates in the `New Customers` calculation.
- The report uses fiscal-year analysis (for example, fiscal-year visuals).

| Column | Description |
|---|---|
| `Date` | Date value used for date-range and time-intelligence calculations. |

**Recommended validation:** Ensure `Date` has the Date data type, contains one row per date without gaps, and covers the full fact-table date range. Mark this table as the model's Date table if appropriate.

**Additional fields:** Fiscal Year, Fiscal Quarter, Month, DateKey, or similar attributes may exist; confirm their exact names in Model view before documenting them as schema.

### 2.3 `dim_customer`

**Business definition:** Customer dimension containing customer-level descriptive attributes.

**Confirmed relationship/usage:** The model includes a customer dimension; DAX references customer keys in `fact_sales`. An embedded DAX query comment refers to a 1:1 relationship between `Customer Segmentation` and `dim_customer[Customer Key]`.

**Likely analytical uses:** customer counts, customer segmentation, customer acquisition, returning-customer analysis.

**Columns:** Confirm exact names and data types in Model view. `Customer Key` is explicitly referenced in an embedded DAX comment.

### 2.4 `dim_Reseller`

**Business definition:** Reseller dimension containing reseller-level descriptive attributes.

**Confirmed column:**

| Column | Description |
|---|---|
| `ResellerKey` | Reseller identifier used to enumerate resellers and calculate reseller revenue. |

**Confirmed DAX usage:** `ALLSELECTED(dim_Reseller[ResellerKey])` is used to build the selected reseller population for the `Top 10 Resellers Share` KPI.

**Likely analytical uses:** reseller revenue, active reseller count, reseller ranking, top-10 revenue concentration, and reseller performance.

### 2.5 `dim_Product`

**Business definition:** Product dimension used for product, category, SKU, and profitability analysis.

**Confirmed columns referenced by embedded DAX:**

| Column | Description |
|---|---|
| `Category` | Product category. |
| `SKU` | Stock keeping unit / product identifier. |
| `Product` | Product name or label. |

**Confirmed analytical usage:** category contribution, top-10 product ranking, product counts, products without sales, and loss-making/deficit product analysis.

### 2.6 `dim_sales_territory`

**Business definition:** Geographic dimension used to analyze sales performance by territory/geography.

**Confirmed model role:** Present as a dimension in the model diagram.

**Likely analytical uses:** revenue, profit, orders, customers, and reseller activity by geographic area.

**Columns:** Exact geographic attributes (country, region, territory, state/province, etc.) were not confirmed by the extracted DAX snippets. Use the actual fields shown in Model view; do not assume a state column exists if the project treats territory as country.

### 2.7 `dim_sales_order`

**Business definition:** Sales-order dimension containing order-level descriptors.

**Confirmed column and values referenced by embedded DAX:**

| Column | Description |
|---|---|
| `Channel` | Sales channel; DAX filters it to `"Internet"` or `"Reseller"`. |

**Confirmed analytical usage:** Internet Revenue, Reseller Revenue, channel revenue share, and channel gross-margin share.

## 3. Calculation and support tables

These tables are present in the semantic model diagram. They are not all source/business entities; several are created to organize measures or drive report interactions.

| Table | Type / role | Purpose |
|---|---|---|
| `KPI Measures` | Measure container | Stores general KPI measures used across report pages. |
| `Metric Selector` | Field parameter / selector | Supports switching the metric displayed in visuals. |
| `P2 Mesures` | Measure container | Measures for report page/section P2 (product profitability). |
| `P2 Classement` | Disconnected selector table | Ranking criterion selector; embedded DAX references values such as revenue, quantity, and gross margin. |
| `P2 Etat` | Disconnected selector table | Product status selector; embedded DAX references statuses such as deficit/loss-making. |
| `P5 Mesures` | Measure container | Measures for report page/section P5. |
| `P5 Etat` | Disconnected selector table | State/status selector used by P5 calculations or visuals. |
| `P5 Logistique` | Disconnected/support table | Logistics-related selector or calculation support table; exact fields need validation. |
| `Top N` | Parameter/support table | Stores the Top N value used to control ranking visuals. |
| `P4 measures` | Measure container | Measures for Customer & Reseller Analysis, including Internet/Reseller revenue and order activity. |
| `Customer Segmentation` | Calculated/support table | Customer-level segmentation table; includes `First Purchase Date` referenced by the New Customers measure. |

### 3.1 `Customer Segmentation`

**Purpose:** Customer-level helper table used for customer acquisition and returning-customer analysis.

**Confirmed column:**

| Column | Description |
|---|---|
| `First Purchase Date` | Date of the customer's first recorded purchase; used to classify new customers within a selected date range. |

An embedded DAX query comment states that this table is related 1:1 to `dim_customer[Customer Key]`. Confirm that relationship in Model view.

### 3.2 `P2 Classement`

**Purpose:** Controls the metric used to rank products.

**Confirmed values referenced by DAX:** `"Chiffre d'affaires"` (revenue), `"Quantité"` (quantity), and `"Marge brute"` (gross margin).

### 3.3 `P2 Etat`

**Purpose:** Controls product-status filtering.

**Confirmed values referenced by DAX:** `"Déficitaires"` and `"Loss-making"` appear in embedded query logic. Confirm the final display labels in the table itself.

## 4. Key business measures and definitions

The following definitions are based on measure names and DAX logic visible in the report or discussed in the project. Confirm the final formulas in the model before treating them as audited metric definitions.

| Measure / KPI | Business definition |
|---|---|
| Total Revenue | Sum of sales revenue in the current filter context. |
| Total Gross Margin | Revenue minus product cost, subject to the model's exact cost definition. |
| Gross Margin Rate | Gross margin divided by revenue. |
| Distinct Orders | Count of unique sales orders; should use an order identifier, not a sales-line key. |
| Total Quantity Sold | Sum of sold quantity. |
| Average Order Value | Revenue divided by distinct orders. |
| Active Customers | Distinct real customers, excluding placeholder key `-1`. |
| Active Resellers | Distinct real resellers, excluding placeholder key `-1`. |
| Internet Revenue | Total Revenue filtered to `dim_sales_order[Channel] = "Internet"`. |
| Reseller Revenue | Total Revenue filtered to `dim_sales_order[Channel] = "Reseller"`. |
| Revenue % of Total (Channel) | Channel revenue divided by revenue across all channels. |
| Margin % of Total (Channel) | Channel gross margin divided by gross margin across all channels. |
| New Customers | Distinct customers whose first purchase date falls within the selected date range, excluding `CustomerKey = -1`. |
| Top 10 Resellers Share | Revenue generated by the 10 highest-revenue selected resellers divided by revenue of all selected positive-revenue resellers. |

## 5. Relationships and modeling notes

The model diagram identifies the seven core business tables listed above and a central `fact_sales` table. The intended analytical pattern is a fact table connected to descriptive dimensions.

Validate the exact relationship columns, cardinality, and filter direction in Power BI Model view. In particular:

- `fact_sales[CustomerKey]` should connect to the customer dimension key.
- `fact_sales[ResellerKey]` should connect to the reseller dimension key.
- Product, date, territory, and sales-order dimensions should connect through their corresponding keys.
- The `Customer Segmentation` helper table is documented in an embedded DAX comment as related 1:1 to `dim_customer[Customer Key]`.
- Keep the `-1` placeholder members out of real customer/reseller counts.
- For time-intelligence measures, use a genuine Date-typed column from `dim_date`, with a complete continuous date range.

## 6. Data dictionary completion checklist

To turn this into a fully technical catalog, complete the following from Power BI Model view or a model metadata export:

- [ ] Exact column list for each of the seven core business tables.
- [ ] Data type and format for every column.
- [ ] Primary/unique key for each dimension.
- [ ] Foreign-key columns in `fact_sales`.
- [ ] Relationship cardinality and cross-filter direction.
- [ ] Null/blank and `-1` placeholder handling.
- [ ] Source system, refresh frequency, and data owner.
- [ ] Exact fiscal calendar definition and date coverage.
- [ ] Full column list and definitions for the P2/P5 selector tables.

## 7. Table inventory (quick reference)

| # | Table | Category |
|---:|---|---|
| 1 | `fact_sales` | Fact |
| 2 | `dim_date` | Dimension |
| 3 | `dim_customer` | Dimension |
| 4 | `dim_Reseller` | Dimension |
| 5 | `dim_Product` | Dimension |
| 6 | `dim_sales_territory` | Dimension |
| 7 | `dim_sales_order` | Dimension |
| 8 | `KPI Measures` | Measure container |
| 9 | `Metric Selector` | Field parameter |
| 10 | `P2 Mesures` | Measure container |
| 11 | `P2 Classement` | Selector |
| 12 | `P2 Etat` | Selector |
| 13 | `P5 Mesures` | Measure container |
| 14 | `P5 Etat` | Selector |
| 15 | `P5 Logistique` | Support |
| 16 | `Top N` | Parameter |
| 17 | `P4 measures` | Measure container |
| 18 | `Customer Segmentation` | Calculated/support table |

---
**Catalog status:** Structural inventory completed from the uploaded PBIX. Column-level documentation is partial where the PBIX inspection did not expose the full schema; those gaps are explicitly identified rather than guessed.
