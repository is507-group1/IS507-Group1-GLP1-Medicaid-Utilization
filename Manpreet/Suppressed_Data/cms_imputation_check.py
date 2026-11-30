import pandas as pd

df = pd.read_csv("cms_glp1_imputed_2023_2025.csv")

print("Total rows:", len(df))
print("\nSuppression counts:")
print(df["Suppression Used"].value_counts(dropna=False))

print("\nImputed values for suppressed records:")
suppressed = df[df["Suppression Used"] == True]

print(suppressed[
    ["Prescriptions_5_5", "Prescriptions_1", "Prescriptions_10"]
].head(10))

print("\nCheck unsuppressed records:")
unsuppressed = df[df["Suppression Used"] == False]

print(unsuppressed[
    ["Number of Prescriptions",
     "Prescriptions_5_5",
     "Prescriptions_1",
     "Prescriptions_10"]
].head(10))

print("\nMissing values in imputation columns:")
print(df[
    ["Prescriptions_5_5", "Prescriptions_1", "Prescriptions_10"]
].isna().sum())