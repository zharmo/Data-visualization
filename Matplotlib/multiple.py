#pip install matplotlib seaborn
# Standard imports — memorize these
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from matplotlib.lines import lineStyles


fig, axes = plt.subplots(2, 2, figsize=(14, 10))
# 2 rows, 2 columns = 4 charts

# Chart 1 — top left
axes[0, 0].plot([1,2,3,4,5], [10,25,18,40,32])
axes[0, 0].set_title("Line Chart")


# Chart 2 — top right
axes[0, 1].bar(["A","B","C"], [30, 45, 25])
axes[0, 1].set_title("Bar Chart")

# Chart 3 — bottom left
axes[1, 0].scatter([1,2,3,4,5], [10,25,18,40,32])
axes[1, 0].set_title("Scatter Plot")

# Chart 4 — bottom right
axes[1, 1].hist([10,20,20,30,30,30,40,40,50], bins=5)
axes[1, 1].set_title("Histogram")

plt.suptitle("Dashboard", fontsize=18, fontweight="bold")
plt.tight_layout()
plt.show()