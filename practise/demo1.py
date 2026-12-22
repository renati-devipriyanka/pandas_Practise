import pandas as pd
data = {
    "Name": ["Anu", "Ravi", "Priya", "Kiran", "Sneha", "Arjun"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Age": [22, 25, 23, 28, 24, 26],
    "Salary": [35000, 42000, 38000, 50000, 45000, 48000],
    "Experience": [1, 3, 2, 5, 3, 4],
    "City": ["Hyderabad", "Mumbai", "Hyderabad", "Delhi", "Mumbai", "Chennai"]
}
df=pd.DataFrame(data)
print(df)

# 1. Find the average salary for each department.
a=df.groupby(by=['Department'])["Salary"].mean().round(2)
print()
print(a)

# 2. Find the total salary for each department.
a=df.groupby(by=["Department"])["Salary"].sum()
print()
print(a)
# 3. Find the maximum salary in each department.
a=df.groupby(by=["Department"])["Salary"].max()
print()
print(a)
# 4. Find the minimum salary in each department.
a=df.groupby(by=["Department"])["Salary"].min()
print()
print(a)
# 5. Count the number of employees in each department.
a=df.groupby(by=["Department"])["Name"].count()
print()
print(a)

# 6. Find the average age of employees in each department.
a=df.groupby(by=["Department"])["Age"].mean().round(2)
print()
print(a)

# 7. Find the average experience of employees in each department.
a=df.groupby(by=["Department"])["Experience"].mean().round(2)
print()
print(a)
# 8. Find the total salary paid in each city.
a=df.groupby(by=["City"])["Salary"].sum()
print()
print(a)
# 9. Find the average salary for each city.
a=df.groupby(by=["City"])["Salary"].mean()
print()
print(a)
# 10. Find the number of employees in each city.
a=df.groupby(by=["City"])["Name"].count()
print()
print(a)
# 11. Find the maximum salary for each city.
a=df.groupby(by=["City"])["Salary"].max()
print()
print(a)
# 12. Find the minimum salary for each city.
a=df.groupby(by=["City"])["Salary"].min()
print()
print(a)

# 13. Find the average salary based on Department and City.
a=df.groupby(by=["Department","City"])["Salary"].mean()
print()
print(a)
# 14. Find the total salary based on Department and City.
a=df.groupby(by=["Department","City"])["Salary"].sum()
print()
print(a)
# 15. Find the number of employees based on Department and City.
a=df.groupby(by=["Department","City"])["Name"].count()
print()
print(a)
# 16. Find the average age and average salary for each department.
a=df.groupby(by=["Department"]).agg({'Age':'mean','Salary':'mean'}).round(2)
print()
print(a)

# 17. Find the minimum and maximum salary for each department.
a=df.groupby(by=["Department"]).agg({'Salary':['min','max']}).round(2)
print()
print(a)

# 18. Find the average salary, maximum salary, and minimum salary for each department.
a=df.groupby(by=["Department"]).agg({'Salary':['mean','max','min']}).round(2)
print()
print(a)

# 19. Find the total salary and average experience for each department.
a=df.groupby(by=["Department"]).agg({'Salary':sum,'Experience':'mean'})
print()
print(a)

# 20. Find the department having the highest average salary.
a=df.groupby(by=["Department"])['Salary'].mean().max()
print()
print("the department having the highest average salary",a)
# 21. Find the department having the lowest average salary.
a=df.groupby(by=["Department"])["Salary"].mean().min().round(2)
print()
print("the department having the lowest average salary",a)


# 22. Find the city having the highest average salary.
a=df.groupby(by=["City"])["Salary"].mean().max().round(2)
print()
print("the city having the highest average salary",a)

# 23. Find departments having more than 2 employees.
a=df.groupby(by=["Department"])["Name"].count()
print()
print(a[a>2])
# 24. Find departments whose average salary is greater than 40000.
a=df.groupby(by=["Department"])["Salary"].mean()
print()
print(a[a>4000])
# 25. Find the employee count and average salary for each department.
a=df.groupby(by=["Department"]).agg({"Name":'count','Salary':'mean'})
print()
print(a)



