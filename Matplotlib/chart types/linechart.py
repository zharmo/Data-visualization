import matplotlib.pyplot as plt
import numpy as np

months = ["Jan","Feb","Mar","Apr","May",
          "Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
sales  = [120,135,128,145,160,175,168,190,182,200,195,220]

fig, ax = plt.subplots(figsize=(12,5))

ax.plot(months, sales,
        color="#2196F3",
        linewidth=2.5,
        marker="o",
        markersize=7,
        markerfacecolor="white",
        markeredgewidth=2)

# fill area under line
ax.fill_between(months, sales, alpha=0.1, color="#2196F3")

ax.set_title("Monthly Sales 2026", fontsize=16, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Sales (units)")
ax.grid(True, alpha=0.3, linestyle="--")

# Add value labels on each point
for i, (month, sale) in enumerate(zip(months, sales)):
    ax.annotate(str(sale),
        xy = (i, sale),
        xytext=(0, 10),
        textcoords="offset points",
        ha="center",
        fontsize=9)
plt.tight_layout()

plt.show()