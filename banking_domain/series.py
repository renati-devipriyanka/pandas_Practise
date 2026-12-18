import pandas as pd
data = {
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                     111, 112, 113, 114, 115],

    "customer_name": ["Arun", "Priya", "Rahul", "Sneha", "Kiran",
                      "Anjali", "Vijay", "Meena", "Rohit", "Divya",
                      "Suresh", "Pooja", "Manoj", "Kavya", "Ajay"],

    "age": [25, 32, 41, 29, 52, 36, 45, 28, 39, 31,
            48, 26, 55, 34, 43],

    "gender": ["Male", "Female", "Male", "Female", "Male",
               "Female", "Male", "Female", "Male", "Female",
               "Male", "Female", "Male", "Female", "Male"],

    "account_type": ["Savings", "Current", "Savings", "Savings", "Current",
                     "Savings", "Current", "Savings", "Savings", "Current",
                     "Savings", "Savings", "Current", "Savings", "Current"],

    "balance": [25000, 85000, 15000, 42000, 125000,
                38000, 95000, None, 27000, 110000,
                45000, 32000, 150000, 56000, None],

    "credit_score": [720, 680, 750, 690, 810,
                     770, 650, 730, None, 790,
                     710, 760, 820, None, 700],

    "transactions": [12, 25, 8, 17, 31,
                     22, 28, 15, 10, 35,
                     19, 14, 40, 21, 27],

    "loan_status": ["No", "Yes", "No", "Yes", "Yes",
                    "No", "Yes", "No", "No", "Yes",
                    "No", "Yes", "Yes", "No", "Yes"]
}
df=pd.DataFrame(data)
print(df)
#What is the name of the Series?
b=df["balance"]
print(b.name)
print()
#What are its values?
print(b.values)
print()
#What is its index?
print(b.index)
print()
#What is its data type?
print(b.dtype)
print()
#What is its shape?
print(b.shape)
print()
#How many elements does it contain?
print(b.size)
print()
#What is its number of dimensions?
print(b.ndim)
print()
#Total balance held by customers.
print()
print(b.sum())
#Average balance.
print()
print(b.mean())
#Median balance.
print()
print(b.median())
#Minimum balance.
print()
print(b.min())
#Maximum balance.
print()
print(b.max())
#Standard deviation.
print()
print(b.std())
#Variance
print()
print(b.var())
#Display the first 5 balances.
print(b.head())
print()
#Display the first 10 balances.
print(b.head(10))
print()
#Display the last 5 balances.
print(b.tail(5))
print()
#Display the last 3 balances.
print(b.tail(5))
print()
#What different account types exist?
a=df["account_type"]
print(a)
print()
print(a.unique())
#How many different account types are there?
print()
print(a.nunique())
#How many customers have each account type?
print()
print(a.value_counts())
#Which account type is most common?
print()
print(a.mode()[0])

#Unique genders.
g=df["gender"]
print(g.unique())
#Number of unique genders.
print()
print(g.nunique())
#Number of male customers.
#Number of female customers.
print()
print(g.value_counts())
#Most common gender
print()
print(g.mode()[0])
print()
#Total number of customers.
c=df["age"]

print(len(c))
#Average customer age.
print()
print(c.mean())
#Median customer age.
print()
print(c.median())
#Minimum age.
print()
print(c.min())
#Maximum age.
print()
print(c.max())
#Standard deviation.
print()
print(c.std())
#Variance.
print()
print(c.var())
print()
#The customer with the highest account balance.
b=df["balance"]
print(b.max())
#The customer with the lowest account balance.
print()
print(b.min())
#The index of the customer with the highest balance.
print()
print(b.idxmax())
#The index of the customer with the lowest balance
print()
print(b.idxmin())
#Using the balance Series:
#Identify which values are missing.
print()
print(b.isna())
#Count the number of missing balances.
print()
print(b.isna().sum())
#Identify which values are not missing.
print()
print(b.notnull())
#Count the number of available balances.
print()
print(b.count())
#Calculate the percentage of missing balances
print()
print(round((b.isna().sum()/len(b))*100,2))
#Calculate the median balance.
print()
print(b.median())
#Identify missing balances.
print()
print(b.isna().sum())
#Replace missing balances with the median.
c=b.fillna(b.median())
print(c)
#Check whether any missing balances remain.
print()
print(c.isna().sum())
print()
#Analyze the credit_score Series.

#Number of customers with credit-score information.
s=df["credit_score"]
print(s.count())
print()
#Average credit score.
print(s.mean())
print()
#Median credit score.
print(s.median())
print()
#Highest credit 
print()
print(s.max())
#Lowest credit score.
print()
print(s.min())
#Standard deviation.
print()
print(s.std())
#Number of missing credit scores.
print()
print(s.isna().sum())











