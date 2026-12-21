import os
import glob
import pandas as pd
path="./files"
location=os.listdir(path)
filt_files=filter(lambda x:x.endswith(".csv"),location)
res=[pd.read_csv(os.path.join(path,file)) for file in filt_files]
print(res)
print(len(res))

df=pd.concat(res,ignore_index=True)
print(df)
