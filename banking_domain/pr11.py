import pandas as pd

data = {
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                    111, 112, 113, 114, 115, 116, 117, 118, 119, 120],

    "customer_name": ["Arun", "Priya", "Rahul", "Sneha", "Kiran",
                      "Anjali", "Vijay", "Meena", "Rohit", "Divya",
                      "Suresh", "Pooja", "Naveen", "Kavya", "Manoj",
                      "Ravi", "Swathi", "Ajay", "Neha", "Varun"],

    "age": [25, 34, None, 42, 31,
            27, 38, None, 23, 36,
            52, 28, None, 33, 47,
            29, 41, None, 35, 44],

    "gender": ["M", "F", "M", "F", None,
               "F", "M", "F", "M", "F",
               "M", None, "M", "F", "M",
               "M", "F", "M", None, "M"],

    "account_type": ["Savings", "Current", "Savings", None, "Current",
                     "Savings", "Current", "Savings", "Savings", "Current",
                     None, "Current", "Savings", "Savings", "Current",
                     "Savings", None, "Current", "Savings", "Current"],

    "branch": ["Hyderabad", "Mumbai", "Chennai", "Hyderabad", None,
               "Mumbai", "Chennai", "Delhi", "Hyderabad", "Mumbai",
               "Delhi", None, "Hyderabad", "Delhi", "Mumbai",
               "Chennai", "Hyderabad", None, "Delhi", "Mumbai"],

    "balance": [25000, 85000, None, 15000, 120000,
                35000, None, 18000, 27000, 110000,
                65000, 45000, None, 22000, 135000,
                40000, 78000, None, 56000, 92000],

    "transaction_amount": [5000, None, 8000, 3000, 25000,
                           7000, 18000, None, 6000, 20000,
                           12000, 9000, 5000, None, 30000,
                           7500, None, 11000, 8500, 15000],

    "transaction_type": ["Deposit", "Withdrawal", "Deposit", None,
                         "Deposit", "Deposit", "Withdrawal", "Deposit",
                         "Withdrawal", None, "Withdrawal", "Deposit",
                         "Deposit", "Withdrawal", "Deposit",
                         "Deposit", "Withdrawal", None, "Deposit",
                         "Withdrawal"],

    "loan_status": ["No", "Yes", None, "Yes", "Yes",
                    "No", "Yes", "No", "No", "Yes",
                    "Yes", None, "No", "Yes", "Yes",
                    "No", "Yes", "No", None, "Yes"],

    "credit_score": [720, 680, 750, None, 710,
                     780, 650, 730, None, 690,
                     640, 760, 735, None, 610,
                     770, 695, 740, None, 625],

    "account_open_date": [
        "2020-05-10", "2019-03-15", None, "2018-11-12",
        "2017-01-25", "2022-06-18", "2016-09-10", None,
        "2023-02-14", "2018-04-22", "2015-08-30", "2021-10-11",
        None, "2022-01-08", "2016-05-17", "2020-08-21",
        "2017-11-03", None, "2019-06-14", "2021-03-27"
    ]
}

df = pd.DataFrame(data)
print(df)
print()
print(df.isna().sum())
print()
a=df.isna().sum()
print((a/len(df))*100)
print()
b=df.dropna()
print(b)
df.fillna({"balance":df["balance"].mean(),"age":df["age"].median(),"branch":"unknown"},inplace=True)
print(df)
print()
