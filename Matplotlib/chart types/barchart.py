import matplotlib.pyplot as plt
import numpy as np

cities    = ["Dhaka", "Hargeisa", "Mogadishu", "Chittagong"]
customers = [134, 128, 122, 116]
colors    = ["#2196F3", "#4CAF50", "#FF9800", "#E91E63"]

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(cities, customers, color=colors,
              width=0.6, edgecolor="white", linewidth=1.5)

# Add value on top of each bar
for bar, value in zip(bars, customers):
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 1,
            str(value),
            ha="center", va="bottom",
            fontweight="bold", fontsize=11)

ax.set_title("Customers by City", fontsize=16, fontweight="bold")
ax.set_xlabel("City")
ax.set_ylabel("Number of Customers")
ax.set_ylim(0, max(customers) * 1.15)
ax.grid(True, axis="y", alpha=0.3)

plt.tight_layout()
plt.show()