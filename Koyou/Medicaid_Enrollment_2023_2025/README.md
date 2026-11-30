# Medicaid Enrollment 2023–2025

Source: supplied CMS October 2026 release. Updated/final monthly records only, total Medicaid enrollment.

- `IS507_Medicaid_Enrollment_2023_2025.ipynb`: executed reproducible cleaning notebook.
- `medicaid_enrollment_2023_2025_quarterly_model_ready.csv`: 611 complete state-quarter denominators; merge on state, year, quarter. Same seven columns as original 2025 output.
- `medicaid_enrollment_2023_2025_quarterly.csv`: full 612-row panel with completeness flags.
- `medicaid_enrollment_2023_2025_monthly_selected.csv`: 1,836 monthly records, with raw values and quality flags.
- `medicaid_enrollment_2023_2025_quality_notes.csv`: source footnotes and invalid enrollment flags.
- `pi-dataset-october-2026-release.csv`: supplied source data.

RI December 2024 has source enrollment zero with a CMS system-limitations footnote; treated as missing. RI 2024 Q4 is excluded from model-ready data rather than imputed. All 2025 quarterly results match the original file. Run notebook with pandas in this folder.
