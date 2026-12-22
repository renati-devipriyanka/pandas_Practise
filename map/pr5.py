import pandas as pd
bank_data = {
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                     111, 112, 113, 114, 115],

    "customer_name": [
        "Arun", "Priya", "Rahul", "Sneha", "Kiran",
        "Divya", "Vijay", "Anjali", "Rohit", "Meena",
        "Suresh", "Pooja", "Ajay", "Lakshmi", "Varun"
    ],

    "gender": [
        "M", "F", "M", "F", "M",
        "F", "M", "F", "M", "F",
        "M", "F", "M", "F", "M"
    ],

    "age": [
        22, 35, 41, 28, 52,
        31, 24, 45, 39, 27,
        58, 33, 49, 26, 37
    ],

    "account_type": [
        "S", "C", "S", "S", "C",
        "S", "C", "S", "C", "S",
        "C", "S", "C", "S", "C"
    ],

    "balance": [
        25000, 85000, 120000, 45000, 250000,
        67000, 15000, 175000, 95000, 32000,
        310000, 78000, 145000, 29000, 210000
    ],

    "credit_score": [
        720, 680, 810, 650, 790,
        710, 590, 830, 745, 625,
        805, 695, 760, 580, 775
    ],

    "loan_amount": [
        0, 250000, 500000, 100000, 750000,
        0, 150000, 0, 350000, 80000,
        900000, 200000, 450000, 0, 600000
    ],

    "transactions": [
        12, 35, 48, 18, 62,
        29, 8, 55, 41, 15,
        72, 31, 46, 10, 59
    ],

    "account_status": [
        "A", "A", "A", "I", "A",
        "A", "I", "A", "A", "I",
        "A", "A", "A", "I", "A"
    ]
}
df=pd.DataFrame(bank_data)
print(df)

print()
a=df.columns
b=df.groupby("account_status")["loan_amount"]
print(b.sum())