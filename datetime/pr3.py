import pandas as pd
df=pd.read_csv("sales7_dates.csv",parse_dates=["Pur_Date"])

print(df.dtypes)