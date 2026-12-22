import pandas as pd
d1 = {
	"Employee": ["Nireekshan", "Veeru", "Lavanya", "Pradhan"],
	"Group": ["Development", "Testing", "Testing", "HR"]
}
d2 = {
	"Employee": ["Lavanya", "Nireekshan", "Veeru", "Pradhan"],
	"Hire_date": [2010, 2012, 2014, 2016]
}
d3 = {
	"Group": ["Testing", "Development", "HR"],
	"supervisor": ["Shafi", "Daniel", "Neelima"]
}
df1=pd.DataFrame(d1)
df2=pd.DataFrame(d2)
df3=pd.DataFrame(d3)
r=pd.merge(df1,df2)
m=pd.merge(r,df3)
print(df1)
print()
print(df2)
print()
print(df3)
print()
print(m)
