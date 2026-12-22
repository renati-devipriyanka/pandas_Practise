import pandas as pd
d={
	"Salary":[10000,30000,35000,50000,75000,None,55000],
	"Department":["Data Science","Java",None,"Data Science",None,"Python","C"],
	"City":["Hyd","Pune","Chennai","Mumbai","Hyd","Pune","Chennai"],
	"Experience":[1,3,2,4,4,1,2]
}
df=pd.DataFrame(d)
print(df)
a=df["Department"].isna().sum()
print(a)
"""
df.set_index(["Department","City"],inplace=True)
print()
print(df)
print()
ds_df=df.loc["Data Science"]
"""



