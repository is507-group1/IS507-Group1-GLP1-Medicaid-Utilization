
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the enrollment-adjusted dataset
df = pd.read_csv("cms_glp1_enrollment_adjusted_2023_2025.csv")

# 2. Calculate quarterly average state-level rates
# Compare lower, midpoint, and upper suppression estimates
sensitivity = (
    df.groupby(["Year", "Quarter"])[
        ["Rate_1", "Rate_5_5", "Rate_10"]
    ]
    .mean()
    .reset_index()
)

# 3. Create a chronological quarter label
sensitivity["Period"] = (
    sensitivity["Year"].astype(str)
    + " "
    + sensitivity["Quarter"].astype(str)
)

# 4. Calculate the difference between scenarios
sensitivity["Range"] = (
    sensitivity["Rate_10"] - sensitivity["Rate_1"]
)

sensitivity["Midpoint_to_Lower_Difference"] = (
    sensitivity["Rate_5_5"] - sensitivity["Rate_1"]
)

sensitivity["Upper_to_Midpoint_Difference"] = (
    sensitivity["Rate_10"] - sensitivity["Rate_5_5"]
)

# 5. Save the sensitivity results
sensitivity.to_csv(
    "cms_glp1_sensitivity_results.csv",
    index=False
)

print("\nSENSITIVITY ANALYSIS RESULTS")
print(sensitivity.round(2).to_string(index=False))

# 6. Plot all three scenarios
plt.figure(figsize=(12, 6))

plt.plot(
    sensitivity["Period"],
    sensitivity["Rate_1"],
    marker="o",
    label="Lower bound (1)"
)

plt.plot(
    sensitivity["Period"],
    sensitivity["Rate_5_5"],
    marker="o",
    label="Midpoint (5.5)"
)

plt.plot(
    sensitivity["Period"],
    sensitivity["Rate_10"],
    marker="o",
    label="Upper bound (10)"
)

plt.title(
    "Sensitivity Analysis: GLP-1 Utilization Rates Under Different Imputation Scenarios"
)
plt.xlabel("Quarter")
plt.ylabel("Average State-Level Prescriptions per 1,000 Medicaid Enrollees")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "eda_suppression_sensitivity_comparison.png",
    dpi=300
)

plt.show()

print("\nSensitivity analysis completed.")
