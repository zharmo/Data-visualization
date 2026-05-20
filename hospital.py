# =========================================================
# 🏥 Hospital Management Analytics Dashboard
# Complete Professional Data Visualization Project
# =========================================================

# -----------------------------
# Import Libraries
# -----------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Dashboard Style
# -----------------------------
sns.set_style("whitegrid")
plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.facecolor"] = "white"
plt.rcParams["font.size"] = 10

# -----------------------------
# Generate Random Hospital Data
# -----------------------------
np.random.seed(42)
n = 1000

df = pd.DataFrame({

    # Patient Information
    "patient_id"      : range(1, n + 1),
    "age"             : np.random.randint(1, 90, n),
    "gender"          : np.random.choice(
                        ["Male", "Female"], n),

    # Hospital Information
    "department"      : np.random.choice(
                        ["Cardiology", "Neurology",
                         "Orthopedics", "Emergency",
                         "Pediatrics", "Oncology"], n),

    "doctor"          : np.random.choice(
                        ["Dr. Ahmed", "Dr. Sharma",
                         "Dr. Ali", "Dr. Fatima",
                         "Dr. Hassan", "Dr. Khan"], n),

    # Medical Information
    "disease"         : np.random.choice(
                        ["Flu", "Diabetes", "Heart Disease",
                         "Fracture", "Cancer", "Migraine",
                         "Covid-19"], n),

    "admission_type"  : np.random.choice(
                        ["Emergency", "Routine", "Referral"], n),

    "stay_days"       : np.random.randint(1, 30, n),

    "treatment_cost"  : np.random.randint(5000, 500000, n),

    "satisfaction"    : np.random.randint(1, 11, n),

    "blood_pressure"  : np.random.randint(90, 180, n),

    "heart_rate"      : np.random.randint(60, 140, n),

    "is_critical"     : np.random.choice(
                        [True, False], n,
                        p=[0.15, 0.85])
})

# -----------------------------
# Derived Columns
# -----------------------------

# Age Group
df["age_group"] = pd.cut(
    df["age"],
    bins=[0, 18, 35, 50, 65, 100],
    labels=["Child", "Young Adult",
            "Adult", "Senior", "Elder"]
)

# Cost Category
df["cost_level"] = pd.cut(
    df["treatment_cost"],
    bins=[0, 50000, 150000, 300000, 500000],
    labels=["Low", "Medium", "High", "Very High"]
)

# Patient Risk Level
df["risk_level"] = pd.cut(
    df["blood_pressure"],
    bins=[0, 100, 130, 160, 250],
    labels=["Low", "Moderate", "High", "Critical"]
)

# -----------------------------
# Summary Statistics
# -----------------------------
total_patients = len(df)
avg_cost = df["treatment_cost"].mean()
critical_cases = df["is_critical"].sum()
avg_stay = df["stay_days"].mean()

print("=" * 55)
print("🏥 HOSPITAL ANALYTICS SUMMARY")
print("=" * 55)
print(f"Total Patients       : {total_patients}")
print(f"Average Treatment    : {avg_cost:,.0f} Taka")
print(f"Critical Cases       : {critical_cases}")
print(f"Average Stay         : {avg_stay:.1f} Days")
print("=" * 55)

# =========================================================
# Create Dashboard
# =========================================================

fig, axes = plt.subplots(3, 3, figsize=(22, 16))

fig.suptitle(
    "🏥 Hospital Management Analytics Dashboard",
    fontsize=24,
    fontweight="bold",
    y=1.02
)

# =========================================================
# CHART 1 — Patients by Department
# =========================================================
dept_counts = df["department"].value_counts()

axes[0,0].bar(
    dept_counts.index,
    dept_counts.values,
    color=sns.color_palette("Set2"),
    edgecolor="black",
    linewidth=1
)

axes[0,0].set_title(
    "Patients by Department",
    fontsize=14,
    fontweight="bold"
)

axes[0,0].set_ylabel("Number of Patients")
axes[0,0].tick_params(axis="x", rotation=20)

for i, value in enumerate(dept_counts.values):
    axes[0,0].text(
        i,
        value + 5,
        str(value),
        ha="center",
        fontweight="bold"
    )

# =========================================================
# CHART 2 — Treatment Cost Distribution
# =========================================================
axes[0,1].hist(
    df["treatment_cost"],
    bins=30,
    color="#2196F3",
    edgecolor="white",
    alpha=0.9
)

axes[0,1].axvline(
    df["treatment_cost"].mean(),
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Mean: {df['treatment_cost'].mean():,.0f}"
)

axes[0,1].set_title(
    "Treatment Cost Distribution",
    fontsize=14,
    fontweight="bold"
)

