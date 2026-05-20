import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Save as PNG — most common
plt.savefig("chart.png", dpi=150, bbox_inches="tight")

# Save as PDF — for reports
plt.savefig("chart.pdf", bbox_inches="tight")

# Save as SVG — for web
plt.savefig("chart.svg", bbox_inches="tight")

# Always save BEFORE plt.show()
plt.savefig("chart.png")   # ← first
plt.show()                  # ← then show