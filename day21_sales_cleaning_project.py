import pandas as pd

# Read raw messy sales data
df = pd.read_csv("data/sales_messy.csv")

print("Original Sales Data:")
print(df.head())

print("\nOriginal Shape:")
print(df.shape)

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows Before Cleaning:")
print(df.duplicated().sum())

# Fill missing values
df["Product"] = df["Product"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(0)

# Remove duplicate rows before average calculation
df = df.drop_duplicates()

# Fill missing unit price with average price
average_price = df["Unit_Price"].mean()
df["Unit_Price"] = df["Unit_Price"].fillna(average_price)

# Create total sales column
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Create sales category column
def sales_category(total_sales):
    if total_sales >= 50000:
        return "High"
    elif total_sales >= 5000:
        return "Medium"
    else:
        return "Low"

df["Sales_Category"] = df["Total_Sales"].apply(sales_category)

# Keep only completed orders
completed_orders = df[df["Order_Status"] == "Completed"]

# Sort final report by total sales
final_report = completed_orders.sort_values(by="Total_Sales", ascending=False)

print("\nFinal Cleaned Sales Report:")
print(final_report.head())

print("\nMissing Values After Cleaning:")
print(final_report.isnull().sum())

print("\nDuplicate Rows After Cleaning:")
print(final_report.duplicated().sum())

print("\nFinal Shape:")
print(final_report.shape)

# Save cleaned data
final_report.to_csv("data/sales_cleaned.csv", index=False)

print("\nCleaned sales file saved as data/sales_cleaned.csv")