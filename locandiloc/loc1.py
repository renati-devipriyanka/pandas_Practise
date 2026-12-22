import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
df.set_index("Product name",inplace=True)
print(df)
a=["Google Phone"]
print(df.loc[a])