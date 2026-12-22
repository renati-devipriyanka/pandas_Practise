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
#Convert the gender codes M/F into Male/Female.
df["gender"]=df["gender"].map({"M":"Male","F":"Female"})
print(df)
#Convert account_type S/C into Savings/Current.
df["account_type"]=df["account_type"].map({"S":"Saving","C":"Current"})
print()
print(df)
#Convert account_status A/I into Active/Inactive.
df["account_status"]=df["account_status"].map({"A":"Active","I":"Inactive"})
print()
print(df)
print()
"""
Create a new column called credit_category based on:

800+ → Excellent
750–799 → Very Good
700–749 → Good
650–699 → Fair
Below 650 → Poor
"""
def credit(score):
	
	if score > 800:
		return "Excellent"
	elif score>750 and score<799:
		return "Very Good"
	elif score>700 and score<749:
		return "Good"
	elif score>650 and score<699:
		return "Fair"
	else:
		return "Poor"
df["credit_category"] = df["credit_score"].map(credit)
print(df)
"""
Convert account_type into an interest-rate category:

Savings → "Low Interest"
Current → "No Interest"
"""

print()
df["credit_category"]=df["credit_category"].map({"Excellent":1,"Very Good":2,"Good":3,"Fair":4,"Poor":5})
print(df)
print()
df["account_type"]=df["account_type"].map({"Saving":"Low Interest","Current":"No Interest"})

df.rename({"account_type":"Interest_Rate"},inplace=True,axis=1)

print(df)
df["account_status"]=df["account_status"].map({"Active":"Normal","Inactive":"Follow up"})
print()
print(df)

def segment(s):
	if s<50000:
		return "Basic"
	elif s>50000 and s<100000:
		return "Standard"
	elif s>100000 and s<200000:
		return "Premium"
	else:
		return "Elite"

df["customer_segment"]=df["balance"].map(segment)
print()
print(df)
df["loan_status"]=df["loan_amount"].map(lambda x: "Loan Customer" if x>0 else "No Loan")
print()
print(df)
def tras(value):
	if value<20:
		return "Low"
	elif value>20 and value<=40:
		return "Medium"
	elif value>41 and value<=60:
		return "High"
	else:
		return "Very High"
df["transaction_category"]=df["transactions"].map(tras)
print()
print(df)









