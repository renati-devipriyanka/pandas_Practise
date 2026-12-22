import pandas as pd
d1 = {
	"Employee": ["Nireekshan", "Veeru", "Lavanya", "Pradhan"],
	"Group": ["Development", "Testing", "Testing", "HR"]
}
d2 = {
	"Employee": ["Lavanya", "Nireekshan", "Veeru", "Pradhan"],
	"Hire_date": [2010, 2012, 2014, 2016]
}
df1=pd.DataFrame(d1)
df2=pd.DataFrame(d2)
r=pd.merge(df1,df2)
print(df1)
print()
print(df2)
print()
print(r)