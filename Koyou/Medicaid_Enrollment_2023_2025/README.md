# Medicaid Enrollment (2023–2025)

## 1. Purpose

This dataset provides the denominator for calculating quarterly GLP-1 prescription rates per 1,000 Medicaid enrollees for the IS 507 Final Project.

## 2. Data Source

CMS Medicaid and CHIP Enrollment Data — October 2026 release.

The analysis uses updated/final monthly records and total Medicaid enrollment, excluding CHIP enrollment.

## 3. Data Processing

- Selected monthly Medicaid enrollment records from January 2023 through December 2025.
- Aggregated monthly enrollment into quarterly average enrollment by state.
- Applied data quality and completeness checks.
- Identified invalid enrollment values and documented relevant CMS source footnotes.
- Retained complete state-quarter observations for downstream data integration.

## 4. Output Files

| File | Description |
|---|---|
| `IS507_Medicaid_Enrollment_2023_2025.ipynb` | Executed, reproducible data cleaning and processing notebook. |
| `medicaid_enrollment_2023_2025_quarterly_model_ready.csv` | 611 complete state-quarter denominators, retaining the same seven columns as the original 2025 output. |
| `medicaid_enrollment_2023_2025_quarterly.csv` | Full 612-row panel with completeness flags. |
| `medicaid_enrollment_2023_2025_monthly_selected.csv` | 1,836 monthly records with raw values and quality flags. |
| `medicaid_enrollment_2023_2025_quality_notes.csv` | Source footnotes and invalid enrollment flags. |
| `pi-dataset-october-2026-release.csv` | Original supplied CMS source dataset. |

## 5. Data Quality and Validation

Rhode Island's December 2024 enrollment was reported as zero with a CMS system-limitations footnote. This value was treated as missing rather than a valid enrollment count.

Consequently, Rhode Island's 2024 Q4 observation was excluded from the model-ready dataset rather than imputed.

All 2025 quarterly enrollment results match the original 2025 output.

## 6. Data Integration

Use `medicaid_enrollment_2023_2025_quarterly_model_ready.csv` for downstream integration.

Merge on:

- State
- Year
- Quarter

The quarterly average Medicaid enrollment serves as the denominator in the following calculation:

**GLP-1 Prescription Rate = (Quarterly GLP-1 Prescription Count / Average Monthly Medicaid Enrollment) × 1,000**

GLP-1 product selection and prescription count filtering are handled separately in the SDUD processing workflow. Changes to the selected GLP-1 products do not affect the Medicaid enrollment denominators.

The final integrated analytical sample may be smaller depending on data availability and study eligibility requirements.

## 7. Reproducibility

Run `IS507_Medicaid_Enrollment_2023_2025.ipynb` with pandas installed and the original source CSV located in the same folder.
