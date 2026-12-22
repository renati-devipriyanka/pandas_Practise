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
#Basics DataFrame Operations
df=pd.DataFrame(data)
print(df)
print()
print("The first 5 rows")
print(df.head())
print()
print("The last 5 rows")
print(df.tail())
print()
print("The random 3 rows")
print(df.sample(3))
print()
print("the number of rows and columns")
print(df.shape)
print()
print("the dimensions of the dataframe")
print(df.ndim)
print()
print("the data types of all columns")
print(df.dtypes)
print()
print("the total number of elements")
print(df.size)
print()
print("display the column names")
print(df.columns)
print()
print("display the index")
print(df.index)
print()
print("Statistical summary of numerical columns")
print(df.describe().round(2))
print()
print("selecting Data")
print()
print("select coulmn Name")
print(df["Name"])
print()
print("select columns Name,age,Salary")
print(df[["Name","Age","Salary"]])
print()
print("Select the first 5 rows.")
print(df[0:5])
print()
print("Select rows from index 3 to index 8")
print(df[3:9])
print()
print("Select the employee whose Emp_ID is 107")
print(df[df["Emp_ID"]==107])
print()
print("Select Name and Salary for employees from Hyderabad")
con=df["City"]=="Hyderabad"
print(df[con][["Name","Salary"]])
print()