from pathlib import Path
import csv
from decimal import Decimal, ROUND_HALF_UP
R=Path(r'C:\Users\Admin\Documents\Codex\2026-12-07\cr-ation-d-un-rapport-power\work\Rose_Sales_Analytics')
with open(R/'data'/'FactSales.csv',encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==20000
q=lambda x: Decimal(x).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
for x in rows:
 assert abs(q(Decimal(x['Quantity'])*Decimal(x['UnitPrice'])*(1-Decimal(x['DiscountPct'])))-Decimal(x['SalesAmount'])) <= Decimal('.01')
 assert q(Decimal(x['SalesAmount'])-Decimal(x['CostAmount']))==Decimal(x['ProfitAmount'])
assert min(x['OrderDate'] for x in rows)>='2021-01-01' and max(x['OrderDate'] for x in rows)<='2024-12-31'
print('OK',len(rows))
