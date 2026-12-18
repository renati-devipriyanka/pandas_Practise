from pandas import *
df=read_csv("sales7_dates.csv")
print(df)
df["Pur_Date"]=to_datetime(df["Pur_Date"])
df["Pur_Day"]=df["Pur_Date"].dt.date
print()
print(df)
r=df.groupby("Pur_Day")["Product_Name"]
s=r.count()
print()
print(s)