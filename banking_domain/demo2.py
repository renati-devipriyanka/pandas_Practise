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
	#Set loan_amount to 0 for customers whose account status is inactive.
	df.loc[df["account_status"]=='I',"loan_amount"]=0
	print(df)
	print()
	
	#Change the account_type to "S" for customers whose balance is below 50,000.
	df.loc[df["balance"]<50000,"account_type"]="S"
	print(df)
	print()
	"""Create a new column called risk_level using loc:
		credit score < 650 → "High"
		650–749 → "Medium"
		750+ → "Low" """
	def hi(a):
		if a<650:
			return "High"
		elif (a>650)&(a<749):
			return "Medium"
		else:
			return "Low"
	
	df["risk_level"]=df.loc[:,"credit_score"].map(hi)
	print(df)

	#Select the first 5 rows using iloc.
	print(df.iloc[0:6])
	#Select the last 5 rows using iloc.
	print()
	print(df.iloc[-5::1])
	#Select rows 3 through 8 and columns 2 through 5.
	print()
	print(df.iloc[3:9,2:6])
	print()
	#Select only the customer_name column using its column position.
	print()
	print(df.iloc[:,1])
	#Select customer_name, age, and balance using their column positions.
	print()
	print(df.iloc[:,1:6:2])
	
	#Select every alternate row using iloc.
	print()
	print(df.iloc[0::2,])
	#Select every alternate column using iloc.
	print()
	print(df.iloc[:,0::2])
	#Select rows 5, 8, and 12 using iloc.
	print()
	print(df.iloc[[5,8,12]])
	"""Select the first 10 customers and only their:
		name
		age
		balance
		credit score"""
	print(df.iloc[0:11,[1,3,5,6]])
	#Select the last 7 customers and the last 4 columns.
	print()
	print(df.iloc[-7::1,-4::1])
	print()
	#Select rows from position 2 to 10 and columns from position 3 to 8.
	print()
	print(df.iloc[2:11,3:9])
	print()
	#Select every second row and every second column.
	print(df.iloc[0::2,0::2])
	print()
	#Select the first, fifth, ninth, and thirteenth rows.
	print(df.iloc[[1,5,9,13]])
	print()
	#Select the last column for the first 10 customers.
	print(df.iloc[0:10,-1])
	print()
	#Select the first column and the last column for all customers.
	print(df.iloc[:,[0,-1]])
	#Select rows 4–12 and reverse the column order.
	print()
	print(df.iloc[4:13,-1::-1])
	
	
	


dataframe()