import pandas as pd
df=pd.read_csv("sales2.csv")
print(df)
print()
a=df["Product name"]=="Bose SoundSport Headphones"
df1=df[a]
df1.reset_index(inplace=True)
df1.to_csv("result2.csv")
