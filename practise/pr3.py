import pandas as pd
data = {
    "Emp_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112],
    
    "Name": ["Priya", "Rahul", "Anu", "Kiran", "Sneha", "Rahul",
             "Arjun", "Meena", "Anu", "Vikram", "Divya", "Kiran"],
    
    "Age": [22, 25, None, 28, 24, 25, 30, None, 23, 27, 26, 28],
    
    "City": ["Hyderabad", "Mumbai", "Delhi", "Hyderabad", None, "Mumbai",
             "Chennai", "Delhi", "Hyderabad", "Pune", None, "Chennai"],
    
    "Salary": [35000, 45000, 30000, None, 40000, 45000,
               55000, 32000, None, 48000, 42000, 50000],
    
    "Department": ["IT", "HR", "IT", "Finance", "HR", "HR",
                   "IT", None, "Finance", "IT", "HR", "Finance"],
    
    "Joining_Date": ["2022-01-15", "2021-06-20", "2023-03-10",
                     None, "2022-08-25", "2021-06-20",
                     "2020-11-05", "2023-01-18", "2022-12-12",
                     None, "2021-09-30", "2020-11-05"],
    
    "Performance": [85, 72, None, 91, 68, 72,
                     95, 78, 88, None, 81, 91],
    
    "Experience": [1, 3, 0, 5, 2, 3, 7, None, 2, 4, 3, 5],
    
    "Status": ["Active", "Active", "Inactive", "Active", None, "Active",
               "Active", "Inactive", "Active", "Active", "Inactive", "Active"]
}
df=pd.DataFrame(data)
print(df)
print()
print("Convert Joining_Date into a proper datetime datatype")
df["Joining_Date"]=pd.to_datetime(df["Joining_Date"])
print(df.dtypes)
print()
print("Find the earliest joining date")
df.sort_values(by="Joining_Date",inplace=True)
print(df.head(1))
print()
print("Find the latest joining date")
df.dropna(subset="Joining_Date",inplace=True)
print(df.tail(1))
print()
print("""Extract the year from Joining_Date.
Extract the month from Joining_Date.
Extract the day from Joining_Date.""")
df["Joining_Year"]=df["Joining_Date"].dt.year
df["Joining_Month"]=df["Joining_Date"].dt.month
df["Joining_Day"]=df["Joining_Date"].dt.day
print()
print(df)
print("Find employees who joined in 2022")
con=df["Joining_Year"]==2022
print(df.loc[con])
print("Find employees who joined after 2021")
con1=df["Joining_Year"]>2021
print()
print(df.loc[con1])
print()
print("Find employees who joined between 2021 and 2023")
con2=df["Joining_Year"]>2021
con3=df["Joining_Year"]<2023
print(df.loc[con2 & con3])
print("Sort employees according to joining date")
df.sort_values(by="Joining_Date",inplace=True)
print()
print(df)
print()
print("Find the number of employees who joined in each year")
print(df["Joining_Year"].value_counts())



