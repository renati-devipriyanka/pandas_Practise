import os
import glob
p="./files"
file=os.path.join(p,"*csv")
csv_file=glob.glob(file)
print(csv_file)