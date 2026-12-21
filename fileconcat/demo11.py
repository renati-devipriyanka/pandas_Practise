import os
import glob
import pandas as pd
path='.//files'
location=os.path.join(path,"*.csv")
csv_files=glob.glob(location)
for f in csv_files:
    print(f)
    df=pd.read_csv(f)
    print()
    print(df)
    print()