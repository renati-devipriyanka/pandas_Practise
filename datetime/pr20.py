import pandas as pd
data = {
'Product': ['Samsung', 'iPhone', 'Motorola'],
'Status': ['Success', 'Success', 'Failed'],
'Cost': [10000, 50000, 15000],
'PurDate': ['hello','hi','2022 04 05'],
}
df=pd.DataFrame(data)
print(df.dtypes)
print()
df["PurDate"]=pd.to_datetime(df["PurDate"])
print(df.dtypes)

