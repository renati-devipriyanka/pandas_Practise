import pandas as pd
df=pd.read_csv("files/sales4.csv")
print(df)
con=df["Product_Name"].duplicated()
print(df[con])