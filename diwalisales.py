import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Diwali Sales Data.csv",encoding="latin-1")

#Find basic info about dataset

print(df.info())
print(df.head())
print(df.columns)
print(df.head()['Age Group'])

#drop unnecessary details

df.drop(["Status","unnamed1"],axis=1,inplace=True)
print(df.head())
print(df.shape)
print(df.size)

#find null values

print(df.isnull().sum())

#drop/fill null values

df.dropna(inplace=True)
print(df.isnull().sum())
print(df.info())
print(df.columns)
print(df.head())

#find duplicates values

print("duplicates values:",df.duplicated().sum())
print(df.shape)
df.drop_duplicates(inplace=True)
print(df.shape)
print(df.dtypes)

# Converting Amount column to integer for numerical analysis


df["Amount"] = df["Amount"].astype(int)
print(df.dtypes)

#creating a new order name avgorder

df["Avgorder_Amount"] = df["Amount"]/df["Orders"]
print(df.columns)
print(df[["Orders","Amount","Avgorder_Amount"]].head())

#Creations of Key Performance Index(KPIs)

total_sales = df["Amount"].sum()
print("Total sales Amount:",total_sales)

total_orders = df["Orders"].sum()
print("Total no of orders:",total_orders)

total_customers = df["User_ID"].nunique()
print("Total no of customes:",total_customers)

#average amount
avg_amount = df["Amount"].mean()
print("average amount:",avg_amount)
print(df["Amount"].describe())

#create a column of customers type. (customer segmentation based on spending)

print(df["Amount"].tail(15))
p25= df["Amount"].quantile(.25)
print(p25)
p50 = df["Amount"].quantile(.50)
print(p50)
p75 = df["Amount"].quantile(.75)
print(p75)

def customer_type(amount):
    if amount<=p25:
        return "Low Spender"
    if amount>p25 and amount<= p75:
        return "Medium Spender"
    else:
        return "High Spender"
df["Customer_Type"] = df["Amount"].apply(customer_type)   
print(df["Customer_Type"].head(10))

#Business Kpis

Sales_by_gender = df.groupby("Gender")["Amount"].sum()
print(Sales_by_gender)

Sales_by_zone = df.groupby("Zone")["Amount"].sum()
print(Sales_by_zone)

Sales_by_state = df.groupby("State")["Amount"].sum()
print(Sales_by_state)

Sales_by_agegroup = df.groupby("Age Group")["Amount"].sum()
print("Sales by age group:",Sales_by_agegroup)

#Export the Cleaned file

df.to_csv("Cleaned_Diwali_Sales.csv",index=False)

