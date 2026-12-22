import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
print()
a=["Date","Product_Name"]
r=df.groupby(a)["Date"]
print(r.count())
print()
r1=df.groupby(a)["Product_Name"]
print(r1.size())
