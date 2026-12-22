import pandas as pd
df=pd.read_csv("files/sales4.csv")
print(df)
con1=df["Product_Cost"]>70000
con2=df["Product_Name"]=="iPhone 11"
print(df[con1 & con2].loc[:,])
print(df.loc[con1 & con2])