axes[0,1].set_xlabel("Treatment Cost")
axes[0,1].set_ylabel("Frequency")
axes[0,1].legend()

# =========================================================
# CHART 3 — Gender Distribution
# =========================================================
gender_counts = df["gender"].value_counts()

axes[0,2].pie(
    gender_counts.values,
    labels=gender_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#42A5F5", "#EC407A"],
    wedgeprops={"edgecolor": "white"}
)

axes[0,2].set_title(
    "Gender Distribution",
    fontsize=14,
    fontweight="bold"
)

# =========================================================
# CHART 4 — Stay Days by Department
# =========================================================
sns.boxplot(
    data=df,
    x="department",
    y="stay_days",
    palette="coolwarm",
    ax=axes[1,0]
)

axes[1,0].set_title(
    "Hospital Stay by Department",
    fontsize=14,
    fontweight="bold"
)

axes[1,0].tick_params(axis="x", rotation=20)

# =========================================================
# CHART 5 — Age vs Treatment Cost
# =========================================================
scatter = axes[1,1].scatter(
    df["age"],
    df["treatment_cost"],
    c=df["satisfaction"],
    cmap="viridis",
    alpha=0.6,
    s=40
)

plt.colorbar(
    scatter,
    ax=axes[1,1],
    label="Satisfaction Score"
)

axes[1,1].set_title(
    "Age vs Treatment Cost",
    fontsize=14,
    fontweight="bold"
)

axes[1,1].set_xlabel("Age")
axes[1,1].set_ylabel("Treatment Cost")

# =========================================================
# CHART 6 — Risk Level Distribution
# =========================================================
risk_counts = df["risk_level"].value_counts()

axes[1,2].bar(
    risk_counts.index,
    risk_counts.values,
    color=["green", "orange", "red", "darkred"],
    edgecolor="black"
)

axes[1,2].set_title(
    "Patient Risk Levels",
    fontsize=14,
    fontweight="bold"
)

axes[1,2].set_ylabel("Patients")

for i, value in enumerate(risk_counts.values):
    axes[1,2].text(
        i,
        value + 3,
        str(value),
        ha="center",
        fontweight="bold"
    )

# =========================================================
# CHART 7 — Disease Frequency
# =========================================================
disease_counts = df["disease"].value_counts()

axes[2,0].barh(
    disease_counts.index,
    disease_counts.values,
    color=sns.color_palette("flare")
)

axes[2,0].set_title(
    "Disease Frequency",
    fontsize=14,
    fontweight="bold"
)

axes[2,0].set_xlabel("Count")

# =========================================================
# CHART 8 — Average Treatment Cost by Department
# =========================================================
avg_dept_cost = df.groupby(
    "department"
)["treatment_cost"].mean().sort_values()

axes[2,1].plot(
    avg_dept_cost.index,
    avg_dept_cost.values,
    marker="o",
    linewidth=3
)

axes[2,1].set_title(
    "Average Cost by Department",
    fontsize=14,
    fontweight="bold"
)

axes[2,1].set_ylabel("Average Cost")
axes[2,1].tick_params(axis="x", rotation=20)

# =========================================================
# CHART 9 — Critical vs Non-Critical Patients
# =========================================================
critical_counts = df["is_critical"].value_counts()

axes[2,2].pie(
    critical_counts.values,
    labels=["Non-Critical", "Critical"],
    autopct="%1.1f%%",
    colors=["#66BB6A", "#EF5350"],
    startangle=90,
    explode=[0, 0.1],
    shadow=True
)

axes[2,2].set_title(
    "Critical Cases Overview",
    fontsize=14,
    fontweight="bold"
)

# =========================================================
# Layout Adjustments
# =========================================================
plt.tight_layout()

# Save Dashboard
plt.savefig(
    "hospital_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

# Show Dashboard
plt.show()

# =========================================================
# Additional Analysis
# =========================================================

print("\n📊 Additional Insights")
print("=" * 55)

# Most Common Disease
most_common_disease = df["disease"].value_counts().idxmax()
print(f"Most Common Disease : {most_common_disease}")

# Most Expensive Department
expensive_dept = avg_dept_cost.idxmax()
print(f"Most Expensive Dept : {expensive_dept}")

# Average Satisfaction
avg_satisfaction = df["satisfaction"].mean()
print(f"Average Satisfaction: {avg_satisfaction:.2f}/10")

# Longest Stay
longest_stay = df["stay_days"].max()
print(f"Longest Hospital Stay: {longest_stay} Days")

print("=" * 55)

print("\n✅ Dashboard saved as 'hospital_dashboard.png'")
print("✅ Hospital analytics completed successfully!")