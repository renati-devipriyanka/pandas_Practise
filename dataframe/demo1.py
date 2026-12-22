import numpy as np
from pandas import *
data = { 'product_id': ['P101', 'P102', 'P103', 'P104', 'P105', 'P106'],
'category': ['Electronics', 'Electronics', 'Fashion', 'Fashion', 'Health', 'Health'], 
'price': [20000, np.nan, 1500, 2500, 3000, np.nan],
 'rating': [4.5, 4.2, np.nan, 3.8, 4.7, np.nan],
 'sales': [500, 300, 800, 400, 600, 200] }
 
l=[10,20,30,40]
df=DataFrame(data)
print(df.head())
print()
s=Series(l)
print(s)