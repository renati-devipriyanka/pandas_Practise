import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df)
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
df["Pur_Day"]=df["Pur_Date"].dt.date
df["Pur_Time"]=df["Pur_Date"].dt.time
df.drop("Pur_Date",axis=1,inplace=True)
print(df)
