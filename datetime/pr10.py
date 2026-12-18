import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df.dtypes)
print()
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
df["Pur_Date"]=df["Pur_Date"].dt.strftime("%Y-%m-%d")
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
print(df.dtypes)
df["Pur_Year"]=df["Pur_Date"].dt.year
print()
print(df)
print()

