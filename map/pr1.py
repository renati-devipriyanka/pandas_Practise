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
df["Gender"]=df["Gender"].map(lambda x: "Female" if x=="F" else "Male")
print()
df["Performance"]=df["Performance"].map({"A":"Excellent","B":"Good","C":"Average"})
df["Department"]=df["Department"].map({"IT":"Informatin Technology","HR":"Human Resources","Finance":"Financial Service"})
print(df)
print()
print("Dictionary Mapping")
d={
 101:"Hyderabad",102:"Chennai",103:"Bangalore",104:"Mumbai"
}
df["City_Code"]=df["City_Code"].map(d)
print()
print(df)

df["Salary_Grade"]=df["Salary"].map(d)
print()
print(df)