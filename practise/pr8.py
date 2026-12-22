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
print("Create a new column called Annual_Salary")
df["Annual_salary"]=df["Salary"]*12
print(df)
print()
print("Create a column called Experience_Level")
def level(x):
	if x["Experience"]==0:
		return "Training"
	elif x["Experience"]>1 and x["Experience"]<3:
		return "Fresher"
	else:
		return "Experienced"
df["Experience_level"]=df.apply(level,axis=1)
print()
print(df)
print()
print("Create a column called Salary_Category")

