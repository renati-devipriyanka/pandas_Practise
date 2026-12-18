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
	print()	
	a=df.query("age>30" and "credit_score>700" and "balance>100000" and "loan_amount>200000")
	print(a)
	#Using only loc, increase the balance by 20,000 for customers satisfying
	"""	credit_score > 750
		AND
		transactions > 40 """
	df.loc[(df["credit_score"]>750)&(df["transactions"]>40),"balance"]=df["balance"]+20000
	print()
	print(df)
	#Using only loc, change account_status to "Premium" for customers satisfying:
	"""	balance > 2,00,000
		OR
		credit_score > 800"""
	df.loc[(df["balance"]>200000)|(df["credit_score"]>800),"account_status"]="Premium"
	print()
	print(df)
	#Using iloc, swap the order of the first and last columns in the displayed result.
	a=df.iloc[:,[0]]
	b=df.iloc[:,[-1]]
	c=df.iloc[:,1:len(df)-1]
	print()
	r=pd.concat([b,c,a],axis=1)
	print(r)
	#Using loc, select all customers except those whose account status is inactive.
	print()
	con=df["account_status"]!="I"
	print(df[con])
	"""Select active customers
	→ age > 30
	→ credit_score between 700 and 800
	→ balance > 75,000
	→ loan_amount < 5,00,000
	→ display name, age, balance and credit score"""
	print()
	print(df.loc[(df["age"]>30)&((df["credit_score"]>700) & (df["credit_score"]<800))&(df["balance"]>75000)&(df["loan_amount"]<500000),["customer_name","age","balance","credit_score"]])
dataframe()