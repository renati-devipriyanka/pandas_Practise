import pandas as pd
l=[["ramya",11],["renu",12],["balu",13],["sagar",14],["arjun",15],["kumari",16],
	["akshay",17],["rajan",18]]
col=["name","age"]
df=pd.DataFrame(l,columns=col)
print(df)