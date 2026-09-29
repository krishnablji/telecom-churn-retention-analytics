# 📊 Telecom Customer Churn & Retention Risk Intelligence Suite

[![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Python](https://img.shields.io/badge/Python_3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

> *"The goal is to turn data into information, and information into insight."*

An enterprise end-to-end data analytics project combining an **automated Python ETL pipeline**, **statistical hypothesis testing**, and **interactive executive Power BI dashboards** to identify churn root causes, quantify revenue at risk, and deliver proactive customer retention strategies.

---

## 📌 Executive Dashboard Suite

### 1. Customer Churn Intelligence Dashboard
Provides a holistic overview of customer attrition, service subscriptions, contract distributions, and financial impact.

![Customer Churn Dashboard](assets/images/customer_churn_dashboard.png)

### 2. Customer Risk Analysis Dashboard
Enables proactive drill-downs across tenure brackets, service tiers, payment methods, and support ticket correlations.

![Customer Risk Analysis](assets/images/customer_risk_analysis.png)

### 3. Key Findings & Insights
Strategic analytical conclusions distilled for executive leadership and customer success teams.

![Key Insights](assets/images/key_insights.png)

---

## 🎯 Business Problem & Core Objectives

Telecommunications providers face steep customer acquisition costs (CAC). Identifying at-risk subscribers early and diagnosing systemic drivers of cancellation is crucial for long-term customer lifetime value (LTV).

* **Diagnose Attrition Drivers:** Pinpoint why 1,869 customers out of 7,043 churned (26.54% overall rate).
* **Quantify Revenue Exposure:** Measure monthly and annualized financial leakage ($139K monthly / $1.67M annualized).
* **Automate Analytics Workflows:** Implement a repeatable Python ETL pipeline to validate, enrich, and calculate retention metrics.
* **Empower Stakeholders:** Deliver interactive Power BI dashboards equipped with custom DAX measures for scenario planning.

---

## 🏗️ Architecture & Workflow

```mermaid
flowchart LR
    A[Raw Data\nExcel / CRM Records] --> B[Automated Python ETL\nData Cleaning & Feature Engineering]
    B --> C[Statistical Engine\nChi-Square & T-Test Driver Analysis]
    B --> D[Enriched Analytics Models\nStar-Schema Datasets]
    D --> E[Power BI Desktop\nDAX Measures & Interactive Dashboards]
    E --> F[Executive Strategy\nActionable Retention Programs]
```

---

## 📈 Key Findings & Statistical Validation

| Driver Category | Observation | Statistical Significance | Business Impact |
| :--- | :--- | :--- | :--- |
| **Contract Type** | Month-to-month contracts have a **42.71% churn rate** (vs. 11.27% for 1-yr and 2.83% for 2-yr). | $\chi^2 = 1184.60$, $p < 10^{-200}$ | Month-to-month subscribers represent **88.55% of all churned accounts**. |
| **Internet Service** | Fiber Optic users churn at **41.89%** vs DSL at **18.96%**. | $\chi^2 = 732.31$, $p < 10^{-150}$ | Fiber optic generates higher ARPU but suffers early technical friction. |
| **Technical Support** | Churned customers averaged **1.16 tech tickets** vs 0.15 for retained. | $t = -22.08$, $p < 10^{-90}$ | Unresolved technical complaints directly precede account cancellation. |
| **Tenure Duration** | **55.48% of total churn** occurs within the first 12 months. | $t = 34.82$, $p < 10^{-200}$ | Retention probability stabilizes significantly after month 24. |
| **Payment Method** | Electronic check payers churn at **45.29%** (vs <16% for credit/bank auto-pay). | $\chi^2 = 648.14$, $p < 10^{-130}$ | Friction in manual billing increases voluntary exit behavior. |

---

## 📊 Power BI DAX Measures

The dashboards utilize production-ready DAX measures for dynamic slice-and-dice capability:

```dax
-- Total Customers
Total Customers = COUNTROWS('01 Churn-Dataset')

-- Churned Customer Count
Churned Customers = 
CALCULATE(
    COUNTROWS('01 Churn-Dataset'),
    '01 Churn-Dataset'[Churn] = "Yes"
)

-- Overall Churn Rate
Churn Rate = 
DIVIDE([Churned Customers], [Total Customers], 0)

-- Annual Revenue at Risk
Yearly Charges = 
CALCULATE(
    SUM('01 Churn-Dataset'[MonthlyCharges]) * 12,
    '01 Churn-Dataset'[Churn] = "Yes"
)

-- Monthly Recurring Revenue (MRR) Lost
Monthly Charges Lost = 
CALCULATE(
    SUM('01 Churn-Dataset'[MonthlyCharges]),
    '01 Churn-Dataset'[Churn] = "Yes"
)
```

*(See [docs/dax_measures_dictionary.md](docs/dax_measures_dictionary.md) for complete formula listings).*

---

## 💡 Strategic Retention Initiatives

1. **Annual Contract Incentive Program:**
   * Transition month-to-month subscribers to 1-year plans with a 10% monthly discount or complimentary streaming credit.
   * *Projected Impact:* A 15% shift preserves over **$250,000 in Annual Recurring Revenue (ARR)**.
2. **First 90-Day VIP Tech Onboarding:**
   * Proactive outreach and dedicated technical setup for all new Fiber Optic customers.
   * Automate CRM alerts whenever an account logs $\ge 2$ tech tickets in 60 days.
3. **Security & Backup Bundling:**
   * Package Online Security and Device Protection into primary broadband plans to increase stickiness.
4. **Auto-Pay Migration Campaign:**
   * Offer a one-time $10 credit to migrate electronic check users to ACH or credit card auto-renewal.

---

## 📂 Repository Structure

```
telecom-churn-retention-analytics/
├── assets/
│   └── images/                              # High-resolution dashboard screenshots
│       ├── customer_churn_dashboard.png
│       ├── customer_risk_analysis.png
│       └── key_insights.png
├── data/
│   ├── raw/                                 # Raw dataset
│   │   └── customer_churn_dataset.xlsx
│   └── processed/                           # Automated ETL exports & enriched data
│       ├── customer_churn_enriched.csv
│       ├── churn_by_contract.csv
│       ├── churn_by_service.csv
│       └── churn_by_tenure.csv
├── dashboards/                              # Power BI Project Files
│   ├── Customer Churn Dashboard.pbix
│   └── Customer Risk Analysis Dashboard.pbix
├── docs/                                    # Technical & executive documentation
│   ├── dax_measures_dictionary.md
│   ├── business_retention_strategy.md
│   └── statistical_test_results.csv
├── scripts/                                 # Automated Python pipeline
│   ├── etl_pipeline.py
│   ├── statistical_analysis.py
│   └── requirements.txt
├── 02 Customer Churn-Dataset.xlsx           # Root data file for seamless PBIX connection
├── Customer Churn Dashboard.pbix            # Root dashboard for double-click opening
├── Customer Risk Analysis Dashboard.pbix    # Root risk analysis dashboard
├── LICENSE                                  # MIT License
└── README.md                                # Executive documentation
```

---

## 🚀 Getting Started

### 1. Open the Interactive Power BI Dashboards
1. Download or clone this repository:
   ```bash
   git clone https://github.com/krishnablji/telecom-churn-retention-analytics.git
   ```
2. Ensure you have **Power BI Desktop** installed.
3. Open `Customer Churn Dashboard.pbix` or `Customer Risk Analysis Dashboard.pbix`.
4. If prompted to refresh data, the `.pbix` file automatically references `02 Customer Churn-Dataset.xlsx` in the same directory.

### 2. Run the Automated Python Pipeline
```bash
# Navigate to scripts directory
cd scripts

# Install dependencies
pip install -r requirements.txt

# Run the automated ETL pipeline
python etl_pipeline.py

# Run statistical hypothesis tests
python statistical_analysis.py
```

---

## 👤 Author & Contact
* **Portfolio:** [GitHub Profile](https://github.com/krishnablji)
* **Specialization:** Visual Analytics, Data Engineering Workflows & Predictive Business Insights
