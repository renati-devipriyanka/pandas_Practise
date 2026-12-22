import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
a=df["Product name"]=="Flatscreen TV"
print(df.loc[a,"Customer name":"Customer id"])