import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df.dtypes)
print()
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
print()
print(df.dtypes)