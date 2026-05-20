import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
n = 300

df = pd.DataFrame({
    "age"         : np.random.randint(18, 70, n),
    "balance"     : np.random.randint(1000, 500000, n),
    "city"        : np.random.choice(
                    ["Dhaka","Hargeisa","Mogadishu"], n),
    "account_type": np.random.choice(
                    ["savings","current","fixed"], n),
    "credit_score": np.random.randint(300, 850, n),
    "is_active"   : np.random.choice([True, False], n)
})


# ---- Box Plot — shows distribution and outliers ----
fig, ax = plt.subplots(figsize=(10, 6))
sns.boxplot(data=df, x="city", y="balance",
            palette="Blues", ax=ax)
ax.set_title("Balance Distribution by City",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ---- Violin Plot — like boxplot but shows full distribution ----
fig, ax = plt.subplots(figsize=(10, 6))
sns.violinplot(data=df, x="account_type", y="balance",
               palette="husl", ax=ax)
ax.set_title("Balance by Account Type",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ---- Count Plot — like bar chart for categories ----
fig, ax = plt.subplots(figsize=(10, 6))
sns.countplot(data=df, x="city",
              palette="Blues", ax=ax)
ax.set_title("Customer Count by City",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ---- Heatmap — shows correlation matrix ----
fig, ax = plt.subplots(figsize=(8, 6))
corr = df[["age","balance","credit_score"]].corr()
sns.heatmap(corr,
            annot=True,          # show numbers
            fmt=".2f",           # 2 decimal places
            cmap="Blues",        # color scheme
            linewidths=0.5,
            ax=ax)
ax.set_title("Correlation Heatmap",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ---- Pair Plot — all variables against each other ----
# Great for first look at relationships
sns.pairplot(df[["age","balance","credit_score"]],
             diag_kind="kde",
             plot_kws={"alpha": 0.5})
plt.suptitle("Pair Plot", y=1.02,
             fontsize=16, fontweight="bold")
plt.show()