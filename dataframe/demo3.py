from pandas import *
sales = [15000, 22000, 18000, 25000, 30000, 40000, 50000,
60000, 70000, 80000, "hello"]
s=Series(sales)
s=to_numeric(s,errors='coerce')

print(s.hasnans)
