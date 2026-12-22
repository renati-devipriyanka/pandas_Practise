import pandas as pd
data = {
    "Emp_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Priya", "Rahul", "Anu", "Kiran", "Sneha", "Arjun", "Meena", "Vikram"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance", "HR"],
    "Gender": ["F", "M", "F", "M", "F", "M", "F", "M"],
    "Experience": [2, 5, 1, 7, 3, 4, 6, 2],
    "Salary": [35000, 50000, 30000, 65000, 42000, 55000, 70000, 38000],
    "Performance": ["A", "B", "A", "C", "B", "A", "C", "B"],
    "City_Code": [101, 102, 101, 103, 104, 102, 103, 104]
}
df=pd.DataFrame(data)
print(df)
print()
df["Salary"]=df["Salary"].map(lambda x:x+(0.1*x))
print(df)
print()
df["Salary"]=df["Salary"].map(lambda x:x+5000)
print(df)
print()
df["Name"]=df["Name"].map(lambda x:x.upper())
print(df)
print()
df["len_name"]=df["Name"].map(lambda x:len(x))
print(df)
print()
df["years"]=df["Experience"].map(lambda x:"2 years" if x<3 else "more than 2 years")
print(df)
print()
