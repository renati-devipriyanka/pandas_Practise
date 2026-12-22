import pandas as pd
df=pd.read_csv('files/sales5.csv')
print(df)
r=df.groupby('Date')['Product_Cost']
s=r.sum()
print()
print(s.sort_values())
