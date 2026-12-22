import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
print()
a=["Mail_Id","Product_Name"]
r=df.groupby(a,as_index=False)["Product_Name"]
s=r.size()
print(s)