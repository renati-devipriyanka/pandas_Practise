import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
a=df["Product name"]=="Apple iPad 10.2-inch"
df1=df[a]
df1.reset_index(inplace=True)
df1.to_csv("result.csv")