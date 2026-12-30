import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)

# Load cleaned data
df = pd.read_csv("cleaned_sales_data.csv")
df = df.drop_duplicates(subset=["Order_ID"], keep="first")

# 1. CORRELATION MATRIX (Numerical columns)
num_cols = ["Age", "Quantity", "Unit_Price", "Total_Sales"]
corr_matrix = df[num_cols].corr()
print("=== CORRELATION MATRIX ===")
print(corr_matrix.round(3))

# Save correlation to text file
with open("multivariate_summary.txt", "w") as f:
    f.write("CORRELATION MATRIX\n")
    f.write(corr_matrix.round(3).to_string())
    f.write("\n")

# 2. CORRELATION HEATMAP
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap - Numerical Variables")
plt.tight_layout()
plt.savefig("charts/4_correlation_heatmap.png", dpi=150)
plt.close()

# 3. SCATTER PLOT: Quantity vs Total_Sales (colored by Category)
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Quantity", y="Total_Sales", hue="Category", alpha=0.6)
plt.title("Quantity vs Total Sales (by Category)")
plt.xlabel("Quantity")
plt.ylabel("Total Sales (INR)")
plt.tight_layout()
plt.savefig("charts/5_scatter_qty_sales.png", dpi=150)
plt.close()

# 4. SCATTER PLOT: Age vs Total_Sales (colored by Gender)
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Age", y="Total_Sales", hue="Gender", alpha=0.6)
plt.title("Age vs Total Sales (by Gender)")
plt.xlabel("Customer Age")
plt.ylabel("Total Sales (INR)")
plt.tight_layout()
plt.savefig("charts/6_scatter_age_sales.png", dpi=150)
plt.close()

# 5. PAIR PLOT (relationships between multiple variables)
pair_plot = sns.pairplot(df[num_cols + ["Category"]], hue="Category", diag_kind="kde", corner=True)
pair_plot.fig.suptitle("Pair Plot of Numerical Variables", y=1.02)
pair_plot.savefig("charts/7_pair_plot.png", dpi=150)
plt.close()

# 6. BAR CHART: Average Sales by Age Group & Gender (multivariate)
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x="Age_Group", y="Total_Sales", hue="Gender", estimator="mean", errorbar=None)
plt.title("Average Total Sales by Age Group and Gender")
plt.xlabel("Age Group")
plt.ylabel("Average Total Sales (INR)")
plt.tight_layout()
plt.savefig("charts/8_bar_agegender_sales.png", dpi=150)
plt.close()

print("\n✅ Multivariate charts saved in 'charts/' folder:")
print("   - 4_correlation_heatmap.png")
print("   - 5_scatter_qty_sales.png")
print("   - 6_scatter_age_sales.png")
print("   - 7_pair_plot.png")
print("   - 8_bar_agegender_sales.png")