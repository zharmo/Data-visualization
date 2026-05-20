#pip install matplotlib seaborn
# Standard imports — memorize these
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from matplotlib.lines import lineStyles

# simple line chart
x= [1, 2, 3, 4, 5]
y= [10, 25, 18, 40, 32]


plt.figure(figsize=(10, 6))      # width=10, height=6 inches

plt.plot(x, y,
         color="blue",           # line color
         linewidth=2,            # line thickness
         linestyle="--",         # dashed line
         marker="o",             # circle at each point
         markersize=8,           # size of circle
         label="Monthly Sales")  # legend label

plt.title("Monthly Sales 2026", fontsize= 16, fontweight = "bold")
plt.xlabel("Month", fontsize= 12)
plt.ylabel("Sales (Taka)", fontsize= 12)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.show()

# Professional way — using fig and ax
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(x, y, color="blue", linewidth=2)
ax.set_title("Monthly Sales", fontsize=16)
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()