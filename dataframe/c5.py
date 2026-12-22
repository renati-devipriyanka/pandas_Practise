import pandas as pd
details=[["ramya",20,20000],["raju",23,22000],["priya",24,25000],
	["veeru",24,30000],["kiran",26,35000]]
col=["name","age","salary"]
i=[22,33,44,55,66]
df=pd.DataFrame(details,index=i,columns=col)
print(df)