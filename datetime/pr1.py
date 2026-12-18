from pandas import *
df=read_csv("sales7_dates.csv",parse_dates=["Pur_Date"])

print(df)
print()
print(df.dtypes)