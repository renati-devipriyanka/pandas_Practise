import pandas as pd
df=pd.read_csv("sales7_dates.csv")
print(df)
df["Pur_Date"]=pd.to_datetime(df["Pur_Date"])
df["Pur_Day"]=df["Pur_Date"].dt.weekday
print(df)
print()
def weekday(row):
    if row["Pur_Day"]>4 and row["Pur_Day"]<=6:
        return "Weekend"
    else:
        return "Weekday"
df["Pur_Day1"]=df.apply(weekday,axis=1)
con=df["Pur_Day1"]=="Weekend"
print()
print(df.loc[con])
