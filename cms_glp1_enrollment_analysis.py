
import pandas as pd
import matplotlib.pyplot as plt

# Load both datasets
prescriptions = pd.read_csv("cms_glp1_state_quarter_combined.csv")
enrollment = pd.read_csv(
    "medicaid_enrollment_2023_2025_quarterly_model_ready.csv"
)

# Standardize quarter formats
prescriptions["Quarter"] = (
    "Q" + prescriptions["Quarter"].astype(str)
)

enrollment["quarter"] = enrollment["quarter"].astype(str)

# Standardize state abbreviations
prescriptions["State"] = prescriptions["State"].astype(str).str.strip()
enrollment["state"] = enrollment["state"].astype(str).str.strip()

# Merge on state, year, and quarter
merged = prescriptions.merge(
    enrollment,
    left_on=["State", "Year", "Quarter"],
    right_on=["state", "year", "quarter"],
    how="inner",
    validate="one_to_one"
)

# Calculate prescriptions per 1,000 Medicaid enrollees
merged["Rate_5_5"] = (
    merged["Prescriptions_5_5"]
    / merged["avg_medicaid_enrollment"]
    * 1000
)

merged["Rate_1"] = (
    merged["Prescriptions_1"]
    / merged["avg_medicaid_enrollment"]
    * 1000
)

merged["Rate_10"] = (
    merged["Prescriptions_10"]
    / merged["avg_medicaid_enrollment"]
    * 1000
)

# Save merged dataset
merged.to_csv(
    "cms_glp1_enrollment_adjusted_2023_2025.csv",
    index=False
)

# Check results
print("MERGE COMPLETE")
print("Merged state-quarter rows:", len(merged))
print("States/jurisdictions:", merged["State"].nunique())
print("Years:", sorted(merged["Year"].unique()))

print("\nMissing values:")
print(merged[["avg_medicaid_enrollment", "Rate_5_5"]].isna().sum())

# Calculate quarterly average rates across states
quarterly_rates = (
    merged.groupby(["Year", "Quarter"])["Rate_5_5"]
    .mean()
    .reset_index()
)

quarterly_rates["Period"] = (
    quarterly_rates["Year"].astype(str)
    + " "
    + quarterly_rates["Quarter"]
)

# Plot enrollment-adjusted rates
plt.figure(figsize=(12, 6))

plt.plot(
    quarterly_rates["Period"],
    quarterly_rates["Rate_5_5"],
    marker="o"
)

plt.title(
    "Average Medicaid GLP-1 Prescription Rate per 1,000 Enrollees (2023–2025)"
)
plt.xlabel("Quarter")
plt.ylabel("Average Prescriptions per 1,000 Enrollees")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("eda_enrollment_adjusted_rates.png", dpi=300)
plt.show()

print("\nQuarterly average rates:")
print(quarterly_rates[["Period", "Rate_5_5"]])


# Save quarterly rate summary
quarterly_rates.to_csv(
    "cms_glp1_quarterly_average_rates.csv",
    index=False
)

# Create a second visualization
plt.figure(figsize=(12, 6))

plt.bar(
    quarterly_rates["Period"],
    quarterly_rates["Rate_5_5"]
)

plt.title("Average GLP-1 Prescription Rate per 1,000 Medicaid Enrollees")
plt.xlabel("Quarter")
plt.ylabel("Average Prescriptions per 1,000 Enrollees")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("eda_quarterly_average_rates_bar.png", dpi=300)
plt.show()

