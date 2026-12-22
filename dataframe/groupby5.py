import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
a=["Date","Product_Name"]
r=df.groupby(a)["Date"]
print(r.count())