# %%
# Company Product Sales Analysis
# Client-Ready Exploratory Data Analysis (EDA)
#
# This file is written in a Jupyter-style Python format using # %% cells.
# You can open it in VS Code and run it section by section like a notebook.


# %%
# 1. Import required libraries

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


# %%
# 2. Set display and chart style options

pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda value: f"{value:,.2f}")
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)


# %%
# 3. Define project paths
#
# BASE_DIR points to the main project folder.
# DATA_DIR contains the CSV files generated earlier.
# OUTPUT_DIR stores summary tables.
# IMAGE_DIR stores saved charts.

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = DATA_DIR / "eda_outputs"
IMAGE_DIR = BASE_DIR / "images"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
IMAGE_DIR.mkdir(parents=True, exist_ok=True)


# %%
# 4. Load the CSV files into pandas DataFrames

categories = pd.read_csv(DATA_DIR / "categories.csv")
products = pd.read_csv(DATA_DIR / "products.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")
orders = pd.read_csv(DATA_DIR / "orders.csv")
order_items = pd.read_csv(DATA_DIR / "order_items.csv")


# %%
# 5. Preview the data
#
# head() shows the first few rows so we can quickly understand the structure.

print("Categories")
print(categories.head(), end="\n\n")

print("Products")
print(products.head(), end="\n\n")

print("Customers")
print(customers.head(), end="\n\n")

print("Orders")
print(orders.head(), end="\n\n")

print("Order Items")
print(order_items.head(), end="\n\n")


# %%
# 6. Check shape and data types
#
# shape tells us how many rows and columns each table has.
# info() helps us confirm the data types.

print("Table Shapes")
print("categories:", categories.shape)
print("products:", products.shape)
print("customers:", customers.shape)
print("orders:", orders.shape)
print("order_items:", order_items.shape, end="\n\n")

print("Orders data types")
print(orders.dtypes, end="\n\n")

print("Order items data types")
print(order_items.dtypes, end="\n\n")


# %%
# 7. Basic data cleaning
#
# Convert date columns to proper datetime format.
# This is important for time-based analysis such as monthly revenue.

products["launch_date"] = pd.to_datetime(products["launch_date"])
customers["signup_date"] = pd.to_datetime(customers["signup_date"])
orders["order_date"] = pd.to_datetime(orders["order_date"])


# %%
# 8. Check missing values and duplicates
#
# This helps us verify data quality before analysis.

print("Missing Values")
print(
    {
        "categories": categories.isna().sum().sum(),
        "products": products.isna().sum().sum(),
        "customers": customers.isna().sum().sum(),
        "orders": orders.isna().sum().sum(),
        "order_items": order_items.isna().sum().sum(),
    },
    end="\n\n",
)

print("Duplicate Rows")
print(
    {
        "categories": categories.duplicated().sum(),
        "products": products.duplicated().sum(),
        "customers": customers.duplicated().sum(),
        "orders": orders.duplicated().sum(),
        "order_items": order_items.duplicated().sum(),
    },
    end="\n\n",
)


# %%
# 9. Create one merged sales DataFrame
#
# This is the main analysis table used for EDA.
# We join orders with order items, then products, categories, and customers.

sales = order_items.merge(orders, on="order_id", how="left")
sales = sales.merge(products, on="product_id", how="left")
sales = sales.merge(categories, on="category_id", how="left")
sales = sales.merge(customers, on="customer_id", how="left", suffixes=("", "_customer"))


# %%
# 10. Create additional analysis columns
#
# month_year helps us study trends over time.
# gross_sales is before discount.
# discount_value shows how much revenue was reduced because of discounts.

sales["month_year"] = sales["order_date"].dt.to_period("M").astype(str)
sales["gross_sales"] = sales["quantity"] * sales["unit_price"]
sales["discount_value"] = sales["gross_sales"] - sales["line_total"]


# %%
# 11. Filter valid sales rows
#
# Cancelled and Returned orders are excluded from revenue analysis
# because they do not represent successful final sales.

valid_sales = sales[~sales["order_status"].isin(["Cancelled", "Returned"])].copy()


# %%
# 12. Create KPI summary table
#
# These are the main business metrics you can show first in a client meeting.

