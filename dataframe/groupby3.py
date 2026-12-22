import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
print()
r=df.groupby(["Customer_Id"])
print(r.size())

