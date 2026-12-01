
import pandas as pd

# Load the completed imputed dataset
df = pd.read_csv("cms_glp1_imputed_2023_2025.csv")

# Keep regular GLP-1 medications only
df = df[df["Medication Category"] == "Regular GLP-1"].copy()

# Columns used for aggregation
group_cols = ["State", "Year", "Quarter"]

prescription_cols = [
    "Prescriptions_5_5",
    "Prescriptions_1",
    "Prescriptions_10"
]

# Check that required columns exist
required = group_cols + ["Utilization Type"] + prescription_cols
missing = [col for col in required if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

# Convert prescription columns to numeric
for col in prescription_cols:
    df[col] = pd.to_numeric(df[col], errors="raise")

# 1. Main dataset: combine FFSU and MCOU
combined = (
    df.groupby(group_cols, as_index=False)
      .agg(
          Prescriptions_5_5=("Prescriptions_5_5", "sum"),
          Prescriptions_1=("Prescriptions_1", "sum"),
          Prescriptions_10=("Prescriptions_10", "sum"),
          Source_Record_Count=("State", "size")
      )
      .sort_values(group_cols)
)

combined.to_csv("cms_glp1_state_quarter_combined.csv", index=False)

# 2. Backup dataset: retain separate utilization types
separate = (
    df.groupby(group_cols + ["Utilization Type"], as_index=False)
      .agg(
          Prescriptions_5_5=("Prescriptions_5_5", "sum"),
          Prescriptions_1=("Prescriptions_1", "sum"),
          Prescriptions_10=("Prescriptions_10", "sum"),
          Source_Record_Count=("State", "size")
      )
      .sort_values(group_cols + ["Utilization Type"])
)

separate.to_csv("cms_glp1_state_quarter_by_type.csv", index=False)

# Summary checks
print("AGGREGATION COMPLETE")
print("Combined state-quarter rows:", len(combined))
print("States/jurisdictions:", combined["State"].nunique())
print("Years:", sorted(combined["Year"].unique()))
print("Quarters:", sorted(combined["Quarter"].unique()))

print("\nRows per year:")
print(combined.groupby("Year").size())

print("\nUtilization types in separate file:")
print(sorted(df["Utilization Type"].dropna().unique()))

print("\nMissing values:")
print(combined[prescription_cols].isna().sum())

print("\nSaved:")
print("- cms_glp1_state_quarter_combined.csv")
print("- cms_glp1_state_quarter_by_type.csv")

# Validate FFSU + MCOU aggregation
check = separate.groupby(group_cols)[prescription_cols].sum()

check = check.sort_index()
combined_check = combined.set_index(group_cols)[prescription_cols].sort_index()

print("\nFFSU + MCOU aggregation matches:",
      check.equals(combined_check))