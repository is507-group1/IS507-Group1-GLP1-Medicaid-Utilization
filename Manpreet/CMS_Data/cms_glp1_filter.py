import pandas as pd

FILES = {
    2023: "cms_2023.csv",
    2024: "cms_2024.csv",
    2025: "cms_2025.csv"
}

REGULAR_GLPS = [
    "BYETTA",
    "BYDUREON",
    "VICTOZA",
    "SAXENDA",
    "TRULICITY",
    "ADLYXIN",
    "OZEMPIC",
    "RYBELSUS",
    "WEGOVY",
    "MOUNJARO",
    "ZEPBOUND"
]

COMBINATION_MEDS = [
    "SOLIQUA",
    "XULTOPHY"
]

summary = []
output_files = []

for year, filename in FILES.items():

    print(f"\nProcessing {year}...")

    medication_counts = {}
    suppression_counts = {
        "Suppressed": 0,
        "Not Suppressed": 0
    }

    matched_chunks = []

    for chunk in pd.read_csv(
        filename,
        chunksize=250000,
        dtype={"NDC": "string"},
        low_memory=False
    ):

        # Standardize product names
        names = (
            chunk["Product Name"]
            .fillna("")
            .astype(str)
            .str.upper()
            .str.strip()
        )

        # Identify regular GLP-1 medications
        regular_mask = names.apply(
            lambda name: any(med in name for med in REGULAR_GLPS)
        )

        # Identify combination medications
        combo_mask = names.apply(
            lambda name: any(med in name for med in COMBINATION_MEDS)
        )

        # Keep the two categories separate
        regular = chunk[regular_mask].copy()
        combo = chunk[combo_mask].copy()

        regular["Medication Category"] = "Regular GLP-1"
        combo["Medication Category"] = "Combination"

        matched = pd.concat([regular, combo])

        if matched.empty:
            continue

        # Add medication name
        matched_names = (
            matched["Product Name"]
            .fillna("")
            .astype(str)
            .str.upper()
        )

        def identify_medication(name):
            for med in REGULAR_GLPS:
                if med in name:
                    return med

            for med in COMBINATION_MEDS:
                if med in name:
                    return med

            return "Unknown"

        matched["Medication"] = matched_names.apply(
            identify_medication
        )

        matched_chunks.append(matched)

        # Count records by medication
        counts = matched["Medication"].value_counts()

        for medication, count in counts.items():
            medication_counts[medication] = (
                medication_counts.get(medication, 0) + count
            )

        # Count suppression
        suppression = (
            matched["Suppression Used"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

        suppression_counts["Suppressed"] += (
            suppression == "true"
        ).sum()

        suppression_counts["Not Suppressed"] += (
            suppression == "false"
        ).sum()

    # Combine matched records for this year
    if matched_chunks:
        year_data = pd.concat(
            matched_chunks,
            ignore_index=True
        )
    else:
        year_data = pd.DataFrame()

    # Save each year's filtered data
    output_name = f"glp1_filtered_{year}.csv"

    year_data.to_csv(output_name, index=False)

    output_files.append(output_name)

    # Add medication counts to summary
    for medication in REGULAR_GLPS + COMBINATION_MEDS:

        summary.append({
            "Year": year,
            "Medication": medication,
            "Category": (
                "Regular GLP-1"
                if medication in REGULAR_GLPS
                else "Combination"
            ),
            "Records": medication_counts.get(medication, 0)
        })

    print(f"Total matched records: {len(year_data)}")
    print(f"Suppressed: {suppression_counts['Suppressed']}")
    print(f"Not suppressed: {suppression_counts['Not Suppressed']}")

    print("\nMedication counts:")
    for medication, count in medication_counts.items():
        print(f"{medication}: {count}")

    print("\n")

# Export summary
summary_df = pd.DataFrame(summary)

summary_df.to_csv(
    "cms_glp1_medication_summary.csv",
    index=False
)

print("FILTERING COMPLETE!")
print("Created:")
for filename in output_files:
    print(filename)

print("cms_glp1_medication_summary.csv")