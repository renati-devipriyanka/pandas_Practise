import pandas as pd
data = {
'Product': ['Samsung', 'iPhone', 'Motorola'],
'Status': ['Success', 'Success', 'Failed'],
'Cost': [10000, 50000, 15000],
}
df=pd.DataFrame(data)
print(df)
df['Pur_Date']=pd.date_range("2026-01-01",periods=3)
print()
print(df)
