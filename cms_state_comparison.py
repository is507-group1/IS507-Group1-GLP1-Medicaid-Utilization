import pandas as pd

files = {
    2023: "cms_2023.csv",
    2024: "cms_2024.csv",
    2025: "cms_2025.csv"
}

states_by_year = {}

for year, filename in files.items():

    states = set()

    for chunk in pd.read_csv(
        filename,
        chunksize=250000,
        usecols=["State"]
    ):
        states.update(chunk["State"].dropna().unique())

    states_by_year[year] = states

# Compare the three years
common_states = (
    states_by_year[2023]
    & states_by_year[2024]
    & states_by_year[2025]
)

all_states = (
    states_by_year[2023]
    | states_by_year[2024]
    | states_by_year[2025]
)

print("States in 2023:", len(states_by_year[2023]))
print("States in 2024:", len(states_by_year[2024]))
print("States in 2025:", len(states_by_year[2025]))

print("\nCommon states across all three years:", len(common_states))
print(sorted(common_states))

for year in files:
    missing = all_states - states_by_year[year]
    print(f"\nMissing from {year}: {sorted(missing)}")

# Export comparison
comparison = pd.DataFrame({
    "State": sorted(all_states),
    "2023": [s in states_by_year[2023] for s in sorted(all_states)],
    "2024": [s in states_by_year[2024] for s in sorted(all_states)],
    "2025": [s in states_by_year[2025] for s in sorted(all_states)]
})

comparison.to_csv("cms_state_comparison.csv", index=False)

print("\nSaved cms_state_comparison.csv")