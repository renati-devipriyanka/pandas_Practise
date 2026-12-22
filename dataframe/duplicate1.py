import pandas as pd
d={
	"Name":["Raju","Ramya","Raju"],
	"Age":[16,17,16]
}
df=pd.DataFrame(d)
print(df)
print()
dups=df.duplicated()

print(df[dups])