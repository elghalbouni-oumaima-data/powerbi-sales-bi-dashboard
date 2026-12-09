# Rose Sales Analytics — Power BI project

Editable Power BI Project (PBIP) with five sales analytics pages and synthetic data for 2021–2024.

## Open
Open `Rose_Sales_Analytics.pbip` in Power BI Desktop. Keep the project folders together. The semantic model reads CSV files from `data/` using the current paths under `C:\Users\Admin\Downloads\rose powerBi\data`.

## Contents
- Five pages: Sales Overview, Product Analysis, Customer Analysis, Profitability Analysis, and Orders & Shipping.
- 20,000 synthetic sales lines and dimension tables in `data/`.
- Star-schema semantic model, relationships, date/product hierarchies, and measures in `Rose_Sales_Analytics.SemanticModel/`.
- Native editable charts, cards, slicers, vertical page navigation, and Reset Filters buttons.
- Rose-pink sidebar, red/burgundy navigation and filters, and black chart canvas on all five pages.
- Date range and dropdown/list slicers using native Power BI controls.
- Theme JSON in `theme/Rose_Sales_Analytics.json`.

## Data refresh
The PBIP was opened and refreshed in Power BI Desktop. The `.pbi/cache.abf` file stores the local model cache. If Power BI displays an external-changes banner, choose **Apply external changes** to load the latest report layout.

## Replace the sample data
Replace the CSVs in `data/` while preserving table names, column names, unique dimension keys, and compatible data types. If the project moves, update the `File.Contents` paths in the Power Query partitions. Refresh the model afterward. Measures are organized in the `Metrics` table.

## Interaction notes
The five sidebar buttons are native Power BI page navigation controls. The slicers filter visuals on each page. Reset Filters is a native bookmark action button; in Desktop edit mode use **Ctrl+click**, and in Reading view use a normal click. Slicers are not synchronized between pages.
