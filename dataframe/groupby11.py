import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
a=["Customer_Id","Date"]
r=df.groupby(a,as_index=False)["Date"]
s=r.size()
print()
print(s)