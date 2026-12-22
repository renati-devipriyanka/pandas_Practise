import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
r=df.groupby(["Product_Name"])["Product_Cost"]
print()
print(r.sum())