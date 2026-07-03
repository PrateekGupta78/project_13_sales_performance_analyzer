# Import libraries
import pandas as pd

# CSV loading
df = pd.read_csv("sales_data_raw.csv")

# Missing sales removing
df = df.dropna(subset=["Sales"])

# Duplicates removing
df = df.drop_duplicates()

# Product spaces removing
df["Product"] = df["Product"].str.strip()

# Date column converting
df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed")
# print(df["Order_Date"].dtype)


# Python Analysis

# Total Revenue
Total_Revenue = df["Sales"].sum()

# Total Orders
Total_Orders = df["Order_ID"].count()

# Sales by Product
Sales_by_Product = df.groupby("Product")["Sales"].sum()

# Top Product
Top_Product = df.groupby("Product")["Sales"].sum().idxmax()

# Lowest Product
Lowest_Product = df.groupby("Product")["Sales"].sum().idxmin()

# print(df[["Order_Date"]].head())
# print(df["Order_Date"].dtype)

# Creating Month column
df["Month"] = df["Order_Date"].dt.month_name()

# Monthly Sales
Monthly_Sales = df.groupby("Month")["Sales"].sum()

# Best Month
Best_Month = df.groupby("Month")["Sales"].sum().idxmax()

# Worst Month
Worst_Month = df.groupby("Month")["Sales"].sum().idxmin()

# Average Order Value
Average_Order_Value = df["Sales"].mean()

# Sales by city
Sales_by_city = df.groupby("City")["Sales"].sum()

kpi_df = pd.DataFrame({
    "Metric":[
        "Total Revenue",
        "Total Orders",
        "Average Order Value",
        "Top Product",
        "Lowest Product",
        "Best Month",
        "Worst Month"
    ],

    "Value":[
        Total_Revenue,
        Total_Orders,
        Average_Order_Value,
        Top_Product,
        Lowest_Product,
        Best_Month,
        Worst_Month
    ]
})

# Saving

with pd.ExcelWriter("sales_analysis.xlsx") as writer:

    # Clean data save
    df.to_excel(
        writer,
        sheet_name="Clean_Data",
        index=False
    )

    # KPI table save
    kpi_df.to_excel(
        writer,
        sheet_name="Analysis",
        index=False
    )

    # Product Analysis
    Sales_by_Product.to_excel(
        writer,
        sheet_name="Product_Performance"
    )

    # Monthly Analysis
    Monthly_Sales.to_excel(
        writer,
        sheet_name="Monthly_Performance"
    )

    # City Analysis
    Sales_by_city.to_excel(
        writer,
        sheet_name="City_Performance"
    )





