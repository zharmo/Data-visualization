import numpy as np
import matplotlib.pyplot as plt
np.random.seed(42)
n = 200
age     = np.random.randint(18, 70, n)
balance = age * 2000 + np.random.randint(-20000, 20000, n)

fig, ax = plt.subplots(figsize=(10, 6))

scatter = ax.scatter(age, balance,
                     c=balance,
                     cmap="Blues",
                     alpha=0.7,
                     s=60,
                     edgecolors="white",
                     linewidth=0.5)

# Add colorbar
plt.colorbar(scatter, ax=ax, label="Balance (Taka)")

# Add trend line
z = np.polyfit(age, balance, 1)
p = np.poly1d(z)
ax.plot(sorted(age), p(sorted(age)),
        color="red", linewidth=2,
        linestyle="--", label="Trend")

ax.set_title("Age vs Balance", fontsize=16, fontweight="bold")
ax.set_xlabel("Age (years)")
ax.set_ylabel("Balance (Taka)")
ax.legend()
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()