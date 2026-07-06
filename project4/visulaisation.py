
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_excel("Dataset for Data Analytics (1).xlsx")

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])


# 1. Monthly Sales Trend

monthly_sales = df.groupby(df['Date'].dt.to_period('M'))['TotalPrice'].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.show()


# 2. Revenue by Product

product_sales = df.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False)

plt.figure(figsize=(12,6))
product_sales.plot(kind='bar')
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.show()


# 3. Payment Method Distribution

payment = df['PaymentMethod'].value_counts()

plt.figure(figsize=(7,7))
payment.plot(kind='pie', autopct='%1.1f%%')
plt.title("Payment Methods")
plt.ylabel("")
plt.show()


# 4. Order Status

status = df['OrderStatus'].value_counts()

plt.figure(figsize=(8,5))
status.plot(kind='bar')
plt.title("Order Status Distribution")
plt.xlabel("Status")
plt.ylabel("Orders")
plt.show()


# 5. Top 10 Products

top10 = product_sales.head(10)

plt.figure(figsize=(10,6))
top10.plot(kind='barh')
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.show()


# 6. Referral Source

referral = df['ReferralSource'].value_counts()

plt.figure(figsize=(8,5))
referral.plot(kind='bar')
plt.title("Referral Sources")
plt.xlabel("Source")
plt.ylabel("Orders")
plt.show()


# 7. Average Items in Cart

avg_items = df['ItemsInCart'].mean()

plt.figure(figsize=(4,5))
plt.bar(["Average"], [avg_items])
plt.title("Average Items in Cart")
plt.ylabel("Items")
plt.show()


# 8. Quantity Sold by Product

quantity = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)

plt.figure(figsize=(12,6))
quantity.plot(kind='bar')
plt.title("Quantity Sold by Product")
plt.xlabel("Product")
plt.ylabel("Quantity")
plt.xticks(rotation=45)
plt.show()
# Summary
print("\n========== SUMMARY ==========")
print("Total Revenue :", df['TotalPrice'].sum())
print("Total Orders :", len(df))
print("Average Order Value :", round(df['TotalPrice'].mean(),2))
print("Highest Revenue Product :", product_sales.idxmax())
print("Most Used Payment Method :", payment.idxmax())
print("Most Common Order Status :", status.idxmax())
print("Best Referral Source :", referral.idxmax())