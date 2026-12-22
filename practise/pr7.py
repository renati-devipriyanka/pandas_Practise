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
print(""" Replace "Hyderabad" with "HYD".
Replace "Mumbai" with "BOM".
Replace "Active" with "Yes" and "Inactive" with "No".
Replace "IT" with "Information Technology".
Replace different values in different columns using replace()""")
df.replace({'City':{'Hyderabad':'HYD','Mumbai':'BOM'},'Status':{"Active":"Yes","Inactive":"No"},'Department':{'IT':'Information Technology'},
'Experience':{0:"New Join",1:"Fresher",3:"Average Experience",7:"Senior"}},inplace=True)
print()
print(df)
print()
print("""Convert Emp_ID into string datatype.
Convert Age into an appropriate numeric datatype.
Convert Status into a categorical datatype.
Check the datatype after conversion""")
df.dropna(subset='Age',inplace=True)
df["Emp_ID"]=df["Emp_ID"].astype("str")
df["Age"]=df["Age"].astype("int64")
print()
print(df.dtypes)