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

	"""Select customers who satisfy either:
	balance > 2,00,000
	OR credit score > 800
	Display only customer_name, balance, and credit_score.
	"""
	print()
	print(df.loc[(df["balance"]>200000)|(df["credit_score"]>800),["customer_name","balance","credit_score"]])

	"""
	Select customers who satisfy both:
	age > 30
	balance > 1,00,000
	credit score > 750"""

	print()
	print(df.loc[(df["age"]>30)&(df["balance"]>100000)&(df["credit_score"]>750)])
	print()

	"""Select customers who have:
	a loan amount greater than 3,00,000
	AND transactions greater than 40"""
	print(df.loc[(df["loan_amount"]>300000)&(df["transactions"]>40)])
	print()

	"""Select customers who are either:
	inactive customers
	OR customers having a credit score below 650."""

	print(df.loc[(df["account_status"]=="A")&(df["credit_score"]<650)])

	"""Select female customers who either:
	have a loan greater than 2,00,000
	OR have a balance greater than 1,50,000."""
	
	
	print()
	con=(df["loan_amount"]>200000)|(df["balance"]>1500000)
	print(df.loc[(df["gender"]=="F")&con])
	
	"""Select customers whose:
	age is below 30
	AND balance is below 50,000
	AND transactions are below 20"""
	print()
	print(df.loc[(df["age"]<30)&(df["balance"]<50000)&(df["transactions"]<20)])
	#Select customers whose credit score is between 700 and 800, but exclude customers with a loan amount of 0.
	print()
	print(df.loc[(df["credit_score"]>700)&(df["credit_score"]<800)&(df["loan_amount"]!=0)])
	print()

	#Change the balance of customer 105 to 3,00,000 using loc.
	df.loc[df["customer_id"]==105,"balance"]=300000
	print(df)
	print()

	#Change the account status of customer 104 from "I" to "A".
	df.loc[df["customer_id"]==104,"account_status"]="A"
	print(df)
	print()
	#Increase the balance by 10,000 for all customers whose balance is below 50,000.
	df.loc[df["balance"]<50000,"balance"]=df["balance"]+10000
	print(df)
	print()
	#Change the account status to "Review" for customers whose credit score is below 650.
	df.loc[df["credit_score"]<630,"account_status"]="Review"
	print(df)
	print()
	
dataframe()

