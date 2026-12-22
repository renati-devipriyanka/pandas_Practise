import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
df.set_index("Product name",inplace=True)
print()
print(df)
a=["Samsung Galaxy S20","27in 4K Gaming Monitor"]
print(df.loc[a])