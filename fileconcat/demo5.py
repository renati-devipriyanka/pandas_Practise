import os
p="./files"
file=os.listdir(p)
for f in file:
	if f.endswith(".csv"):
		print(f)