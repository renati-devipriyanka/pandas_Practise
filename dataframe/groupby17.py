import pandas as pd
df=pd.read_csv("files/sales5.csv")
print(df)
g=df.groupby("Mail_Id").count()
print(g)
print()

g=df.groupby("Product_Name").size()
print(g)
print()

g=df.groupby("Product_Name")["Product_Cost"].sum()
m=g.mean()
print(m)
print()
print(g)
print()
print(g[g>m])


g=df.groupby("Product_Name",as_index=False)
d={
	"Product_Cost":[min,max,sum]

}
print()
print(g.agg(d))