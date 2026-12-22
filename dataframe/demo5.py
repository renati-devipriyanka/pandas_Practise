import pandas as pd


df=pd.read_json("files/sales1.json")
print(df)

df.columns = ["customer_name" if i == "cust_name" else i for i in df.columns]
print(df.loc[2:5,"order_id":"product"])

	