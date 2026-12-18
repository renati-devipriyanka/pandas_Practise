import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df)
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
df["Pur_Year"]=df["Pur_Date"].dt.year
df["Pur_Month"]=df["Pur_Date"].dt.month
df["Pur_Day"]=df["Pur_Date"].dt.day
print()
print(df)