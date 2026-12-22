import pandas as pd
data={
	"Cust_Id":[1,2,3,4],
	"Name":["Joe","Henry","Sam","Max"]
}
df1=pd.DataFrame(data)
print(df1)
d={
	"Cust_Id":[3,1]
}
df2=pd.DataFrame(d)
print()
print(df2)
m=pd.merge(df1,df2,on="Cust_Id",how="outer",indicator=True).query('_merge !="both"').drop("_merge",axis=1)
print()
print(m)