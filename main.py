# Import pandas library
import pandas as pd


# Read sales_data.csv file into a DataFrame
sales_df = pd.read_csv("sales_data.csv")

# Display success message
print("CSV file loaded successfully!\n")


# Display first 5 rows
print("===== FIRST 5 ROWS =====")
print(sales_df.head())

# Display last 5 rows
print("\n===== LAST 5 ROWS =====")
print(sales_df.tail())


# Show data types of all columns
print("\n===== DATA TYPES =====")
print(sales_df.dtypes)


# Display statistical summary of numerical columns
print("\n===== SUMMARY STATISTICS =====")
print(sales_df.describe())


# Calculate average sales
average_sales = sales_df["Total_Sales"].mean()

# Calculate median sales
median_sales = sales_df["Total_Sales"].median()

# Find maximum sales
maximum_sales = sales_df["Total_Sales"].max()

# Find minimum sales
minimum_sales = sales_df["Total_Sales"].min()

# Count total number of orders
total_orders = sales_df["Order_ID"].count()

# Display calculated metrics
print("\n===== SALES METRICS =====")
print(f"Average Sales: ₹{average_sales:.2f}")
print(f"Median Sales: ₹{median_sales:.2f}")
print(f"Maximum Sales: ₹{maximum_sales}")
print(f"Minimum Sales: ₹{minimum_sales}")
print(f"Total Orders: {total_orders}")


# Filter only Electronics category data
electronics_sales = sales_df[
    sales_df["Category"] == "Electronics"
]

# Display filtered data
print("\n===== ELECTRONICS CATEGORY DATA =====")
print(electronics_sales)


# Select only required columns
selected_columns = sales_df[
    ["Customer_Name", "Product", "Total_Sales"]
]

# Display selected columns
print("\n===== SELECTED COLUMNS =====")
print(selected_columns)


# Display rows from index 5 to 10
print("\n===== ROWS FROM INDEX 5 TO 10 =====")
print(sales_df[5:10])


# Sort data based on Total_Sales in descending order
sorted_sales = sales_df.sort_values(
    by="Total_Sales",
    ascending=False
)

# Display sorted data
print("\n===== SORTED SALES DATA =====")
print(sorted_sales.head())


# Calculate category-wise total sales
category_wise_sales = sales_df.groupby(
    "Category"
)["Total_Sales"].sum()

# Display grouped data
print("\n===== CATEGORY-WISE TOTAL SALES =====")
print(category_wise_sales)


# Save Electronics category data into a new CSV file
electronics_sales.to_csv(
    "filtered_output.csv",
    index=False
)

# Display success message
print("\nFiltered data saved successfully!")