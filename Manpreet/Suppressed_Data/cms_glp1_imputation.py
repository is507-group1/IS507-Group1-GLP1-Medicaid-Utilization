import pandas as pd

FILES = {
    2023: "glp1_filtered_2023.csv",
    2024: "glp1_filtered_2024.csv",
    2025: "glp1_filtered_2025.csv"
}

all_years = []

for year, filename in FILES.items():

    print(f"Processing {year}...")

    df = pd.read_csv(
        filename,
        dtype={"NDC": "string"},
        low_memory=False
    )

    # Keep only regular GLP-1 medications
    df = df[
        df["Medication Category"] == "Regular GLP-1"
    ].copy()

    # Convert original prescription counts to numeric
    df["Number of Prescriptions"] = pd.to_numeric(
        df["Number of Prescriptions"],
        errors="coerce"
    )

    # Identify suppressed records
    suppressed = (
        df["Suppression Used"]
        .astype(str)
        .str.lower()
        .str.strip()
        .eq("true")
    )

    # Preserve original prescription counts
    df["Original Prescriptions"] = (
        df["Number of Prescriptions"]
    )

    # Main analysis: midpoint imputation
    df["Prescriptions_5_5"] = (
        df["Number of Prescriptions"].copy()
    )
    df.loc[suppressed, "Prescriptions_5_5"] = 5.5

    # Sensitivity analysis: lower bound
    df["Prescriptions_1"] = (
        df["Number of Prescriptions"].copy()
    )
    df.loc[suppressed, "Prescriptions_1"] = 1

    # Sensitivity analysis: upper bound
    df["Prescriptions_10"] = (
        df["Number of Prescriptions"].copy()
    )
    df.loc[suppressed, "Prescriptions_10"] = 10

    # Add year
    df["Analysis Year"] = year

    all_years.append(df)

    print(f"Total regular GLP-1 records: {len(df)}")
    print(f"Suppressed records: {suppressed.sum()}")
    print(f"Unsuppressed records: {(~suppressed).sum()}")

# Combine years while retaining individual records
combined = pd.concat(all_years, ignore_index=True)

combined.to_csv(
    "cms_glp1_imputed_2023_2025.csv",
    index=False
)

print("\nIMPUTATION COMPLETE!")
print("Saved cms_glp1_imputed_2023_2025.csv")

# Validate imputation results
print("\n--- VALIDATION ---")

print("Total records:", len(combined))

suppressed_all = (
    combined["Suppression Used"]
    .astype(str)
    .str.lower()
    .str.strip()
    .eq("true")
)

print("Midpoint correct:",
      (combined.loc[suppressed_all, "Prescriptions_5_5"] == 5.5).all())

print("Lower bound correct:",
      (combined.loc[suppressed_all, "Prescriptions_1"] == 1).all())

print("Upper bound correct:",
      (combined.loc[suppressed_all, "Prescriptions_10"] == 10).all())

print("Original unsuppressed counts preserved:",
      (combined.loc[~suppressed_all, "Prescriptions_5_5"] ==
       combined.loc[~suppressed_all, "Original Prescriptions"]).all())