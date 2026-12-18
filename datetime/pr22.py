import pandas as pd
"""
df = pd.DataFrame({
    "date": ["2026-01-15", "2026-02-30", "2026-03-10"]
})

df["date"] = pd.to_datetime(df["date"])


import pandas as pd
data = {
"Product": ["Samsung", "iPhone", "Motorola"],
"Status": ["Success", "Success", "Failed"],
"Cost": [10000, 50000, 15000],
"PurDate": ['02092019','13092019','21092019'],
}
df = pd.DataFrame(data)
df['PurDate'] = pd.to_datetime(df['PurDate'],format = '%d%m%Y')
print(df.head())
print()
print(df.dtypes)
df = pd.DataFrame({
    "date": ["2026-01-10", "hello", "2026-03-15"]
})

df["date"] = pd.to_datetime(df["date"])"""


data = {
'Product': ['Samsung', 'iPhone', 'Motorola'],
'Status': ['Success', 'Success', 'Failed'],
'Cost': [10000, 50000, 15000],
'PurDate': ['2018-01-01','2018-01-02','2018-01-03'],
}
df = pd.DataFrame(data)
df['PurDate'] = pd.to_datetime(df['PurDate'])
print(df.head())
print()
print(df["PurDate"].dt.day_name())
print(df["PurDate"])


