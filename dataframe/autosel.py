import pandas as pd
df=pd.read_csv("files/sales1.csv")
print(df)
print()
print(df.select_dtypes(include=str).drop(columns=["Customer Name"]))
