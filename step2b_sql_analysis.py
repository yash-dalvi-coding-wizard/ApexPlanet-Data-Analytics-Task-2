import os
import sqlite3
import pandas as pd

# 1. Load cleaned data
df = pd.read_csv("cleaned_sales_data.csv")
df = df.drop_duplicates(subset=["Order_ID"], keep="first")

# Remove existing db if re-running
if os.path.exists("sales.db"):
    os.remove("sales.db")

# 2. Connect to SQLite database
conn = sqlite3.connect("sales.db")

# ALL columns included (fixing Order_Month_Name missing issue)
df.to_sql("sales", conn, if_exists="replace", index=False)

# 3. Create second table 'customers' for multi-table JOIN
customers_df = df[["Customer_ID", "Customer_Name", "Age", "Gender", "City", "Age_Group"]].drop_duplicates(subset=["Customer_ID"])
customers_df.to_sql("customers", conn, if_exists="replace", index=False)

print("✅ Database 'sales.db' created with tables: 'sales' and 'customers'")

# Helper function to run query and print result
def run_query(title, query):
    print("\n" + "="*60)
    print(f"📊 {title}")
    print("="*60)
    res = pd.read_sql_query(query, conn)
    print(res.to_string(index=False))
    return res

results = {}

# Q1: Top 5 Products by Total Revenue
q1 = """
SELECT Product, Category, 
       ROUND(SUM(Total_Sales), 2) AS Total_Revenue,
       SUM(Quantity) AS Units_Sold
FROM sales
GROUP BY Product, Category
ORDER BY Total_Revenue DESC
LIMIT 5;
"""
results["Q1_top_products"] = run_query("Q1: Top 5 Products by Revenue", q1)

# Q2: Monthly Sales Trend (2025)
q2 = """
SELECT Order_Month_Name, Order_Month,
       COUNT(Order_ID) AS Total_Orders,
       ROUND(SUM(Total_Sales), 2) AS Monthly_Revenue
FROM sales
WHERE Order_Year = 2025
GROUP BY Order_Month, Order_Month_Name
ORDER BY Order_Month;
"""
results["Q2_monthly_trend"] = run_query("Q2: Monthly Sales Trend (2025)", q2)

# Q3: Revenue by Product Category
q3 = """
SELECT Category,
       COUNT(Order_ID) AS Total_Orders,
       ROUND(AVG(Total_Sales), 2) AS Avg_Order_Value,
       ROUND(SUM(Total_Sales), 2) AS Total_Revenue
FROM sales
GROUP BY Category
ORDER BY Total_Revenue DESC;
"""
results["Q3_category_revenue"] = run_query("Q3: Revenue & Avg Order Value by Category", q3)

# Q4: Top 5 Cities by Revenue and Order Count
q4 = """
SELECT City,
       COUNT(Order_ID) AS Total_Orders,
       ROUND(SUM(Total_Sales), 2) AS Total_Revenue
FROM sales
WHERE City != 'Unknown'
GROUP BY City
ORDER BY Total_Revenue DESC
LIMIT 5;
"""
results["Q4_top_cities"] = run_query("Q4: Top 5 Cities by Revenue", q4)

# Q5: Spending by Age Group
q5 = """
SELECT Age_Group,
       COUNT(Order_ID) AS Total_Orders,
       ROUND(AVG(Total_Sales), 2) AS Avg_Spend,
       ROUND(SUM(Total_Sales), 2) AS Total_Spend
FROM sales
GROUP BY Age_Group
ORDER BY Total_Spend DESC;
"""
results["Q5_age_group"] = run_query("Q5: Spending by Age Group", q5)

# Q6: Multi-Table JOIN - Customer Demographics (Gender) vs Sales
q6 = """
SELECT c.Gender,
       COUNT(DISTINCT c.Customer_ID) AS Unique_Customers,
       COUNT(s.Order_ID) AS Total_Orders,
       ROUND(SUM(s.Total_Sales), 2) AS Total_Revenue,
       ROUND(AVG(s.Total_Sales), 2) AS Avg_Order_Value
FROM sales s
INNER JOIN customers c ON s.Customer_ID = c.Customer_ID
GROUP BY c.Gender
ORDER BY Total_Revenue DESC;
"""
results["Q6_multitable_join"] = run_query("Q6: Multi-Table JOIN - Gender-wise Sales Summary", q6)

# Save all query results into a text file for GitHub report
with open("sql_query_results.txt", "w", encoding="utf-8") as f:
    f.write("SQL BUSINESS QUESTIONS & RESULTS\n")
    f.write("Database: sales.db (SQLite)\n")
    for key, df_res in results.items():
        f.write(f"\n\n=== {key} ===\n")
        f.write(df_res.to_string(index=False))
        f.write("\n")

conn.close()
print("\n✅ All SQL results saved to 'sql_query_results.txt'")