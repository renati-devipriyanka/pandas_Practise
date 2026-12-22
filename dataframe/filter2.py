import pandas as pd
df=pd.read_csv("files/sales4.csv")
print(df)
print()
con1=df['Product_Cost']>50000
con2=df['Product_Name']=="iPhone 11"
print(df[con1 & con2])
