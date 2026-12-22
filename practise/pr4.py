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
print("Find employees whose age is greater than 25")
print()
a=df.loc[df["Age"]>25]
print(a)
print("Find employees whose salary is greater than ₹40,000")
print()
print(df.loc[df["Salary"]>40000])
print("Find employees whose salary is between ₹30,000 and ₹50,000")
con1=df["Salary"]>30000 
con2=df["Salary"]<50000
print()
print(df.loc[con1 & con2])
print("Find employees working in the IT department")
print()
print(df.loc[df["Department"]=="IT"])
print()
print(df)
print("Find employees from Hyderabad")
print(df.loc[df["City"]=="Hyderabad"])
print()
print("Find employees from Hyderabad who work in IT")
print(df.loc[(df["City"]=="Hyderabad") & (df["Department"]=="IT")])
print("Find employees whose performance is greater than 80")
print()
print(df.loc[df["Performance"]>80])
print("Find employees with experience greater than 3 years")
print()
print(df.loc[df["Experience"]>3])
print("Find employees who are Active and have salary greater than ₹40,000")
print()
print(df.loc[(df["Status"]=="Active") & (df["Salary"]>40000)])
print()
print("find employees who are either from Hyderabad or Chennai")
print(df.loc[(df["City"]=="Hyderabad")|(df["City"]=="Chennai")])








