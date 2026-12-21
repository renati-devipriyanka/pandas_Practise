import pandas as pd
def dataframe():
	d=pd.read_csv("files/sales1.csv")
	return d
df=dataframe()
print(df)
