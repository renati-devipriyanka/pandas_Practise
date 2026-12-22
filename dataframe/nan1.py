import pandas as pd
df=pd.read_csv("files/fruits1.csv")

df.info()
print(df.isna().sum())
