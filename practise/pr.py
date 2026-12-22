import pandas as pd
d = {
    "Department": [
        "Data Science", "Java", "Python", "Mern", "Data Science","Java", "Python", "Mern", "Data Science", "Java"],
    "Salary": [20000, 25000, 30000, 35000, 40000,25000, 20000, 28000, 38000, 50000]
}
df=pd.DataFrame(d)
print(df)
print()
print(df.groupby("Department")["Salary"].mean().round(2))
print()

for i in df["Department"].unique():
	avg=df.loc[df["Department"]==i,"Salary"].mean().round(2)
	print(i,avg)
