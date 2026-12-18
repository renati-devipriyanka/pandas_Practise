import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df)
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
df["Pur_Day"]=df["Pur_Date"].dt.day_name()
print(df)