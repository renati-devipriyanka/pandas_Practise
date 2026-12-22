import pandas as pd
df=pd.read_csv("files/sales1.csv")
print(df)
print("Multiple Columns")
col=["Customer Name","Product"]
print(df[col])
