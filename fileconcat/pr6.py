import os 
import pandas as pd

path = "./files"
file=os.listdir(path)

a=list(filter(lambda x:x.endswith('.csv'),file))
print(a)

print()
p=[pd.read_csv(os.path.join(path,i)) for i in a]
df=pd.concat(p,ignore_index=True)
print(df)