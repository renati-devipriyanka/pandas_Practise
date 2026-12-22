import pandas as pd
d = {
    "Department": [
        "Data Science", "Java", "Python", "Mern", "Data Science","Java", "Python", "Mern", "Data Science", "Java"],
    "Salary": [20000, 25000, 30000, 35000, 40000,25000, 20000, 28000, 38000, 50000],
	"City":["Pune","Hyd","Chennai","Pune","Hyd","Chennai","Pune","Hyd","Chennai","Banglore"]
}
df=pd.DataFrame(d)
for i in df.columns:
	print(i,len(df[i].dropna().unique()))
res=df.apply(lambda c:len(c.dropna().unique()))
print(res)
df.columns=["Salary","Department","City"]
print(df)