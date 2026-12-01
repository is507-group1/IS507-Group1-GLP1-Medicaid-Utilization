# Raw Datasets

The original raw datasets are not included in this repository due to their large file sizes. All datasets are publicly available from the official sources listed below.

## 1. Data Sources

### CMS State Drug Utilization Data (SDUD)

Download the CSV files for 2023, 2024, and 2025.

- [SDUD 2023](https://data.medicaid.gov/dataset/d890d3a9-6b00-43fd-8b31-fcba4c8e2909)
- [SDUD 2024](https://data.medicaid.gov/dataset/61729e5a-7aa8-448c-8903-ba3e0cd0ea3c)
- [SDUD 2025](https://data.medicaid.gov/dataset/158a1baa-5506-400a-8ec3-97756f0b0536)

Data version used: July 2026 update.

### CMS Medicaid Enrollment Data

- [Medicaid and CHIP Enrollment Data](https://data.medicaid.gov/dataset/6165f45b-ca93-5bb5-9d06-db29c692a360)

Data version used: September 2026 release.

### CDC Behavioral Risk Factor Surveillance System (BRFSS)

- [BRFSS Annual Survey Data](https://www.cdc.gov/brfss/annual_data/annual_data.htm)

Download the SAS Transport (XPT) files for 2023, 2024, and 2025, and extract the downloaded archives.

### Medication Selection Reference

- [FDA GLP-1 Product List (2024, Table 1)](https://www.fda.gov/media/175358/download)

## 2. Required Directory Structure

After downloading and extracting the datasets, organize the files as follows. File names must match the paths specified in the data processing notebook.

```text
Raw_Dataset/
├── BRFSS/
│   ├── LLCP2023.XPT
│   ├── LLCP2024.XPT
│   └── LLCP2025.XPT_
├── SDUD/
│   ├── sdud2023_updatedJuly2026.csv
│   ├── sdud2024_updatedJuly2026.csv
│   └── sdud2025_updatedjuly2026.csv
├── pi-dataset-september-2026-release.csv
└── README.md
```

## 3. Reproducibility

To reproduce the complete analytical workflow:

1. Download the raw datasets from the official sources.
2. Organize the files according to the directory structure above.
3. Run `01_Data_Processing.ipynb` from the `Final_Project` directory.
4. Run `02_Model_Analysis.ipynb` to reproduce the model evaluation results.

The original data release versions should be used whenever possible, as subsequent updates may affect the analytical results.

Alternatively, users can skip the raw data preparation stage and run `02_Model_Analysis.ipynb` directly using the datasets provided in [Processed_Dataset](../Processed_Dataset).
