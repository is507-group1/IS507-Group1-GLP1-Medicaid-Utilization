import pandas as pd
import matplotlib.pyplot as plt

# Load aggregated CMS dataset
df = pd.read_csv("cms_glp1_state_quarter_combined.csv")

# Calculate total prescriptions across all states for each quarter
quarterly = (
    df.groupby(["Year", "Quarter"])["Prescriptions_5_5"]
    .sum()
    .reset_index()
)

# Create chronological labels
quarterly["Period"] = (
    quarterly["Year"].astype(str)
    + " Q"
    + quarterly["Quarter"].astype(str)
)

# Plot quarterly prescription trends
plt.figure(figsize=(12, 6))

plt.plot(
    quarterly["Period"],
    quarterly["Prescriptions_5_5"],
    marker="o"
)

plt.title("Total Medicaid GLP-1 Prescriptions by Quarter (2023–2025)")
plt.xlabel("Quarter")
plt.ylabel("Estimated GLP-1 Prescriptions")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("eda_quarterly_glp1_trends.png", dpi=300)
plt.show()

print("\nQuarterly GLP-1 prescription totals:")
print(quarterly[["Period", "Prescriptions_5_5"]])

df = df[df["State"] != "XX"].copy()

# ----------------------------------
# Visualization 2: State comparisons
# ----------------------------------

# Calculate total prescriptions by state across all quarters
# Exclude XX for state comparisons only
state_df = df[df["State"] != "XX"].copy()

state_totals = (
    state_df.groupby("State")["Prescriptions_5_5"]
    .sum()
    .sort_values(ascending=False)
)

# Select the 10 states with the highest totals
top_states = state_totals.head(10)

plt.figure(figsize=(12, 6))

top_states.sort_values().plot(kind="barh")

plt.title("Top 10 Jurisdictions by Total GLP-1 Prescriptions (2023–2025)")
plt.xlabel("Estimated GLP-1 Prescriptions")
plt.ylabel("State/Jurisdiction")

plt.tight_layout()
plt.savefig("eda_top_states_glp1.png", dpi=300)
plt.show()

print("\nTop 10 jurisdictions by prescriptions:")
print(top_states)


# ----------------------------------
# Visualization 3: Suppression trends
# ----------------------------------

# Load the imputed record-level dataset
imputed_df = pd.read_csv("cms_glp1_imputed_2023_2025.csv")

# Identify suppressed records
imputed_df["Suppressed"] = (
    imputed_df["Suppression Used"]
    .astype(str)
    .str.lower()
    .str.strip()
    .eq("true")
)

# Calculate annual suppression statistics
suppression_summary = (
    imputed_df.groupby("Analysis Year")
    .agg(
        Total_Records=("Suppressed", "size"),
        Suppressed_Records=("Suppressed", "sum")
    )
)

suppression_summary["Suppression_Rate"] = (
    suppression_summary["Suppressed_Records"]
    / suppression_summary["Total_Records"] * 100
)

# Plot suppression rates
plt.figure(figsize=(9, 5))

plt.bar(
    suppression_summary.index.astype(str),
    suppression_summary["Suppression_Rate"]
)

plt.title("GLP-1 Prescription Record Suppression Rate (2023–2025)")
plt.xlabel("Year")
plt.ylabel("Suppressed Records (%)")

plt.tight_layout()
plt.savefig("eda_suppression_trends.png", dpi=300)
plt.show()

print("\nAnnual suppression summary:")
print(suppression_summary)
