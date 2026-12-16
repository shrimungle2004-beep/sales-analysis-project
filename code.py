import pandas as pd
data = {
    "product": ["Laptop","Mobile","Laptop","Keyboard","Mobile","Mouse"] ,
    "quantity": [2,3,1,5,2,4] ,
    "price": [50000,15000,50000,1000,15000,500]
}
df = pd.DataFrame(data)
df["sales"] = df["quantity"] * df["price"]
print(df)
print ("Total sales:",df["sales"].sum())


import mysql.connector 
import pandas as pd

conn = mysql.connector.connect(
host="localhost",
user="root",
password="root",
database="sales_project"
)
df = pd.read_sql("select * from sales",conn)
print(df. columns)
conn.close()
df["sales"] = df["quantity"] * df["price"]
product_sales = df.groupby("product")["sales"].sum()
print(product_sales)

city_sales = df.groupby("city")["sales"].sum()
print(city_sales)

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
month_sales = df.groupby("month")["sales"].sum()
print(month_sales)

highest_sales = df.groupby("product")["sales"].sum()
print(highest_sales)
print("Highest Sales:", highest_sales.idxmax())
print("Amount:", highest_sales.max())

lowest_sales = df.groupby("product")["sales"].sum()
print(lowest_sales)
print("Lowest Sales:", lowest_sales.idxmin())
print("Amount:", lowest_sales.min())

import matplotlib.pyplot as plt
product_sales = df.groupby("product")["sales"].sum()
product_sales.plot(kind="bar")
plt.title("Product Wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.show()

import matplotlib.pyplot as plt
city_sales = df.groupby("city")["sales"].sum()
city_sales.plot(kind="bar")
plt.title("City Wise Sales")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.show()

import matplotlib.pyplot as plt
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly_sales = df.groupby("month")["sales"].sum()
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()


product_sales = df.groupby("product")["sales"].sum()
# Highest Sales
highest_product = product_sales.idxmax()
highest_amount = product_sales.max()

# Lowest Sales
lowest_product = product_sales.idxmin()
lowest_amount = product_sales.min()
print("Highest Selling Product:", highest_product)
print("Highest Sales Amount:", highest_amount)
print("Lowest Selling Product:", lowest_product)
print("Lowest Sales Amount:", lowest_amount)


total_sales = df["sales"].sum()
best_product = df.groupby("product")["sales"].sum().idxmax()
best_city = df.groupby("city")["sales"].sum().idxmax()
best_month = df.groupby("month")["sales"].sum().idxmax()
print("Total Sales:", total_sales)
print("Best Selling Product:", best_product)
print("Highest Sales City:", best_city)
print("Highest Sales Month:", best_month)
