import csv, random, os, json, datetime, math
from pathlib import Path
R=Path(r'C:\Users\Admin\Documents\Codex\2026-12-07\cr-ation-d-un-rapport-power\work\Rose_Sales_Analytics')
random.seed(42024)
for d in ['data','theme','scripts','assets']: (R/d).mkdir(parents=True,exist_ok=True)
def write(name, rows):
 with open(R/'data'/name,'w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
cats={'Furniture':['Chairs','Tables','Storage'],'Electronics':['Computers','Phones','Accessories'],'Clothing':['Tops','Bottoms','Outerwear'],'Home':['Kitchen','Bedding','Decor'],'Sports':['Fitness','Outdoor','Teamwear'],'Beauty':['Skincare','Makeup','Haircare']}
products=[]
for i in range(1,61):
 cat=list(cats)[(i-1)//10]; sub=cats[cat][(i-1)%3]; price=round(random.uniform(18,680),2); cost=round(price*random.uniform(.38,.76),2)
 products.append(dict(ProductKey=i,ProductID=f'P{i:04}',ProductName=f'{sub} {i:02} '+random.choice(['Pro','Classic','Essential','Plus','Studio']),Category=cat,Subcategory=sub,UnitPrice=price,UnitCost=cost))
write('DimProduct.csv',products)
regions={'North':['Tangier','Tetouan','Al Hoceima'],'Central':['Casablanca','Rabat','Kenitra','Mohammedia'],'South':['Agadir','Marrakech','Laayoune'],'East':['Fes','Oujda','Meknes']}
geo=[]
for i,(reg,city) in enumerate([(r,c) for r,cs in regions.items() for c in cs],1): geo.append(dict(GeographyKey=i,Region=reg,City=city,Country='Morocco'))
write('DimGeography.csv',geo)
customers=[]
for i in range(1,1201):
 customers.append(dict(CustomerKey=i,CustomerID=f'C{i:05}',CustomerName=f'{random.choice(["Amine","Sara","Youssef","Salma","Omar","Lina","Adam","Nour"])} {random.choice(["Alaoui","Bennani","Idrissi","El Fassi","Tazi","Khalil"])} {i:03}',Segment=random.choice(['Consumer','Corporate','Small Business']),GeographyKey=random.choice(geo)['GeographyKey'],SignupDate=(datetime.date(2020,1,1)+datetime.timedelta(days=random.randrange(0,1826))).isoformat()))
write('DimCustomer.csv',customers)
ship=[dict(ShippingKey=i,ShipMode=m,Carrier=c) for i,(m,c) in enumerate([('Standard','Atlas Post'),('Express','Maghreb Express'),('Same Day','CityDash'),('Economy','Atlas Post')],1)]; write('DimShipping.csv',ship)
dates=[]
d=datetime.date(2021,1,1); end=datetime.date(2024,12,31)
while d<=end:
 dates.append(dict(DateKey=int(d.strftime('%Y%m%d')),Date=d.isoformat(),Year=d.year,Quarter=f'Q{(d.month-1)//3+1}',MonthNumber=d.month,Month=d.strftime('%B'),MonthShort=d.strftime('%b'),YearMonth=d.strftime('%Y-%m'),Weekday=d.strftime('%A'),Day=d.day)); d+=datetime.timedelta(days=1)
write('DimDate.csv',dates)
# 20k transaction lines, unique order ids with stable order-level customer/date/status
rows=[]
for i in range(1,20001):
 dt=datetime.date(2021,1,1)+datetime.timedelta(days=random.randrange(1461)); p=random.choice(products); c=random.choice(customers); g=next(x for x in geo if x['GeographyKey']==c['GeographyKey']); q=random.randint(1,8); disc=round(random.choice([0,0,.05,.1,.15,.2]),2); sales=round(q*p['UnitPrice']*(1-disc),2); cost=round(q*p['UnitCost'],2); status=random.choices(['Delivered','Pending','Cancelled'],[.84,.09,.07])[0]; delivery=(dt+datetime.timedelta(days=random.randint(1,9))).isoformat() if status=='Delivered' else ''
 rows.append(dict(SalesLineKey=i,OrderID=f'O{(i-1)//2+1:06}',OrderDate=dt.isoformat(),DateKey=int(dt.strftime('%Y%m%d')),DeliveryDate=delivery,ProductKey=p['ProductKey'],CustomerKey=c['CustomerKey'],GeographyKey=c['GeographyKey'],ShippingKey=random.choice(ship)['ShippingKey'],Quantity=q,UnitPrice=p['UnitPrice'],UnitCost=p['UnitCost'],DiscountPct=disc,SalesAmount=sales,CostAmount=cost,ProfitAmount=round(sales-cost,2),OrderStatus=status,Region=g['Region'],City=g['City']))
write('FactSales.csv',rows)
colors=['#FF003F','#FF8FAE','#AD0030','#59000F','#BC6C82','#D94A6B','#F2B7C5','#8F1735','#FFFFFF','#A8A8A8']
theme={'name':'Rose Sales Analytics','dataColors':colors,'background':'#080808','foreground':'#FFFFFF','tableAccent':'#FF003F','good':'#FF8FAE','neutral':'#BC6C82','bad':'#AD0030','visualStyles':{'*':{'*':{'background':[{'color':{'solid':{'color':'#111111'}},'transparency':0}],'border':[{'show':True,'color':{'solid':{'color':'#59000F'}},'radius':8}]}}}}
(R/'theme'/'Rose_Sales_Analytics.json').write_text(json.dumps(theme,indent=2),encoding='utf-8')
(R/'scripts'/'generate_data.py').write_text(Path(__file__).read_text(encoding='utf-8'),encoding='utf-8')
print('created',len(rows),'fact rows',len(dates),'dates')
