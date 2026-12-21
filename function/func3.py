import pandas as pd
df=pd.read_csv("files/sales1.csv")
print(df)
result=df.select_dtypes(include=int)
result["Customer Name"]=df["Customer Name"]
print(result)
