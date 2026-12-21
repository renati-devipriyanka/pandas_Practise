import os
p='./files'
file=os.listdir(p)
m=filter(lambda f:f.endswith(".csv"),file)
print(list(m))