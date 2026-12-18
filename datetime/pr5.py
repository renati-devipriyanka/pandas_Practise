import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df.dtypes)
print()
df["Pur_Date"]=df['Pur_Date'].astype('datetime64[ns]')
print(df.dtypes)