import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create output folder for charts
os.makedirs("charts", exist_ok=True)

# Load cleaned data
df = pd.read_csv("cleaned_sales_data.csv")

# Fix: drop duplicate Order_IDs if any (your text sample showed some repeated ORD100050)
df = df.drop_duplicates(subset=["Order_ID"], keep="first")

print("=== DATASET SHAPE ===")
print(df.shape)

# 1. NUMERICAL SUMMARY STATISTICS
num_cols = ["Age", "Quantity", "Unit_Price", "Total_Sales"]
print("\n=== NUMERICAL SUMMARY STATISTICS ===")
num_summary = df[num_cols].describe().T
num_summary["median"] = df[num_cols].median()
print(num_summary[["count", "mean", "std", "min", "50%", "median", "max"]].round(2))

# 2. CATEGORICAL SUMMARY STATISTICS
cat_cols = ["Gender", "City", "Category", "Age_Group"]
print("\n=== CATEGORICAL SUMMARY STATISTICS ===")
for col in cat_cols:
    print(f"\n--- {col} ---")
    print(df[col].value_counts(dropna=False))

# Save summary tables to a text file for your GitHub report
with open("univariate_summary.txt", "w") as f:
    f.write("NUMERICAL SUMMARY\n")
    f.write(num_summary.round(2).to_string())
    f.write("\n\nCATEGORICAL COUNTS\n")
    for col in cat_cols:
        f.write(f"\n--- {col} ---\n")
        f.write(df[col].value_counts(dropna=False).to_string())
        f.write("\n")

# 3. CHARTS (Histograms + Bar Charts)
sns.set_theme(style="whitegrid")

# Chart 1: Histogram of Total Sales & Age
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
sns.histplot(df["Total_Sales"], bins=30, kde=True, ax=axes[0], color="teal")
axes[0].set_title("Distribution of Total Sales")
axes[0].set_xlabel("Total Sales (INR)")

sns.histplot(df["Age"], bins=15, kde=True, ax=axes[1], color="coral")
axes[1].set_title("Distribution of Customer Age")
axes[1].set_xlabel("Age (Years)")
plt.tight_layout()
plt.savefig("charts/1_hist_sales_age.png", dpi=150)
plt.close()

# Chart 2: Bar chart - Revenue by Category
cat_rev = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(8, 4))
sns.barplot(x=cat_rev.index, y=cat_rev.values, palette="viridis")
plt.title("Total Revenue by Product Category")
plt.ylabel("Total Sales (INR)")
plt.xlabel("Category")
plt.tight_layout()
plt.savefig("charts/2_bar_category_revenue.png", dpi=150)
plt.close()

# Chart 3: Bar chart - Orders by City & Gender
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
city_counts = df["City"].value_counts()
sns.barplot(x=city_counts.index, y=city_counts.values, ax=axes[0], palette="Blues_r")
axes[0].set_title("Order Count by City")
axes[0].tick_params(axis="x", rotation=30)

gender_counts = df["Gender"].value_counts()
sns.barplot(x=gender_counts.index, y=gender_counts.values, ax=axes[1], palette="Set2")
axes[1].set_title("Order Count by Gender")
plt.tight_layout()
plt.savefig("charts/3_bar_city_gender.png", dpi=150)
plt.close()

print("\n✅ Done! Saved 'univariate_summary.txt' and 3 chart images in the 'charts/' folder.")