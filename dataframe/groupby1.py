import pandas as pd
d = {
	"Product": ["Samsung", "Nokia", "Samsung", 	"Motorola", "Nokia", "Samsung", "Samsung"],

	"Orders": [2, 4, 3, 4, 6, 7, 3]
}
df=pd.DataFrame(d)
print(df)
print()
r=df.groupby(["Product"])
s=r.count()
print(s)
print()
print(r.size())
print(r.sum())
