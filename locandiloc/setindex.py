import pandas as pd
df=pd.read_csv("sales2.csv")
print(id(df))
df.set_index("Product name",inplace=True)
print(id(df))

