import pandas as pd
from pathlib import Path

# 1. Locate the three CMS files
DATA_FOLDER = Path(".")

FILES = {
    2023: DATA_FOLDER / "cms_2023.csv",
    2024: DATA_FOLDER / "cms_2024.csv",
    2025: DATA_FOLDER / "cms_2025.csv"
}

# 2. Columns expected
EXPECTED_COLUMNS = [
    "Utilization Type", "State", "NDC", "Labeler Code",
    "Product Code", "Package Size", "Year", "Quarter",
    "Suppression Used", "Product Name", "Units Reimbursed",
    "Number of Prescriptions", "Total Amount Reimbursed",
    "Medicaid Amount Reimbursed", "Non Medicaid Amount Reimbursed"
]

# 3. Medication names from our group's GLP-1 list
REGULAR_GLPS = [
    "BYETTA", "BYDUREON", "VICTOZA", "SAXENDA",
    "TRULICITY", "ADLYXIN", "OZEMPIC", "RYBELSUS",
    "WEGOVY", "MOUNJARO", "ZEPBOUND"
]

COMBINATION_MEDS = ["XULTOPHY", "SOLIQUA"]

# 4. Store results
quarter_results = []
state_results = []
type_results = []
medication_results = []
file_results = []

# 5. Process each year's file in chunks
for year, file_path in FILES.items():

    print(f"\nChecking {year}...")

    if not file_path.exists():
        print(f"FILE NOT FOUND: {file_path}")
        continue

    total_rows = 0
    actual_years = set()
    quarters = set()
    states = set()

    utilization_counts = {}
    suppression_counts = {"true": 0, "false": 0}

    regular_counts = {med: 0 for med in REGULAR_GLPS}
    combo_counts = {med: 0 for med in COMBINATION_MEDS}

    quarter_counts = {}

    # Read large files in smaller pieces
    for chunk in pd.read_csv(
        file_path,
        chunksize=250000,
        dtype={"NDC": "string"},
        low_memory=False
    ):

        total_rows += len(chunk)

        # Check years and quarters
        chunk["Year"] = chunk["Year"].astype(str)
        chunk["Quarter"] = chunk["Quarter"].astype(str)

        actual_years.update(chunk["Year"].dropna().unique())
        quarters.update(chunk["Quarter"].dropna().unique())
        states.update(chunk["State"].dropna().unique())

        # Count utilization types
        type_counts = chunk["Utilization Type"].value_counts()
        for utilization_type, count in type_counts.items():
            utilization_counts[utilization_type] = (
                utilization_counts.get(utilization_type, 0) + count
            )

        # Count suppression
        suppression = (
            chunk["Suppression Used"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

        for value in ["true", "false"]:
            suppression_counts[value] += (suppression == value).sum()

        # Count rows by quarter
        quarter_group = chunk.groupby(
            ["Year", "Quarter"]
        ).size()

        for key, count in quarter_group.items():
            quarter_counts[key] = quarter_counts.get(key, 0) + count

        # Identify GLP-1 medications
        product_names = (
            chunk["Product Name"]
            .fillna("")
            .astype(str)
            .str.upper()
        )

        for med in REGULAR_GLPS:
            regular_counts[med] += product_names.str.contains(
                med, regex=False
            ).sum()

        for med in COMBINATION_MEDS:
            combo_counts[med] += product_names.str.contains(
                med, regex=False
            ).sum()

    # Save file-level results
    file_results.append({
        "Expected Year": year,
        "Actual Years": ", ".join(sorted(actual_years)),
        "Total Rows": total_rows,
        "Number of States": len(states),
        "Quarters Found": ", ".join(sorted(quarters))
    })

    # Save quarterly results
    for (data_year, quarter), count in quarter_counts.items():
        quarter_results.append({
            "Year": data_year,
            "Quarter": quarter,
            "Rows": count
        })

    # Save state results
    for state in sorted(states):
        state_results.append({
            "Year": year,
            "State": state
        })

    # Save utilization type results
    for utilization_type, count in utilization_counts.items():
        type_results.append({
            "Year": year,
            "Utilization Type": utilization_type,
            "Rows": count
        })

    # Save medication results
    for med, count in regular_counts.items():
        medication_results.append({
            "Year": year,
            "Medication": med,
            "Category": "Regular GLP-1",
            "Rows": count
        })

    for med, count in combo_counts.items():
        medication_results.append({
            "Year": year,
            "Medication": med,
            "Category": "Combination",
            "Rows": count
        })

    print(f"Total rows: {total_rows}")
    print(f"States found: {len(states)}")
    print(f"Quarters found: {sorted(quarters)}")
    print(f"Utilization types: {utilization_counts}")
    print(f"Suppressed records: {suppression_counts['true']}")
    print(f"Unsuppressed records: {suppression_counts['false']}")

# 6. Export results
pd.DataFrame(file_results).to_csv(
    "cms_file_summary.csv", index=False
)

pd.DataFrame(quarter_results).to_csv(
    "cms_quarter_summary.csv", index=False
)

pd.DataFrame(state_results).to_csv(
    "cms_state_summary.csv", index=False
)

pd.DataFrame(type_results).to_csv(
    "cms_utilization_type_summary.csv", index=False
)

pd.DataFrame(medication_results).to_csv(
    "cms_medication_summary.csv", index=False
)

print("\nCHECK COMPLETE!")
print("Five summary CSV files have been created.")