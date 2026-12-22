import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
print()
print(df.iloc[0:5,0:2])