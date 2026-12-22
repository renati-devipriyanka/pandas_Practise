import pandas as pd
data = {
    "Emp_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112,101],
    
    "Name": ["Priya", "Rahul", "Anu", "Kiran", "Sneha", "Rahul",
             "Arjun", "Meena", "Anu", "Vikram", "Divya", "Kiran","Priya"],
    
    "Age": [22, 25, None, 28, 24, 25, 30, None, 23, 27, 26, 28,22],
    
    "City": ["Hyderabad", "Mumbai", "Delhi", "Hyderabad", None, "Mumbai",
             "Chennai", "Delhi", "Hyderabad", "Pune", None, "Chennai","Hyderabad"],
    
    "Salary": [35000, 45000, 30000, None, 40000, 45000,
               55000, 32000, None, 48000, 42000, 50000,35000],
    
    "Department": ["IT", "HR", "IT", "Finance", "HR", "HR",
                   "IT", None, "Finance", "IT", "HR", "Finance","IT"],
    
    "Joining_Date": ["2022-01-15", "2021-06-20", "2023-03-10",
                     None, "2022-08-25", "2021-06-20",
                     "2020-11-05", "2023-01-18", "2022-12-12",
                     None, "2021-09-30", "2020-11-05","2022-01-15"],
    
    "Performance": [85, 72, None, 91, 68, 72,
                     95, 78, 88, None, 81, 91,85],
    
    "Experience": [1, 3, 0, 5, 2, 3, 7, None, 2, 4, 3, 5,1],
    
    "Status": ["Active", "Active", "Inactive", "Active", None, "Active",
               "Active", "Inactive", "Active", "Active", "Inactive", "Active","Active"]
}
df=pd.DataFrame(data)
print(df)
print()
c=df.duplicated()
print(df[c])
print()
print("Find duplicates based only on Name")
d=df.duplicated(subset="Name")
print(df[d])
print()
print("Find duplicates based on Name and Age")
e=df.duplicated(subset=["Name","Age"])
print(df[e])
print()
print("Count how many duplicate rows exist")
c=df.duplicated()
print(len(df[c]))
print()
print("Remove duplicate rows")
d=df.drop_duplicates()
print(d)
print()
print("Remove duplicates based only on Name")
f=df.drop_duplicates(subset="Name")
print(f)
print()
print(df)
print()
print("Keep the first occurrence of duplicate names")
print(f)
print()
print("Keep the last occurrence of duplicate names")
g=df.duplicated(subset="Name")
print(df[g])


