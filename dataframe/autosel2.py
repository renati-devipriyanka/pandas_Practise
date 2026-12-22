import pandas as pd
df=pd.read_csv("files/sales1.csv")
print(df)
result=df.select_dtypes(include=int).columns.tolist()+["Customer Name"]
print(df[result])
