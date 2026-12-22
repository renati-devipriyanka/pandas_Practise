import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
a=df.index
i=900
if i in a:
	print(df.iloc[i])
else:
	print("index out of range")
