import pandas as pd
df=pd.read_csv("files/fruits1.csv")
a=df.head()
print(a)
print(a.dropna())