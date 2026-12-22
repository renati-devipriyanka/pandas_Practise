import pandas as pd
d1 = {
	"Employee": ["Nireekshan", "Veeru", "Lavanya", "Pradhan"],
	"Group": ["Development", "Testing", "Testing", "HR"]
}
d2 = {
	"Group": ["Testing", "Testing", "Development","Development", "HR", "HR"],
	"Skills": ["Manual", "Automation", "Coding", "Logical","Spreadsheets", "Organization"]
}
df1=pd.DataFrame(d1)
df2=pd.DataFrame(d2)
r=pd.merge(df1,df2)
print(df1)
print()
print(df2)
print()
print(r)