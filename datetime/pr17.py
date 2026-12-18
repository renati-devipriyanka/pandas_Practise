from pandas import *
df=read_csv("sales7_dates.csv")
print(df)
print()
df["Pur_Date"]=to_datetime(df["Pur_Date"])
con1=df["Pur_Date"]>"2019-01-01"
con2=df["Pur_Date"]<"2019-01-03"
print(df[con1 & con2])
