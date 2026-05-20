# =========================================================
# 🔴 ADVANCED EDA VISUAL REPORT — BANKING DATASET
# =========================================================

# -----------------------------
# Import Libraries
# -----------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Style Settings
# -----------------------------
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (18, 14)
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.titleweight"] = "bold"

# -----------------------------
# Generate Dataset
# -----------------------------
np.random.seed(42)
n = 1000

df = pd.DataFrame({

    "customer_id" : range(1, n + 1),

    "age" : np.random.randint(18, 70, n),

    "balance" : np.random.randint(1000, 500000, n),

    "city" : np.random.choice(
        ["Dhaka", "Hargeisa", "Mogadishu", "Chittagong"],
        n
    ),

    "account_type" : np.random.choice(
        ["Savings", "Current", "Fixed"],
        n
    ),

    "credit_score" : np.random.randint(300, 850, n),

    "monthly_txn" : np.random.randint(1, 50, n),

    "month" : np.random.choice(
        ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
         "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        n
    )
})

# -----------------------------
# Create Risk Levels
# -----------------------------
df["risk_level"] = pd.cut(
    df["credit_score"],
    bins=[0, 500, 650, 750, 850],
    labels=["High Risk", "Medium Risk",
            "Low Risk", "Excellent"]
)

# -----------------------------
# Dataset Preview
# -----------------------------
print("=" * 60)
print("🏦 BANKING DATASET PREVIEW")
print("=" * 60)
print(df.head())

# =========================================================
# CREATE VISUAL REPORT
# =========================================================

fig, axes = plt.subplots(4, 2, figsize=(20, 24))

fig.suptitle(
    "🏦 Advanced Banking EDA Visual Report",
    fontsize=24,
    fontweight="bold",
    y=1.02
)

# =========================================================
# 1️⃣ LINE CHART — Monthly Transaction Trends
# =========================================================
monthly_trend = df.groupby("month")["monthly_txn"].sum()

month_order = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

monthly_trend = monthly_trend.reindex(month_order)

axes[0,0].plot(
    monthly_trend.index,
    monthly_trend.values,
    marker="o",
    linewidth=3
)

axes[0,0].set_title("Monthly Transaction Trends")
axes[0,0].set_xlabel("Month")
axes[0,0].set_ylabel("Total Transactions")

# =========================================================
# 2️⃣ BAR CHART — Total Balance by City
# =========================================================
city_balance = df.groupby("city")["balance"].sum()

axes[0,1].bar(
    city_balance.index,
    city_balance.values,
    color=sns.color_palette("Set2"),
    edgecolor="black"
)

axes[0,1].set_title("Total Balance by City")
axes[0,1].set_ylabel("Total Balance")

for i, value in enumerate(city_balance.values):
    axes[0,1].text(
        i,
        value,
        f"{value:,.0f}",
        ha="center",
        fontsize=9
    )

# =========================================================
# 3️⃣ HISTOGRAM — Credit Score Distribution
# =========================================================
axes[1,0].hist(
    df["credit_score"],
    bins=30,
    color="skyblue",
    edgecolor="white"
)

axes[1,0].axvline(
    df["credit_score"].mean(),
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Mean: {df['credit_score'].mean():.0f}"
)

axes[1,0].set_title("Credit Score Distribution")
axes[1,0].set_xlabel("Credit Score")
axes[1,0].set_ylabel("Frequency")
axes[1,0].legend()

# =========================================================
# 4️⃣ SCATTER — Age vs Balance Colored by Risk
# =========================================================
sns.scatterplot(
    data=df,
    x="age",
    y="balance",
    hue="risk_level",
    palette="RdYlGn",
    alpha=0.7,
    ax=axes[1,1]
)

axes[1,1].set_title("Age vs Balance by Risk Level")
axes[1,1].set_xlabel("Age")
axes[1,1].set_ylabel("Balance")

# =========================================================
# 5️⃣ PIE CHART — Account Type Breakdown
# =========================================================
account_counts = df["account_type"].value_counts()

axes[2,0].pie(
    account_counts.values,
    labels=account_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#42A5F5", "#66BB6A", "#FFA726"],
    wedgeprops={"edgecolor": "white"}
)

axes[2,0].set_title("Account Type Breakdown")

# =========================================================
# 6️⃣ HEATMAP — Correlation Matrix
# =========================================================
numeric_df = df.select_dtypes(include=np.number)

correlation = numeric_df.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    ax=axes[2,1]
)

axes[2,1].set_title("Correlation Matrix")

# =========================================================
# 7️⃣ BOX PLOT — Balance by Account Type
# =========================================================
sns.boxplot(
    data=df,
    x="account_type",
    y="balance",
    palette="Set3",
    ax=axes[3,0]
)

axes[3,0].set_title("Balance by Account Type")
axes[3,0].set_xlabel("Account Type")
axes[3,0].set_ylabel("Balance")

# =========================================================
# 8️⃣ COUNT PLOT — Risk Level Distribution
# =========================================================
sns.countplot(
    data=df,
    x="risk_level",
    palette="viridis",
    ax=axes[3,1]
)

axes[3,1].set_title("Risk Level Distribution")
axes[3,1].set_xlabel("Risk Level")
axes[3,1].set_ylabel("Count")

# Add values above bars
for container in axes[3,1].containers:
    axes[3,1].bar_label(container)

# =========================================================
# FINAL LAYOUT
# =========================================================
plt.tight_layout()

# Save Report
plt.savefig(
    "advanced_banking_eda_report.png",
    dpi=300,
    bbox_inches="tight"
)

# Show Report
plt.show()

# =========================================================
# ADDITIONAL ANALYSIS
# =========================================================

print("\n" + "=" * 60)
print("📊 ADVANCED EDA SUMMARY")
print("=" * 60)

print(f"Total Customers      : {len(df)}")

print(f"Average Balance      : {df['balance'].mean():,.2f}")

print(f"Highest Balance      : {df['balance'].max():,.2f}")

print(f"Average Credit Score : {df['credit_score'].mean():.2f}")

print(f"Most Common City     : {df['city'].mode()[0]}")

print(f"Most Used Account    : {df['account_type'].mode()[0]}")

print("=" * 60)

print("\n✅ Visual report saved as:")
print("advanced_banking_eda_report.png")