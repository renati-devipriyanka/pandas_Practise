import pandas as pd
class DataFrame1:
	def dataframe(self):
		d=pd.read_csv("files/sales1.csv")
		return d
d1=DataFrame1()
a=d1.dataframe()
print(a)
print(d1.dataframe())