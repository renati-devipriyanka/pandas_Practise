s=[10,20,30,3.4,2.7,"Raju","Rani"]
print(s)
for i in s:
	if isinstance(i,(str,float)):
		print(i)