import pandas as pd
data = {
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                     111, 112, 113, 114, 115],
    
    "customer_name": ["Arun", "Priya", "Rahul", "Sneha", "Kiran",
                      "Anjali", "Vijay", "Meena", "Rohit", "Divya",
                      "Suresh", "Pooja", "Naveen", "Kavya", "Manoj"],
    
    "age": [25, 34, 29, 42, 31, 27, 38, 45, 23, 36,
            52, 28, 40, 33, 47],
    
    "gender": ["M", "F", "M", "F", "M", "F", "M", "F", "M", "F",
               "M", "F", "M", "F", "M"],
    
    "account_type": ["Savings", "Current", "Savings", "Savings", "Current",
                     "Savings", "Current", "Savings", "Savings", "Current",
                     "Savings", "Current", "Savings", "Savings", "Current"],
    
    "branch": ["Hyderabad", "Mumbai", "Chennai", "Hyderabad", "Delhi",
               "Mumbai", "Chennai", "Delhi", "Hyderabad", "Mumbai",
               "Delhi", "Chennai", "Hyderabad", "Delhi", "Mumbai"],
    
    "balance": [25000, 85000, 42000, 15000, 120000,
                35000, 95000, 18000, 27000, 110000,
                65000, 45000, 30000, 22000, 135000],
    
    "transaction_amount": [5000, 15000, 8000, 3000, 25000,
                           7000, 18000, 4000, 6000, 20000,
                           12000, 9000, 5000, 3500, 30000],
    
    "transaction_type": ["Deposit", "Withdrawal", "Deposit", "Withdrawal",
                         "Deposit", "Deposit", "Withdrawal", "Deposit",
                         "Withdrawal", "Deposit", "Withdrawal", "Deposit",
                         "Deposit", "Withdrawal", "Deposit"],
    
    "loan_status": ["No", "Yes", "No", "Yes", "Yes",
                    "No", "Yes", "No", "No", "Yes",
                    "Yes", "No", "No", "Yes", "Yes"],
    
    "credit_score": [720, 680, 750, 620, 710,
                     780, 650, 730, 800, 690,
                     640, 760, 735, 675, 610],
    
    "account_open_date": [
        "2020-05-10", "2019-03-15", "2021-07-20", "2018-11-12",
        "2017-01-25", "2022-06-18", "2016-09-10", "2020-12-05",
        "2023-02-14", "2018-04-22", "2015-08-30", "2021-10-11",
        "2019-12-19", "2022-01-08", "2016-05-17"
    ]
}
df=pd.DataFrame(data)
print(df)
print()
print(df[df['balance']>50000])
print()
print(df[df['age']>40])
print()
print(df[df['credit_score']<700])
a=df['credit_score']<700
print()
print(df.loc[a,'customer_name'])
print()
print(df[df['account_type']=='Savings'])
print()
print(df[df['account_type']=='Current'])
print()
print(df[df['branch']=='Hyderabad'])
print()
print(df[(df['branch']=='Mumbai')|(df['branch']=='Delhi')])
print()
print(df[(df['balance']>30000)&(df['balance']<100000)])
print()
print(df[df['transaction_amount']>10000])
print()
print(df[df['transaction_type']=='Deposit'])
print()
print(df[df['transaction_type']=='Withdrawal'])
print()
print(df[df['loan_status']=='Yes'])
print()
print(df[df['loan_status']=='No'])




