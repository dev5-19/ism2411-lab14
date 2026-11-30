"""
SELF-ASSESSMENT

1. Filling missing values feels the most ambiguous to me because the value
you choose can change the results. Before filling data, I would want to know
why the data is missing, how much is missing, and how the column will be used.

2. Comments should explain why a cleaning choice was made, not only what was
done. For example, instead of saying "drop missing order IDs," I would say
"drop rows missing order_id because there is no way to identify the order."

3. The biggest thing I noticed from describe() was the quantity_sold value
of 9999. This is much larger than a normal order and looks like a placeholder
or data entry error.
"""

import pandas as pd


# Exercise 1 - Inspect
df = pd.read_csv("data/messy_sales.csv")
print("Original info:")
df.info()
print("\nMissing values:")
print(df.isnull().sum())
# Data quality issues:
# 1. Unit Price is stored as text because values contain $ and commas,
#    but it should be numeric.
# 2. Order Date is stored as text and contains mixed or invalid date formats,
#    but it should be a datetime.
# 3. Quantity Sold has missing values, so it needs to be filled before
#    converting it to an integer.
# 4. Some Order ID and Order Date values are missing, and those are
#    essential identifiers for an order.

# Exercise 2 - Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")
print("\nUpdated columns:")
print(df.columns.tolist())

# Exercise 3 - Handle missing values
print("\nShape before dropping missing identifiers:")
print(df.shape)
# Drop these rows because an order cannot be properly identified
# without an order ID or order date.
df = df.dropna(subset=["order_id", "order_date"])
# Fill missing quantity values with the mean because only a small
# amount is missing and we want to keep the rest of those order rows.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)
print("\nShape after dropping missing identifiers:")
print(df.shape)
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Exercise 4 - Fix types
# Convert dates to datetime. Bad or inconsistent dates become NaT
# instead of causing the program to crash.
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)
print("\nDates that became NaT:")
print(df["order_date"].isnull().sum())
# Remove dollar signs and commas so unit_price can become a float.
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
# Quantity should be a whole number.
df["quantity_sold"] = df["quantity_sold"].astype(int)
# Create revenue for Lab 15.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)
print("\nData types after cleaning:")
print(df.dtypes)

# Exercise 5 - Check duplicates
print("\nDuplicate rows:")
print(df.duplicated().sum())
df = df.drop_duplicates()
print("\nShape after removing duplicates:")
print(df.shape)

# Exercise 6 - Describe
print("\nDescriptive statistics:")
print(df.describe())
# Suspicious statistic 1:
# quantity_sold has a maximum value of 9999. This is a placeholder
# someone entered and not a realistic customer order, so these rows
# should be removed.
# Suspicious statistic 2:
# Some revenue values are negative. These make sense as returns or refunds,
# so they should stay because they represent real money returned to customers.
# Remove only the clear placeholder/error.
df = df[df["quantity_sold"] != 9999]
print("\nShape after removing quantity 9999:")
print(df.shape)

# Exercise 7 - Save
df.to_csv("data/clean_sales.csv", index=False)
print("\nSaved data/clean_sales.csv")
# Reload normally to check the saved file.
check = pd.read_csv("data/clean_sales.csv")
print("\nReloaded file info:")
check.info()
# Reload again and tell pandas that order_date is a date.
check = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)
print("\nReloaded with order_date parsed:")
check.info()