import numpy as np
import pandas as pd
data = {
    "Emp_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112],
    "Name": [
        "Anil", "Priya", "Rahul", "Sneha", "Kiran", None,
        "Arjun", "Meena", "Ravi", "Priya", "Suresh", "Divya"
    ],
    "Age": [
        25, 28, None, 32, 24, 29,
        35, None, 27, 28, 31, 26
    ],
    "Gender": [
        "Male", "Female", "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female", "Male", "Female"
    ],
    "City": [
        "Hyderabad", "Delhi", "Mumbai", None, "Hyderabad", "Chennai",
        "Delhi", "Mumbai", "Hyderabad", "Delhi", None, "Chennai"
    ],
    "Department": [
        "IT", "HR", "Finance", "IT", None, "Sales",
        "IT", "HR", "Finance", "IT", "Sales", None
    ],
    "Salary": [
        45000, 52000, 48000, None, 40000, 55000,
        70000, 50000, None, 60000, 58000, 42000
    ],
    "Joining_Date": [
        "2022-01-15", "2021-03-20", "2023-06-10", "2020-08-25",
        None, "2022-11-12", "2019-04-18", "2021-09-30",
        "2023-01-05", "2020-12-15", None, "2022-07-22"
    ],
    "Experience": [
        2, None, None, None, 2, None,
        None, None, 1, None, None,None
    ],
    "Performance": [
        85, 90, None, 72, 88, 95,
        91, None, 76, 89, 93, 80
    ],
    "Status": [
        "Active", "Active", "Inactive", "Active", "Active", None,
        "Active", "Inactive", "Active", "Active", "Inactive", "Active"
    ]
}
df=pd.DataFrame(data)
print(df)
print()
print("Find the number of missing values in each column")
print(df.isna().sum())
print()
print("Find the total number of missing values in the DataFrame")
a=df.isna().sum()
print(a.sum())
print()
print("Find which rows contain missing values")
a=df[df.isna().any(axis=1)]
print(a)
print()
print("Find which columns contain missing values.")
b=df.isna().sum()
con=b.values>0
print(b[con].index)
"""Replace missing Age values with the mean age.
Replace missing Salary values with the median salary.
Replace missing City values with "Unknown".
Replace missing Department values with "Not Assigned".
Replace missing Status values with "Inactive"""
df.fillna({"Age":df["Age"].mean(),"Salary":df["Salary"].median(),"City":"Unknown","Department":"Not Assigned","Status":"Inactive"},inplace=True)
print(df)
df_new=df.dropna()
print()
print(df_new)
df2=df.dropna(subset="Salary")
print()
print(df2)
print("Remove rows containing missing values")
df["Joining_Date"]=pd.to_datetime(df["Joining_Date"])
print(df)
nan_cot=df.isna().sum()

for i in nan_cot.index:
	if nan_cot[i]>nan_cot.quantile(0.75):
		df.drop(i,axis=1,inplace=True)
print(df)

for i in df.columns:
	if df[i].isna().sum()>(len(df)*0.70):
		df.drop(i,axis=1,inplace=True)
print(df)




