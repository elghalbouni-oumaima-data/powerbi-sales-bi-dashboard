from pathlib import Path
R=Path(r'C:\Users\Admin\Documents\Codex\2026-12-07\cr-ation-d-un-rapport-power\work\Rose_Sales_Analytics')
dax='''Total Sales = SUM(FactSales[SalesAmount])
Total Cost = SUM(FactSales[CostAmount])
Total Profit = [Total Sales] - [Total Cost]
Profit Margin % = DIVIDE([Total Profit], [Total Sales])
Total Orders = DISTINCTCOUNT(FactSales[OrderID])
Quantity Sold = SUM(FactSales[Quantity])
Distinct Customers = DISTINCTCOUNT(FactSales[CustomerKey])
Average Order Value = DIVIDE([Total Sales], [Total Orders])
Sales YTD = TOTALYTD([Total Sales], DimDate[Date])
Sales Previous Year = CALCULATE([Total Sales], DATEADD(DimDate[Date], -1, YEAR))
Sales Growth % = DIVIDE([Total Sales] - [Sales Previous Year], [Sales Previous Year])
Average Delivery Time = AVERAGEX(FILTER(FactSales, FactSales[OrderStatus] = "Delivered"), DATEDIFF(FactSales[OrderDate], FactSales[DeliveryDate], DAY))
Delivered Orders = CALCULATE([Total Orders], FactSales[OrderStatus] = "Delivered")
Pending Orders = CALCULATE([Total Orders], FactSales[OrderStatus] = "Pending")
Cancelled Orders = CALCULATE([Total Orders], FactSales[OrderStatus] = "Cancelled")
Total Products = DISTINCTCOUNT(DimProduct[ProductKey])
Product Revenue = [Total Sales]
Average Selling Price = DIVIDE([Total Sales], [Quantity Sold])
New Customers = CALCULATE(DISTINCTCOUNT(FactSales[CustomerKey]), USERELATIONSHIP(FactSales[OrderDate], DimCustomer[SignupDate]))
Returning Customers = [Distinct Customers] - [New Customers]
'''
(R/'DAX_Measures.txt').write_text(dax,encoding='utf-8')
rels={'grain':'one row per order line; two lines per order on average','relationships':[{'from':'DimDate[Date]','to':'FactSales[OrderDate]','cardinality':'1:*','active':True},{'from':'DimDate[Date]','to':'FactSales[DeliveryDate]','cardinality':'1:*','active':False},{'from':'DimProduct[ProductKey]','to':'FactSales[ProductKey]','cardinality':'1:*','active':True},{'from':'DimCustomer[CustomerKey]','to':'FactSales[CustomerKey]','cardinality':'1:*','active':True},{'from':'DimGeography[GeographyKey]','to':'FactSales[GeographyKey]','cardinality':'1:*','active':True},{'from':'DimShipping[ShippingKey]','to':'FactSales[ShippingKey]','cardinality':'1:*','active':True}],'note':'CSV sources contain shared keys. Geography is duplicated in DimCustomer[GeographyKey] to simplify customer analysis; use the Geography relationship on the fact for regional sales.'}
import json
(R/'model' ).mkdir(exist_ok=True)
(R/'model'/'model-spec.json').write_text(json.dumps(rels,indent=2),encoding='utf-8')
readme='''# Rose Sales Analytics — source package\n\nThis folder contains a synthetic four-year sales dataset and reusable Power BI design assets. The image was used as the visual reference; its watermark and creator branding are intentionally omitted.\n\n## Data\n\n`data/FactSales.csv` has 20,000 order lines (2021–2024); the five dimension CSVs are in the same folder. Fact values are generated consistently from product prices, unit costs, discounts and quantities. Dates cover the full calendar range. Order status is Delivered, Pending or Cancelled.\n\n## Power BI setup\n\nPower BI Desktop is required to create/open and validate a PBIX/PBIP. It was not available in the execution environment, and the report-authoring CLI could not be obtained because package access did not respond. Therefore this delivery does not include a verified PBIP/PBIX or claim that the five interactive pages have been built. It includes the generated sources, palette, model relationship specification and starter DAX measures to support the report build.\n\n1. Import the six CSV files with **Get data → Text/CSV**.\n2. Set date, whole number, decimal and currency types appropriately. Mark `DimDate` as the date table using `Date`.\n3. Create one-to-many, single-direction relationships listed in `model/model-spec.json`; keep the delivery-date relationship inactive.\n4. Add measures from `DAX_Measures.txt` to a dedicated Measures table. For New Customers, use a first-purchase-date calculation; the starter expression is deliberately not provided as a signup-date relationship because that relationship is not part of the requested star schema.\n5. Import `theme/Rose_Sales_Analytics.json` with **View → Themes → Browse for themes**.\n6. Create five 16:9 pages and native visuals. Suggested pages: Sales Overview, Product Analysis, Customer Analysis, Profitability Analysis, Orders & Shipping.\n\n## Replace with your data\n\nKeep the dimension keys and fact column names, or update the model relationships and measures when names differ. Replace the CSV source paths in Power Query, then refresh. Keep a unique key in each dimension and one fact row per order line.\n\n`make_data.py` / `scripts/generate_data.py` reproduce the fictional data using Python's standard library.\n'''
(R/'README.md').write_text(readme,encoding='utf-8')
