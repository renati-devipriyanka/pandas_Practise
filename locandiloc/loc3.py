import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
print()
df.set_index("Product name",inplace=True)
print(df)
a=["Flatscreen TV"]
b=["Order id","Customer name","Product cost"]
print(df.loc[a,b])