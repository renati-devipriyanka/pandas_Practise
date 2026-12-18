import pandas as pd
import numpy as np
def dataframe():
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
	#First use loc to select customers with a credit score greater than 750. Then use iloc to select only the first 3 columns from that result.
	print(df.loc[df["credit_score"]>750].iloc[:,0:4])
	#Use loc to select active customers with balance greater than 1,00,000. Then use iloc to display only the first 4 columns.
	print()
	print(df.loc[(df["account_status"]=="A")&(df["balance"]>100000)].iloc[:,0:5])
	print()
	#Using loc, select customers who have a loan amount greater than 5,00,000. Then use iloc to retrieve the last 3 columns.
	print(df.loc[df["loan_amount"]>500000].iloc[:,-3::1])
	print()
	"""Using iloc, select rows 2–12. From that result, use loc to select only:
		customer_name
		balance
		credit_score
	"""
	print(df.iloc[2:13].loc[:,["customer_name","balance","credit_score"]])
	print()
	#Using loc, select female customers. Then use iloc to select every alternate column.
	print(df.loc[df["gender"]=="F"].iloc[:,0::2])
	print()
	#Using iloc, select the first 10 rows. Then using loc, select customers whose balance is greater than 50,000.
	print(df.iloc[0:11].loc[df["balance"]>50000])
dataframe()