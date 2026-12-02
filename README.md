# Medicaid GLP-1 Utilization Across U.S. States

**University of Illinois Urbana-Champaign**

**IS 507: Data, Statistical Models, and Information | Fall 2026 | Group 1**

## Overview

This repository documents our semester-long research project examining Medicaid GLP-1 utilization patterns across U.S. states using prescription, enrollment, and disease prevalence data from 2023 to 2025.

The project evolved from an initial regression-based investigation of utilization and health needs into a temporal classification analysis of relative utilization gap improvement.

This repository includes our midterm report, final analytical pipeline, processed datasets, experimental results, visualizations, and individual research contributions.

## Project Navigation

| Project | Description |
|---|---|
| **[Final Project](./Final_Project/)** | Final research design, data processing, machine learning models, robustness analysis, and results |
| **[Midterm Project](./Midterm_Report/)** | Initial research question, exploratory data analysis, and midterm report |
| **[Research Archive](./Research_Archive/)** | Individual contributions, preliminary experiments, and exploratory analyses |

## Research Evolution

### Phase 1. Midterm Project

**GLP-1 Utilization & Health Needs Across U.S. States**

**Research Question:** Are U.S. states with Medicaid GLP-1 prescription rates below the levels predicted by their obesity and diabetes prevalence catching up during 2025?

The midterm project focused on exploratory data analysis, disease-based utilization estimates, and the development of an initial regression-based analytical framework.

### Phase 2. Final Project

**Predicting Changes in Medicaid GLP-1 Utilization Gaps Across U.S. States: A Temporal Analysis, 2023–2025**

**Research Question:** Can historical utilization patterns predict whether states with relatively low Medicaid GLP-1 prescription rates narrow their utilization gaps, and does state-level disease prevalence provide additional predictive value?

The initial regression model failed to outperform a simple baseline, motivating a revised research design based on median-based utilization gaps, binary classification, and historical utilization patterns.

The final project incorporates machine learning, forward-chaining cross-validation, model diagnostics, feature reduction, and robustness analysis.

## Data Sources

| Dataset | Source | Description |
|---|---|---|
| [State Drug Utilization Data (SDUD)](https://data.medicaid.gov/dataset/158a1baa-5506-400a-8ec3-97756f0b0536) | CMS | Quarterly Medicaid GLP-1 prescription counts |
| [Medicaid Enrollment](https://data.medicaid.gov/dataset/6165f45b-ca93-5bb5-9d06-db29c692a360) | CMS | Monthly Medicaid enrollment |
| BRFSS ([2023](https://www.cdc.gov/brfss/annual_data/annual_2023.html), [2024](https://www.cdc.gov/brfss/annual_data/annual_2024.html), [2025](https://www.cdc.gov/brfss/annual_data/annual_2025.html)) | CDC | Survey-weighted obesity and diabetes prevalence |

## Key Findings

- Disease prevalence alone showed limited predictive performance.
- Historical utilization patterns provided more useful predictive information about relative gap improvement.
- Previous gap change emerged as the most important predictor in exploratory model diagnostics.
- A reduced Gradient Boosting model achieved promising overall performance using three historical predictors.
- Temporal instability and statistical uncertainty limit the model's readiness for practical deployment.

These findings describe relative prescription utilization rather than unmet medical needs, healthcare access, or clinical outcomes.

For detailed methods, results, visualizations, and reproducibility instructions, see the **[Final Project](./Final_Project/)**.

## Repository Structure

```
IS507-Group1-GLP1-Medicaid-Utilization/
├── Final_Project/
├── Midterm_Report/
├── Research_Archive/
└── README.md
```

## Team Members

- Wonyoung Kim
- Manpreet Dhillon
- Koyou Wu (Cindy)

This project represents a collaborative effort involving data acquisition, preprocessing, exploratory data analysis, research design, statistical modeling, model evaluation, visualization, and report development.

Individual research contributions and preliminary experiments are documented in the [Research Archive](./Research_Archive/).

## Academic Context

This project was conducted as part of IS 507: Data, Statistical Models, and Information at the University of Illinois Urbana-Champaign during Fall 2026.

The research is intended for academic exploration and hypothesis generation rather than clinical or operational decision-making.
