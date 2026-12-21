import os
import glob
import pandas as pd
p=".//files"
file=os.path.join(p,"*.csv")
csv_file=glob.glob(file)
df=[pd.read_csv(f) for f in csv_file]
df1=pd.concat(df,ignore_index=True)
print(df1)
df1.to_csv("Year.csv",index=False)