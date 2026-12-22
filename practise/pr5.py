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
        2, 4, 1, 6, 2, None,
        8, 4, 1, 6, 5, 3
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
print("Sort the DataFrame by Salary in ascending order")
a=df.sort_values(by="Salary")
print(a)
print()
print("Sort by Salary in descending order")
a=df.sort_values(by="Salary",ascending=False)
print(a)
print()
print("Sort by Age and then Salary")
b=df.sort_values(by=["Age","Salary"])
print(b)
print()
print("Sort by Department alphabetically")
c=df.sort_values(by="Department")
print(c)
print("Sort by Performance from highest to lowest")
print()
d=df.sort_values(by="Performance",ascending=True)
print(d)
print("Find the employee with the highest salary")
print()
print(a.head(1))
print()
print("Find the employee with the lowest salary")
df.dropna(subset="Salary",inplace=True)
e=df.sort_values(by="Salary")
print(e.head(1))
print()
print("Find the top 3 employees based on performance")
f=df.sort_values(by="Performance",ascending=True)
print(f.head(3))

