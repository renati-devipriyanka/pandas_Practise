import pandas as pd
df=pd.read_csv("files/sales5.csv")

r=df.groupby(["Mail_Id"])
print()
print(df)
print()
print(r.size())