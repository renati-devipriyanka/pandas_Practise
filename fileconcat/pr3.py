import os
import pandas as pd
p='./files'
file=os.listdir(p)

fil=filter(lambda x:x.endswith(".csv"),file)
l=[pd.read_csv(os.path.join(p,f))for f in fil]
df=pd.concat(l,ignore_index=True)
print(df)