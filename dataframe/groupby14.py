import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
print()
r=df.groupby('Product_Name')['Product_Cost']
s=r.sum()
print(s)