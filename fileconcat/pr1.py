import os
import glob
import pandas as pd
p=".\\files"
file=os.path.join(p,"*.csv")
csv_file=glob.glob(file)
l=[pd.read_csv(f) for f in csv_file]
df=pd.concat(l,ignore_index=True)
print(df)