import pandas as pd
df=pd.read_csv("files/sales1.csv")
print(df)
col=["Customer Name","Product"]
for i in col:
	if i in df.columns:
		print(df[i])

print(df[col])