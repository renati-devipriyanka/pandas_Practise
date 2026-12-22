import pandas as pd
df=pd.read_csv("files/sales4.csv")
print(df)
con=df["Product_Cost"]>65000
print(df[con])