import numpy as np
import matplotlib.pyplot as plt

account_types = ["Savings", "Current", "Fixed"]
counts        = [245, 168, 87]
colors        = ["#2196F3", "#4CAF50", "#FF9800"]
explode       = [0.05, 0.05, 0.05]   # slight separation

fig, ax = plt.subplots(figsize=(8, 8))

wedges, texts, autotexts = ax.pie(
    counts,
    labels=account_types,
    colors=colors,
    explode=explode,
    autopct="%1.1f%%",
    startangle=90,
    textprops={"fontsize": 12}
)

for autotext in autotexts:
    autotext.set_fontweight("bold")

ax.set_title("Account Type Distribution",
             fontsize=16, fontweight="bold")

plt.tight_layout()
plt.show()