import pandas as pd

files = {
    2023: "cms_2023.csv",
    2024: "cms_2024.csv",
    2025: "cms_2025.csv"
}

quarter_states = {}

for year, filename in files.items():

    print(f"Checking {year}...")

    for chunk in pd.read_csv(
        filename,
        chunksize=250000,
        usecols=["State", "Year", "Quarter"]
    ):

        for _, row in chunk.iterrows():
            key = (int(row["Year"]), int(row["Quarter"]))

            if key not in quarter_states:
                quarter_states[key] = set()

            quarter_states[key].add(row["State"])

# Display results
for year in [2023, 2024, 2025]:
    for quarter in [1, 2, 3, 4]:

        states = quarter_states.get((year, quarter), set())

        print(
            f"{year} Q{quarter}: "
            f"{len(states)} jurisdictions"
        )

# Export results
results = []

for year in [2023, 2024, 2025]:
    for quarter in [1, 2, 3, 4]:

        states = quarter_states.get((year, quarter), set())

        results.append({
            "Year": year,
            "Quarter": quarter,
            "Number of Jurisdictions": len(states),
            "Jurisdictions": ", ".join(sorted(states))
        })

pd.DataFrame(results).to_csv(
    "cms_quarter_state_check.csv",
    index=False
)

print("\nSaved cms_quarter_state_check.csv")