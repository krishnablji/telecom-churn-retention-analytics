# Customer Churn: Business Retention Strategy

## Executive Summary

The dataset contains 7,043 customer records, of which 1,869 customers churned. The overall churn rate is 26.54%.

The statistical analysis tested the relationship between customer attributes and churn at a significance level of 0.01:
- **Chi-square tests** found statistically significant associations for Contract, InternetService, PaymentMethod, TechSupport, OnlineSecurity, PaperlessBilling, and SeniorCitizen. Gender was not statistically significant.
- **Two-sample Welch t-tests** found statistically significant differences between retained and churned customers for tenure, MonthlyCharges, TotalCharges, and numTechTickets. Administrative tickets (`numAdminTickets`) were not statistically significant.

These results identify associations and group differences, not proof that an attribute causes a customer to churn.

## 1. Key Findings

### 1. Contract

- The observed churn rate is 42.71% for month-to-month customers, 11.27% for one-year customers, and 2.83% for two-year customers (6.76% combined across long-term contracts).
- The Chi-square test found a statistically significant association between Contract and Churn (chi-square = 1184.60, p = 5.86e-258).
- Month-to-month customers have a **6.32x higher churn rate** compared to long-term contract customers (42.71% vs. 6.76%). This metric represents a **relative risk ratio**, not an odds ratio.

### 2. Internet Service

- Observed churn rates are 41.89% for Fiber optic, 18.96% for DSL, and 7.40% for customers with no internet service.
- InternetService is significantly associated with Churn (chi-square = 732.31, p = 9.57e-160).

### 3. Payment Method

- Electronic check customers have an observed churn rate of 45.29%.
- PaymentMethod is significantly associated with Churn (chi-square = 648.14, p = 3.68e-140).
- This supports investigating billing experience and offering convenient automatic-payment options. It does not prove that changing payment method will reduce churn.

### 4. Support and Security Services

- TechSupport is significantly associated with Churn (chi-square = 828.20, p = 1.44e-180).
- OnlineSecurity is significantly associated with Churn (chi-square = 850.00, p = 2.66e-185).
- The descriptive analysis also indicates higher churn among customers without these services. The association does not establish that adding a service will itself prevent churn.

### 5. Paperless Billing and Senior Citizen

- PaperlessBilling is significantly associated with Churn (chi-square = 258.28, p = 4.07e-58).
- SeniorCitizen is significantly associated with Churn (chi-square = 159.43, p = 1.51e-36).
- These results show associations. They do not, by themselves, explain the direction or practical size of the differences.

### 6. Gender

- Gender is not significantly associated with Churn in this test (chi-square = 0.48, p = 0.4866).
- Do not present gender as a statistically supported churn driver based on this analysis.

### 7. Tenure, Charges, and Support Tickets

- Two-sample Welch t-tests comparing retained and churned customers show statistically significant differences across four of the five continuous metrics (saved in `docs/ttest_results.csv`):
  - **Tenure (`tenure`):** Churned customers have significantly shorter tenure on average (**17.98 months** vs. **37.57 months**, t = 34.82, p = 1.20e-232).
  - **Monthly Charges (`MonthlyCharges`):** Churned customers pay significantly higher monthly charges (**$74.44** vs. **$61.27**, t = -18.41, p = 8.59e-73).
  - **Total Charges (`TotalCharges`):** Churned customers generate lower cumulative charges (**$1,531.80** vs. **$2,549.91**, t = 18.71, p = 5.90e-75), reflecting their shorter tenure.
  - **Technical Support Tickets (`numTechTickets`):** Churned customers average nearly 8x more technical support tickets (**1.16** vs. **0.15**, t = -22.08, p = 3.79e-97).
  - **Administrative Tickets (`numAdminTickets`):** There is no statistically significant difference between churned (**0.47**) and retained (**0.53**) customers (t = 1.70, p = 0.0890).

## 2. Actionable Retention Recommendations

These are practical actions suggested by the observed patterns. They are recommendations to test, not outcomes proven by the statistical tests.

1. **Contract Migration Incentive:** Test contract renewal offers or clear incentives for migrating month-to-month customers (6.32x relative risk) to longer-term plans. Monitor conversion, churn, and revenue.

2. **Fiber Optic & Technical Support Experience:** Investigate service reliability, installation quality, and recurring technical issues—particularly for Fiber optic customers and accounts logging multiple technical tickets (mean 1.16 among churned customers vs. 0.15 among retained).

3. **Automatic Payment Incentives:** Examine payment failures and billing friction among Electronic check users. Test optional automatic-payment incentives and compare results.

4. **Support and Security Bundling:** Evaluate whether customers understand the available Tech Support and Online Security services. Test targeted offers and measure subsequent churn.

5. **Early Customer Retention & Pricing Review:** Because churned customers leave much earlier (17.98 months average tenure) while paying higher monthly fees ($74.44/month), test enhanced onboarding and value-reinforcement outreach during the first 18 months.

## 3. Statistical Test Summary

### Chi-Square Tests (Categorical Features)

| Feature | Chi-square statistic | p-value | Significant at 0.01? |
|---|---:|---:|---|
| Contract | 1184.60 | 5.86e-258 | Yes |
| OnlineSecurity | 850.00 | 2.66e-185 | Yes |
| TechSupport | 828.20 | 1.44e-180 | Yes |
| InternetService | 732.31 | 9.57e-160 | Yes |
| PaymentMethod | 648.14 | 3.68e-140 | Yes |
| PaperlessBilling | 258.28 | 4.07e-58 | Yes |
| SeniorCitizen | 159.43 | 1.51e-36 | Yes |
| gender | 0.48 | 0.4866 | No |

### Two-Sample Welch T-Tests (Continuous Metrics)

| Metric | Retained Mean | Churned Mean | t-statistic | p-value | Significant at 0.01? |
|---|---:|---:|---:|---:|---|
| tenure | 37.57 | 17.98 | 34.82 | 1.20e-232 | Yes |
| numTechTickets | 0.15 | 1.16 | -22.08 | 3.79e-97 | Yes |
| TotalCharges | 2549.91 | 1531.80 | 18.71 | 5.90e-75 | Yes |
| MonthlyCharges | 61.27 | 74.44 | -18.41 | 8.59e-73 | Yes |
| numAdminTickets | 0.53 | 0.47 | 1.70 | 0.0890 | No |

## 4. Important Limitations

- A small p-value indicates evidence of an association or group difference; it does not measure the practical effect size or business importance of that relationship.
- Chi-square and t-test results alone do not establish causation or prove that a retention intervention will work.
- All statistical test outputs are exported to `docs/chi_square_results.csv` and `docs/ttest_results.csv` for reproducibility.
- The contract comparison calculates a relative risk ratio (6.32x), not an odds ratio.
- Financial impact estimates, such as ARR saved or expected churn reduction, should not be included unless supported by a documented calculation, forecast, or experiment.

## 5. Conclusion

Contract type, internet service, payment method, Tech Support, Online Security, Paperless Billing, Senior Citizen status, tenure, monthly/total charges, and technical support ticket volume are all statistically associated with customer churn in this dataset. Gender and administrative ticket volume are not statistically significant.

The strongest next step is to use these findings to prioritize targeted retention experiments—focusing on month-to-month customers, early-tenure onboarding, higher-tier monthly plans, and technical ticket resolution—and measure whether those interventions reduce churn and protect revenue.
