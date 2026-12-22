import pandas as pd
d1 = {
	"Id": [1, 2, 3, 4, 5, 6],
	"Name": ["Pradhan", "Venu", "Madhurima", "Nireekshan",
	"Shafi", "Veeru"],
	"Subject": ["English", "Java", "Html", "Python", "C", "dotnet"]
}
d2 = {
	"Id": [11, 12, 13, 14, 15, 16,17],
	"Name": ["Srinu", "Sumanth", "Neelima", "Daniel", "Arjun","Veeru","Ramya"],
	"Subject": ["Java", "Html", "Cpp", "Python", "C", "dot net","Python"]
}

df1=pd.DataFrame(d1)
df2=pd.DataFrame(d2)
r=pd.merge(df1,df2,on="Subject",how="inner")
print(df1)
print()
print(df2)
print()
print(r)
