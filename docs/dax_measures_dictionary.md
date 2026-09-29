# Power BI DAX Measures & Data Model Dictionary

This document details the core DAX measures, calculated columns, and data modeling logic utilized across the **Customer Churn Overview** and **Customer Risk Analysis** dashboards.

---

## 1. Core Key Performance Indicators (KPIs)

### Total Customers
Counts the total distinct active and historical customer profiles in the dataset.
```dax
Total Customers = COUNTROWS('01 Churn-Dataset')
```

### Churned Customers
Calculates the count of customers who have severed their subscription.
```dax
Churned Customers = 
CALCULATE(
    COUNTROWS('01 Churn-Dataset'),
    '01 Churn-Dataset'[Churn] = "Yes"
)
```

### Churn Rate %
The ratio of churned customers to the total customer base.
```dax
Churn Rate = 
DIVIDE(
    [Churned Customers],
    [Total Customers],
    0
)
```

### Yearly Charges (Annual Revenue at Risk)
Annualized revenue represented by churned accounts.
```dax
Yearly Charges = 
CALCULATE(
    SUM('01 Churn-Dataset'[MonthlyCharges]) * 12,
    '01 Churn-Dataset'[Churn] = "Yes"
)
```

### Total Monthly Charges Lost
Monthly recurring revenue (MRR) lost directly due to churn.
```dax
Monthly Charges Lost = 
CALCULATE(
    SUM('01 Churn-Dataset'[MonthlyCharges]),
    '01 Churn-Dataset'[Churn] = "Yes"
)
```

---

## 2. Operational & Support Measures

### Total Tech Support Tickets
Total technical support tickets logged by churned users.
```dax
Tech Tickets Churned = 
CALCULATE(
    SUM('01 Churn-Dataset'[numTechTickets]),
    '01 Churn-Dataset'[Churn] = "Yes"
)
```

### Total Admin Support Tickets
Administrative and billing tickets logged by churned accounts.
```dax
Admin Tickets Churned = 
CALCULATE(
    SUM('01 Churn-Dataset'[numAdminTickets]),
    '01 Churn-Dataset'[Churn] = "Yes"
)
```

---

## 3. Calculated Columns & Segmentation

### Tenure Cohort Grouping
Segments customer lifetime into annual operational cohorts.
```dax
Tenure Cohort = 
SWITCH(
    TRUE(),
    '01 Churn-Dataset'[tenure] < 12, "< 1 Year",
    '01 Churn-Dataset'[tenure] < 24, "< 2 Years",
    '01 Churn-Dataset'[tenure] < 36, "< 3 Years",
    '01 Churn-Dataset'[tenure] < 48, "< 4 Years",
    '01 Churn-Dataset'[tenure] < 60, "< 5 Years",
    "< 6+ Years"
)
```

### Risk Stratification Tier
Dynamic risk index categorizing accounts based on contract commitment, high monthly billing, and support friction.
```dax
Risk Tier = 
IF(
    '01 Churn-Dataset'[Contract] = "Month-to-month" && 
    '01 Churn-Dataset'[InternetService] = "Fiber optic" && 
    '01 Churn-Dataset'[tenure] <= 12,
    "High Risk",
    IF(
        '01 Churn-Dataset'[Contract] = "Month-to-month" || 
        '01 Churn-Dataset'[TechSupport] = "No",
        "Medium Risk",
        "Low Risk"
    )
)
```
