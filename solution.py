import numpy as np
import pandas as pd
data=pd.read_csv(r"C:\Users\Sharanu\OneDrive\Attachments\Desktop\Pandaslearn\Projects\Project 4\sales_data_2.csv")
data["Revenue"]=data["Price"]*data["Quantity"]

# Calculating revenue per each day and average revenue
group1=data.groupby("Date")["Revenue"].sum()
avg_revenue=group1.mean().round(2)
print(f"Average revenue per day:{avg_revenue} Rs\n")

# Extracting days which have more profit then average profit
group2=group1[group1>=avg_revenue]
print("Days with high profit:")
print(group2)
print("")
data['Date']=pd.to_datetime(data['Date'])
data["Day"]=data["Date"].dt.day
data["Month"]=data["Date"].dt.month
data["Day of week"]=data["Date"].dt.day_name()
pd.set_option('display.max_columns', None)  #it shows the all the columns if not mentioned pandas hides some columns becuase of oversize of data set ("Optional")

# Profitable week days
week_sales=data.groupby("Day of week")["Revenue"].sum()
if(week_sales.idxmax() in ["Sunday","Saturday"]):print("Getting more profit on weekends")
else:print("Getting more profit in working weeks")
print(f"Most profitable week day: {week_sales.idxmax()}\n")

# Product revenue trends date wise
product_trend=data.groupby(["Date","Product"])["Revenue"].sum()
print("Date wise product revenue")
print(product_trend)

# Rearrenging the order of the columns 
data=data[["OrderID","Date","Day","Month","Day of week","Product","Price","Quantity","Revenue"]]
# creating the new csv file  and saving the new data
data.to_csv("Upgraded_Sales_data.csv",index=False)