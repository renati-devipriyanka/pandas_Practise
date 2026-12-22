import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)

a=df["Product name"]=="27in FHD Monitor"
print(df.loc[a])
