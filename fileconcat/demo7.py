import os
import glob
p=".\\files"
file=os.path.join(p,"*.csv")

csv_files=glob.glob(file)
print(csv_files)