import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
a=["Mail_Id","Date"]
r=df.groupby(a)["Date"]
print()
print(r.size())