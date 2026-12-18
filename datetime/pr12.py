import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df)
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
print()
df["Pur_Time"]=df["Pur_Date"].dt.time
print(df)