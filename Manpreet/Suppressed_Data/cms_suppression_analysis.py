import pandas as pd

FILES = {
    2023: "glp1_filtered_2023.csv",
    2024: "glp1_filtered_2024.csv",
    2025: "glp1_filtered_2025.csv"
}

results = []

for year, filename in FILES.items():

    print(f"Analyzing {year}...")

    df = pd.read_csv(
        filename,
        dtype={"NDC": "string"},
        low_memory=False
    )

    # Standardize suppression values
    df["Suppression Used"] = (
        df["Suppression Used"]
        .astype(str)
        .str.lower()
        .str.strip()
    )

    # Group by medication, category, and utilization type
    grouped = (
        df.groupby(
            [
                "Medication",
                "Medication Category",
                "Utilization Type",
                "Suppression Used"
            ],
            dropna=False
        )
        .size()
        .reset_index(name="Record Count")
    )

    grouped["Year"] = year

    results.append(grouped)

# Combine all three years
final_results = pd.concat(results, ignore_index=True)

# Save detailed results
final_results.to_csv(
    "cms_suppression_by_medication.csv",
    index=False
)

# Create a simpler summary
summary = (
    final_results.groupby(
        ["Year", "Medication", "Medication Category",
         "Suppression Used"]
    )["Record Count"]
    .sum()
    .reset_index()
)

summary.to_csv(
    "cms_suppression_summary.csv",
    index=False
)

print("\nSUPPRESSION ANALYSIS COMPLETE!")
print("\nDetailed results:")
print(final_results.to_string(index=False))

print("\nCreated:")
print("cms_suppression_by_medication.csv")
print("cms_suppression_summary.csv")