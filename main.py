import pandas as pd
import sqlite3
df = pd.read_csv("BankChurners.csv")
print("Total Customers:", len(df))
print("Churned Customers:", (df["Attrition_Flag"] == "Attrited Customer").sum())
print("Existing Customers:", (df["Attrition_Flag"] == "Existing Customer").sum())
print("Churn Rate:", round((df["Attrition_Flag"] == "Attrited Customer").mean()*100,2), "%")
print(df["Customer_Age"].mean())
print(df["Customer_Age"].min())
print(df["Customer_Age"].max())
print(df["Gender"].value_counts())
pd.crosstab(df["Gender"],df["Attrition_Flag"])
pd.crosstab(df["Income_Category"],df["Attrition_Flag"])
(
pd.crosstab(df["Income_Category"], df["Attrition_Flag"], normalize="index")
*100
).round(1)