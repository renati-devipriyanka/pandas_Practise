import os
import glob
import pandas as pd
f='.\\files'
file=os.path.join(f,'*.csv')
csv_file=glob.glob(file)
r=(pd.read_csv(i) for i in csv_file)

df=pd.concat(r,ignore_index=True)
print(df)