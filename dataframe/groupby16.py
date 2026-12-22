import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
d={
    "Mail_Id":"count",
    "Customer_Id":"count",
    "Mail_Id":"size",
    "Product_Cost":sum
}
a=["Date","Mail_Id"]
s=df.groupby(a)
r=s.agg(d)
print(r)