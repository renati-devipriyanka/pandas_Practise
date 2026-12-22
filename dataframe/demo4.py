import pandas as pd
data = {
"Product": ["Samsung", "iPhone", "Motorola"],
"Status": ["Success", "Success", "Failed"],
"Cost": [10000, 50000, 15000],
"PurDate": ['02Sep2019','11Sep2019','02Sep2019'],
}
df = pd.DataFrame(data)
df['PurDate'] = pd.to_datetime(df['PurDate'])
df['PurDate']=df['PurDate'].dt.strftime("%m-%Y-%d")
print(df.head())
print()
print(df.dtypes)