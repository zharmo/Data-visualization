# =============================================
# Bank Customer Analysis Dashboard
# =============================================

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_style("whitegrid")
np.random.seed(42)
n = 500

df = pd.DataFrame({
    "age"         : np.random.randint(18, 70, n),
    "balance"     : np.random.randint(1000, 500000, n),
    "city"        : np.random.choice(
                    ["Dhaka","Hargeisa","Mogadishu","Chittagong"], n),
    "account_type": np.random.choice(
                    ["savings","current","fixed"], n),
    "credit_score": np.random.randint(300, 850, n),
    "monthly_txn" : np.random.randint(1, 50, n),
    "is_active"   : np.random.choice([True, False], n, p=[0.8,0.2])
})

# Add derived columns
df["risk_level"] = pd.cut(
    df["credit_score"],
    bins=[0, 500, 650, 750, 850],
    labels=["High Risk","Medium Risk","Low Risk","Excellent"]
)


# ---- Create Dashboard — 2x3 grid of charts ----
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle("🏦 Bank Customer Dashboard",
             fontsize=22, fontweight="bold", y=1.02)


# Chart 1 — Customers by City
city_counts = df["city"].value_counts()
colors = ["#2196F3","#4CAF50","#FF9800","#E91E63"]
axes[0,0].bar(city_counts.index, city_counts.values,
              color=colors, edgecolor="white", linewidth=1.5)
axes[0,0].set_title("Customers by City", fontweight="bold")
axes[0,0].set_ylabel("Count")
for i, (city, count) in enumerate(city_counts.items()):
    axes[0,0].text(i, count+1, str(count),
                   ha="center", fontweight="bold")


# Chart 2 — Balance Distribution
axes[0,1].hist(df["balance"], bins=30,
               color="#2196F3", edgecolor="white", alpha=0.85)
axes[0,1].axvline(df["balance"].mean(),
                  color="red", linestyle="--", linewidth=2,
                  label=f"Mean: {df['balance'].mean():,.0f}")
axes[0,1].set_title("Balance Distribution", fontweight="bold")
axes[0,1].set_xlabel("Balance (Taka)")
axes[0,1].legend()


# Chart 3 — Account Type Pie
acc_counts = df["account_type"].value_counts()
axes[0,2].pie(acc_counts.values,
              labels=acc_counts.index,
              autopct="%1.1f%%",
              colors=["#2196F3","#4CAF50","#FF9800"],
              startangle=90)
axes[0,2].set_title("Account Types", fontweight="bold")


# Chart 4 — Balance by City (Box Plot)
sns.boxplot(data=df, x="city", y="balance",
            palette="Blues", ax=axes[1,0])
axes[1,0].set_title("Balance by City", fontweight="bold")
axes[1,0].set_xlabel("")


# Chart 5 — Age vs Balance (Scatter)
scatter = axes[1,1].scatter(df["age"], df["balance"],
                             c=df["credit_score"],
                             cmap="RdYlGn",
                             alpha=0.5, s=30)
plt.colorbar(scatter, ax=axes[1,1], label="Credit Score")
axes[1,1].set_title("Age vs Balance", fontweight="bold")
axes[1,1].set_xlabel("Age")
axes[1,1].set_ylabel("Balance")


# Chart 6 — Risk Distribution
risk_counts = df["risk_level"].value_counts()
risk_colors = ["#f44336","#FF9800","#4CAF50","#2196F3"]
axes[1,2].bar(risk_counts.index, risk_counts.values,
              color=risk_colors, edgecolor="white")
axes[1,2].set_title("Risk Distribution", fontweight="bold")
axes[1,2].set_ylabel("Count")
for i, (risk, count) in enumerate(risk_counts.items()):
    axes[1,2].text(i, count+1, str(count),
                   ha="center", fontweight="bold")


plt.tight_layout()
plt.savefig("bank_dashboard.png", dpi=150,
            bbox_inches="tight")    # save as image!
plt.show()
print("✅ Dashboard saved as 'bank_dashboard.png'")