total_revenue = valid_sales["line_total"].sum()
total_orders = valid_sales["order_id"].nunique()
total_customers = valid_sales["customer_id"].nunique()
average_order_value = valid_sales.groupby("order_id")["line_total"].sum().mean()
best_product = (
    valid_sales.groupby("product_name")["line_total"].sum().sort_values(ascending=False).index[0]
)
best_category = (
    valid_sales.groupby("category_name")["line_total"].sum().sort_values(ascending=False).index[0]
)
top_customer_row = (
    valid_sales.assign(full_name=valid_sales["first_name"] + " " + valid_sales["last_name"])
    .groupby(["customer_id", "full_name"])["line_total"]
    .sum()
    .reset_index()
    .sort_values("line_total", ascending=False)
    .iloc[0]
)
top_customer = f"{top_customer_row['full_name']} (ID {int(top_customer_row['customer_id'])})"

kpi_summary = pd.DataFrame(
    {
        "KPI": [
            "Total Revenue",
            "Total Orders",
            "Total Customers",
            "Average Order Value",
            "Best Product",
            "Best Category",
            "Top Customer",
        ],
        "Value": [
            round(total_revenue, 2),
            total_orders,
            total_customers,
            round(average_order_value, 2),
            best_product,
            best_category,
            top_customer,
        ],
    }
)

print("KPI Summary")
print(kpi_summary, end="\n\n")


# %%
# 13. Build summary tables for client reporting

monthly_revenue = (
    valid_sales.groupby("month_year")["line_total"]
    .sum()
    .reset_index()
    .rename(columns={"line_total": "monthly_revenue"})
)

category_revenue = (
    valid_sales.groupby("category_name")["line_total"]
    .agg(["sum", "mean", "count"])
    .reset_index()
    .rename(columns={"sum": "total_revenue", "mean": "avg_revenue", "count": "transactions"})
    .sort_values("total_revenue", ascending=False)
)

product_revenue = (
    valid_sales.groupby("product_name")["line_total"]
    .sum()
    .reset_index()
    .rename(columns={"line_total": "total_revenue"})
    .sort_values("total_revenue", ascending=False)
)

top_10_products = product_revenue.head(10)

customer_revenue = (
    valid_sales.assign(full_name=valid_sales["first_name"] + " " + valid_sales["last_name"])
    .groupby(["customer_id", "full_name", "city", "region"])["line_total"]
    .sum()
    .reset_index()
    .rename(columns={"line_total": "total_revenue"})
    .sort_values("total_revenue", ascending=False)
)

top_10_customers = customer_revenue.head(10)

region_revenue = (
    valid_sales.groupby("shipping_region")["line_total"]
    .sum()
    .reset_index()
    .rename(columns={"line_total": "total_revenue"})
    .sort_values("total_revenue", ascending=False)
)

city_revenue = (
    valid_sales.groupby("shipping_city")["line_total"]
    .sum()
    .reset_index()
    .rename(columns={"line_total": "total_revenue"})
    .sort_values("total_revenue", ascending=False)
)

order_value_table = (
    valid_sales.groupby("order_id")["line_total"]
    .sum()
    .reset_index()
    .rename(columns={"line_total": "order_value"})
)

customer_order_summary = (
    valid_sales.groupby("customer_id")
    .agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("line_total", "sum"),
        average_items_per_order=("quantity", "mean"),
    )
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

monthly_region_heatmap = (
    valid_sales.pivot_table(
        index="month_year",
        columns="shipping_region",
        values="line_total",
        aggfunc="sum",
        fill_value=0,
    )
)


# %%
# 14. Save summary tables
#
# These CSV files are useful in real projects because they can be shared
# with managers or used later in dashboards.

kpi_summary.to_csv(OUTPUT_DIR / "kpi_summary.csv", index=False)
monthly_revenue.to_csv(OUTPUT_DIR / "monthly_revenue.csv", index=False)
category_revenue.to_csv(OUTPUT_DIR / "category_revenue.csv", index=False)
top_10_products.to_csv(OUTPUT_DIR / "top_10_products.csv", index=False)
top_10_customers.to_csv(OUTPUT_DIR / "top_10_customers.csv", index=False)
region_revenue.to_csv(OUTPUT_DIR / "region_revenue.csv", index=False)
city_revenue.to_csv(OUTPUT_DIR / "city_revenue.csv", index=False)
order_value_table.to_csv(OUTPUT_DIR / "order_value_table.csv", index=False)
customer_order_summary.to_csv(OUTPUT_DIR / "customer_order_summary.csv", index=False)
monthly_region_heatmap.to_csv(OUTPUT_DIR / "monthly_region_heatmap.csv")


# %%
# 15. Show key analysis tables
#
# These are the tables you can discuss before moving to the charts.

