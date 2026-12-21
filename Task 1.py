import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset from Day 3
df = pd.read_csv("employees.csv")

# ---------------------------------------------------------
# 1. Bar Chart: Average Salary per Department
# ---------------------------------------------------------
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values, color="steelblue", edgecolor="black")

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Add value labels on top of each bar
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:,.2f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.savefig("1_average_salary_bar.png", dpi=300)
plt.close()

# ---------------------------------------------------------
# 2. Histogram: Distribution of Salaries (5 Bins)
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, color="mediumseagreen", edgecolor="black")

plt.title("Salary Distribution (5 Bins)")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("2_salary_histogram.png", dpi=300)
plt.close()

# ---------------------------------------------------------
# 3. Scatter Plot: ID vs Salary Coloured by Department
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))

for dept, group in df.groupby("department"):
    plt.scatter(group["id"], group["salary"], label=dept, alpha=0.8)

plt.title("Employee ID vs. Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.tight_layout()
plt.savefig("3_id_vs_salary_scatter.png", dpi=300)
plt.close()

# ---------------------------------------------------------
# 4. Line Chart: Monthly Sales (Jan to Jun)
# ---------------------------------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o", linestyle="-", color="darkorange", linewidth=2)

plt.title("Monthly Sales (Jan to Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("4_monthly_sales_line.png", dpi=300)
plt.close()

print("All 4 charts have been saved as PNG files.")