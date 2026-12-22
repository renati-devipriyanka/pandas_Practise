import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
df.set_index("Product name",inplace=True)
print()
print(df)
a=["27in FHD Monitor","20in Monitor"]
print(df.loc[a,"Order id":"Customer name"])