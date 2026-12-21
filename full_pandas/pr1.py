"""
Q1. Series, NaN and attributes Scenario: 
E-commerce: daily order amounts 
• Create a Series of 10 daily order amounts with a date index.
 Put 3 NaN values in it. 
• Print dtype, size, count() and nunique(). 
• Fill the NaN values with the average of the non-missing values. 
• Print head(3), tail(3) and sum() of the final Series.

import pandas as pd
date=["20210912","20221024","20231021","20240712","20251025","20220821","20231212","20261024","20231231","20261004"]
values=[10,None,30,40,None,50,60,None,89,65]
s=pd.Series(values,index=date)
print(s)

print("dtype",s.dtype)
print("size",s.size)
print("count",s.count())
print("Number of unique values")
print(s.nunique())
s=s.fillna(s.mean())
print("first three rows")
print(s.head(3))
print("last three rows")
print(s.tail(3))
print("sum of all values",s.sum())



Q2. Loading files and cleaning Scenario: HR data: employee file 
• Columns: emp_id, name, dept, salary, join_date. Load the file with pd.read_csv() using index_col=0. 
• Show df.info() and df.describe(). 
• Print the count of missing values in each column. 
• Drop rows where emp_id is missing. 
• Fill missing salary with the median salary of its own department.


import pandas as pd
df=pd.read_csv("files/q2_employees.csv",index_col=0)
print(df.shape)

print()
print("Information of the data frame")
df.info()
print()
print("stastical summary")
print(df.describe())
print("count of missing values")
print()
print(df.isna().sum())
df.dropna(subset=["emp_id"],inplace=True)
print(df.shape)
df["salary"]=df["salary"].fillna(df.groupby("dept")["salary"].transform("median"))

print(df.isna().sum())

Q3. Rename and inplace Scenario: Sales data 
• Columns: Cust Name, Order-Date, Total Amt. 
• Rename all columns to lowercase with underscores (cust_name, order_date, total_amt) using rename(). 
• Do the same again using df.columns and a list comprehension. 
• Rename only one column using inplace=True.
•Set order_date as the index, then reset the index.


import pandas as pd
df=pd.read_csv("files/q3_sales_raw.csv")
print(df)
print()
df.rename({"Cust Name":"cust_name", "Order-Date":"order_date","Total Amt":"total_amt"},axis=1,inplace=True)
print(df.head())
print()
df.columns=["cust_name", "order_date", "total_amt"]
print(df.head())
df.rename({"cust_name":"Customer_Name"},inplace=True)

print()
print(df.head())
df.set_index("order_date",inplace=True)
print(df)
print()
df=df.reset_index()
print(df)

Q4. iloc and loc Scenario: Student marks 
• Create a DataFrame of 100 students with columns: name, maths, science, english (use random marks). 
• Use iloc to get rows 10 to 20 and the last two columns. 
• Use loc to get all students with maths > 80 and only the name and science columns. 
• Use loc to set english = 0 for students whose science is below 35. 
• Use iloc to get every 5th row.


import pandas as pd
df=pd.read_csv("files/q4_students.csv")
print(df)

print()
print(df.iloc[10:21,-1:-3:-1])
print()
print(df.loc[df["maths"]>80,["name","science"]])
print()
df.loc[df["science"]<35,"english"]=0
print()
print(df)

print()
print(df.iloc[::5,:])

Q5. Filtering with multiple conditions Scenario: Bank customers 
• Table: age, city, balance, account_type. 
• Get customers from Hyderabad or Pune, aged between 25 and 40, with balance above 50,000. 
• Get customers whose city starts with "H" using str.startswith(). 
• Solve the first filter again using isin() and between(). 
• Get customers who are NOT from Mumbai and have account_type = "Savings".

import pandas as pd
df=pd.read_csv("files/q5_bank_customers.csv")
print(df)

print()
print(df.loc[((df["city"]=="Hyderabad")|(df["city"]=='Pune'))&((df["age"]>25)&(df["age"]<40))&(df["balance"]>50000)])
print()

print(df.loc[df["city"].str.startswith("H")])
l=["Hyderabad","Pune"]
print()

print(df[(df["city"].isin(l))&(df["age"].between(25,40))&(df["balance"]>50000)])
print()
print(df.loc[(df["city"]!="Mumbai")&(df["account_type"]=="Savings")])

Q6. Sorting Scenario: Movie ratings 
• Table: title, genre, rating, year. 
• Sort by genre ascending and rating descending in one command. 
• Get the top 3 movies in each genre. 
• Reset the index after sorting (drop the old index). 
• Get the 5 lowest rated movies released after 2015.


import pandas as pd
df=pd.read_csv("files/q6_movies.csv")
print(df)

df.sort_values(by=["genre","rating"],ascending=[True,False],inplace=True)
print()
print(df)

l=df["genre"].unique()
print(l)

for i in l:
	print(i)
	a=df.loc[df["genre"]==i].head(3)
	print(a['title'].values)
	print()
df.reset_index(inplace=True,drop=True)

print(df)
print()

print(df.loc[df["year"]>2015].sort_values(by=["rating"],ascending=False).tail(5))

Q7. GroupBy with multiple aggregations Scenario: Retail store 
• Table: region, product, quantity, revenue. 
• Find total revenue and average quantity for each region using agg(). 
• Find the best-selling product (by quantity) in each region. 
• Find the regions whose total revenue is above the overall average region revenue. 
• Create a new column revenue_share = each row's revenue / its region total (use transform).
"""
import pandas as pd
df=pd.read_csv("files/q7_retail_sales.csv")
print(df)
print()
print(df.groupby("region").agg({"revenue":'sum',"quantity":"mean"}))
print()
a=df.groupby(['region', 'product'],as_index=False)['quantity'].sum().sort_values(by=['quantity'],ascending=False)
print(a)
