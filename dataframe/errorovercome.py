import pandas as pd
df=pd.read_csv("files/sales1.csv")
print(df)
i="Customer Name"
if i in df.columns:
	print(df[i])