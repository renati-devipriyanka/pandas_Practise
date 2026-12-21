import os
import pandas as pd
p="./files"
location=os.listdir(p)
fil=filter(lambda x:x.endswith(".csv"),location)
res=[pd.read_csv(os.path.join(p,f))for f in fil]
df=pd.concat(res,ignore_index=True)
print(df)