import pandas as pd
data = {
"Product": ["Samsung", "iPhone", "Motorola"],
"Status": ["Success", "Success", "Failed"],
"Cost": [10000, 50000, 15000],
"PurDate": ["20260804","20260803","20260904"]

}
df=pd.DataFrame(data)
print(df)
df["PurDate"]=pd.to_datetime(df["PurDate"])
print(df)