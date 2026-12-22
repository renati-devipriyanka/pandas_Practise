import pandas as pd
df=pd.read_csv("files/sales4.csv")
print(df)
con1=df["Customer_Name"]=="Veeru"
con2=df["Customer_Id"]==1
print(df[con1 | con2])
print()
print(df[con1 & con2])