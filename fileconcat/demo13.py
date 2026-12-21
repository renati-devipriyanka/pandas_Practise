"""import os
import glob
import pandas as pd
p='./files'
files=os.path.join(p,"*.csv")
csv_files=glob.glob(files)
r=[pd.read_csv(i) for i in csv_files]

df=pd.concat(r,ignore_index=True)
print(df)"""


import os
import glob
import pandas as pd
p = './files'
files = os.path.join(p, "*.csv")
csv_files = glob.glob(files)
result = (pd.read_csv(every) for every in csv_files)
df = pd.concat(result, ignore_index = True)
print(df)
df.to_csv("year.csv", index = False)