# Power BI DAX Measures & Data Model Dictionary

This document details the core DAX measures, calculated columns, and data modeling logic utilized across the **Customer Churn Overview** and **Customer Risk Analysis** dashboards.

---

## Core Key Performance Indicator (KPI)

### Churn Rate %
The ratio of churned customers to the total customer base.
```dax
% Churn Rate =
DIVIDE(
    CALCULATE(COUNT(Churn[Churn]),Churn[Churn]="Yes"),
    COUNT(Churn[Churn]),02
)
```
## Metrics calculation DAX formulae: 
### Device Protection
Annualized revenue represented by churned accounts.
```dax
% Device Protection =
DIVIDE(
    CALCULATE(
        COUNT(Churn[DeviceProtection]),
        Churn[DeviceProtection]="Yes",
        Churn[Churn]="Yes"
    ),
    CALCULATE(
        COUNT(Churn[DeviceProtection]),
        Churn[Churn]="Yes"
    ),
    0
)
```

### % No-Multiple Lines
Percentage of churned customers who do not have multiple lines, excluding customers without phone service.

```dax
% No-Multiple Lines =
DIVIDE(
    CALCULATE(
        COUNT(Churn[MultipleLines]),
        Churn[MultipleLines] = "No",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[MultipleLines]),
        Churn[Churn] = "Yes",
        Churn[MultipleLines] <> "No Phone Service"
    ),
    0
)
```
### % of Dependents
Percentage of churned customers who have dependents.

```dax
% of Dependents =
DIVIDE(
    CALCULATE(
        COUNT(Churn[Dependents]),
        Churn[Dependents] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[Dependents]),
        Churn[Churn] = "Yes"
    ),
    0
)

```
### % of Partner
Percentage of churned customers who have a partner.

```dax
% of Partner =
DIVIDE(
    CALCULATE(
        COUNT(Churn[Partner]),
        Churn[Partner] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[Partner]),
        Churn[Churn] = "Yes"
    ),
    0
)

```
### % Online Backup
Percentage of churned customers who have online backup service.

```dax
% Online Backup =
DIVIDE(
    CALCULATE(
        COUNT(Churn[OnlineBackup]),
        Churn[OnlineBackup] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[OnlineBackup]),
        Churn[Churn] = "Yes"
    ),
    0
)
```
### % Online Sec
Percentage of churned customers who have online security service.

```dax
% Online Sec =
DIVIDE(
    CALCULATE(
        COUNT(Churn[OnlineSecurity]),
        Churn[OnlineSecurity] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[OnlineSecurity]),
        Churn[Churn] = "Yes"
    ),
    0
)

```
### % Phone Service
Percentage of churned customers who have phone service.

```dax
% Phone Service =
DIVIDE(
    CALCULATE(
        COUNT(Churn[PhoneService]),
        Churn[PhoneService] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[PhoneService]),
        Churn[Churn] = "Yes"
    ),
    0
)

```
### % Streaming Movies
Percentage of churned customers who have streaming movies service.

```dax
% Streaming Movies =
DIVIDE(
    CALCULATE(
        COUNT(Churn[StreamingMovies]),
        Churn[StreamingMovies] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[StreamingMovies]),
        Churn[Churn] = "Yes"
    ),
    0
)

```
### % Streaming TV
Percentage of churned customers who have streaming TV service.

```dax
% Streaming TV =
DIVIDE(
    CALCULATE(
        COUNT(Churn[StreamingTV]),
        Churn[StreamingTV] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[StreamingTV]),
        Churn[Churn] = "Yes"
    ),
    0
)

```
### % Tech Support
Percentage of churned customers who have tech support service.

```dax
% Tech Support =
DIVIDE(
    CALCULATE(
        COUNT(Churn[TechSupport]),
        Churn[TechSupport] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[TechSupport]),
        Churn[Churn] = "Yes"
    ),
    0
)

```
### % Yes-Multiple Lines
Percentage of churned customers who have multiple lines, excluding customers without phone service.

```dax
% Yes-Multiple Lines =
DIVIDE(
    CALCULATE(
        COUNT(Churn[MultipleLines]),
        Churn[MultipleLines] = "Yes",
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[MultipleLines]),
        Churn[Churn] = "Yes",
        Churn[MultipleLines] <> "No Phone Service"
    ),
    0
)

```
### Senior Citizen
Percentage of churned customers who are senior citizens.

```dax
Senior Citizen =
DIVIDE(
    CALCULATE(
        COUNT(Churn[SeniorCitizen]),
        Churn[SeniorCitizen] = 1,
        Churn[Churn] = "Yes"
    ),
    CALCULATE(
        COUNT(Churn[SeniorCitizen]),
        Churn[Churn] = "Yes"
    ),
    0
)
---





NEEEWW FORMULAEE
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