print("Monthly Revenue")
print(monthly_revenue.head(12), end="\n\n")

print("Category Revenue")
print(category_revenue, end="\n\n")

print("Top 10 Products")
print(top_10_products, end="\n\n")

print("Top 10 Customers")
print(top_10_customers, end="\n\n")

print("Revenue by Region")
print(region_revenue, end="\n\n")


# %%
# 16. Chart 1: Monthly Revenue Trend
#
# What it shows:
# Revenue movement over time.
# Why it matters:
# It helps identify peak and slow sales periods.

plt.figure()
sns.lineplot(data=monthly_revenue, x="month_year", y="monthly_revenue", marker="o", color="navy")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "monthly_revenue_trend.png", dpi=300)
plt.show()


# %%
# 17. Chart 2: Revenue by Category
#
# What it shows:
# Which product categories contribute the most revenue.
# Why it matters:
# It helps the business know where to focus stock and marketing.

plt.figure()
sns.barplot(
    data=category_revenue,
    x="category_name",
    y="total_revenue",
    hue="category_name",
    palette="Blues_d",
    legend=False,
)
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "revenue_by_category.png", dpi=300)
plt.show()


# %%
# 18. Chart 3: Top 10 Products by Revenue

plt.figure()
sns.barplot(
    data=top_10_products,
    x="total_revenue",
    y="product_name",
    hue="product_name",
    palette="viridis",
    legend=False,
)
plt.title("Top 10 Products by Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "top_10_products.png", dpi=300)
plt.show()


# %%
# 19. Chart 4: Revenue Share by Region
#
# Pie charts should be used carefully.
# Here it works because there are only a few regions to compare.

plt.figure(figsize=(8, 8))
plt.pie(
    region_revenue["total_revenue"],
    labels=region_revenue["shipping_region"],
    autopct="%1.1f%%",
    startangle=140,
)
plt.title("Revenue Share by Region")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "revenue_share_by_region.png", dpi=300)
plt.show()


# %%
# 20. Chart 5: Distribution of Order Value
#
# This histogram helps us understand whether most orders are small,
# medium, or high in value.

plt.figure()
sns.histplot(order_value_table["order_value"], bins=30, kde=True, color="teal")
plt.title("Distribution of Order Value")
plt.xlabel("Order Value")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "order_value_distribution.png", dpi=300)
plt.show()


# %%
# 21. Chart 6: Product Price Spread by Category
#
# This box plot helps compare price ranges across categories.

plt.figure(figsize=(12, 6))
sns.boxplot(data=products.merge(categories, on="category_id", how="left"), x="category_name", y="price")
plt.title("Product Price Spread by Category")
plt.xlabel("Category")
plt.ylabel("Product Price")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "price_spread_by_category.png", dpi=300)
plt.show()


# %%
# 22. Chart 7: Monthly Revenue by Region Heatmap
#
# The heatmap helps identify region-wise seasonality patterns.

plt.figure(figsize=(12, 7))
sns.heatmap(monthly_region_heatmap, cmap="YlGnBu", annot=False)
plt.title("Monthly Revenue by Region Heatmap")
plt.xlabel("Region")
plt.ylabel("Month")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "monthly_region_heatmap.png", dpi=300)
plt.show()


# %%
# 23. Business insight summary
#
# These text outputs make it easier to explain the EDA to a client.

best_month_row = monthly_revenue.sort_values("monthly_revenue", ascending=False).iloc[0]
best_region_row = region_revenue.iloc[0]
best_product_row = top_10_products.iloc[0]

print("Client Summary")
print(f"1. Total revenue from valid sales is {total_revenue:,.2f}.")
print(f"2. The highest revenue month is {best_month_row['month_year']} with revenue of {best_month_row['monthly_revenue']:,.2f}.")
print(f"3. The top performing region is {best_region_row['shipping_region']} with revenue of {best_region_row['total_revenue']:,.2f}.")
print(f"4. The best product by revenue is {best_product_row['product_name']} with revenue of {best_product_row['total_revenue']:,.2f}.")
print(f"5. The best category is {best_category}.")


# %%
# 24. Recommended client storytelling order
#
# Use this order while presenting:
# 1. KPI Summary table
# 2. Monthly Revenue Trend
# 3. Revenue by Category
# 4. Top Products
# 5. Revenue by Region
# 6. Order Value Distribution
# 7. Final business recommendations

print("\nEDA process completed successfully.")
print(f"Summary tables saved in: {OUTPUT_DIR}")
print(f"Charts saved in: {IMAGE_DIR}")
