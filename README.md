# 📊 ApexPlanet Data Analytics Internship — Task 2

> **Note:** All 8 chart images are uploaded in the main repository folder (e.g. 1_hist_sales_age.png, 2_bar_category_revenue.png, ...).

## Objective
Exploratory Data Analysis (EDA) & Business Intelligence using Python, SQL, and Dashboard Mock-up.

## Dataset
- File: `cleaned_sales_data.csv`
- Total Records: 992 (498 unique Order_IDs after deduplication)
- Key Fields: Order_ID, Order_Date, Customer_ID, Age, Gender, City, Product, Category, Quantity, Unit_Price, Total_Sales

## 1. Descriptive Statistics & Univariate Analysis
- Numerical summary: Age (mean 41.4), Quantity (mean 5.5), Unit_Price, Total_Sales
- Charts: histograms & bar charts in `charts/`

## 2. SQL Business Questions (6 Questions)
- Database: `sales.db` (SQLite) with tables `sales` and `customers`
- Q1: Top 5 Products by Revenue
- Q2: Monthly Sales Trend (2025)
- Q3: Revenue & Avg Order Value by Category
- Q4: Top 5 Cities by Revenue
- Q5: Spending by Age Group
- Q6: Multi-Table JOIN — Gender-wise Sales Summary
- Full results: `sql_query_results.txt`

## 3. Multivariate Analysis & Correlation
- Correlation: Quantity vs Sales (0.65), Unit_Price vs Sales (0.69), Age vs Sales (0.001)
- Charts: heatmap, scatter plots, pair plot in `charts/`

## 4. Static Dashboard Mock-up
- File: `Task2_Dashboard_Mockup.pptx`
- Proposed KPIs: Total Revenue, AOV, Units Sold by Category, Top City Revenue, Revenue by Gender/Age Group, Top 5 Products

## Tools Used
Python 3.13, Pandas, Matplotlib, Seaborn, SQLite3, PowerPoint, VS Code
