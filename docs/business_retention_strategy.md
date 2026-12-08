# Customer Churn: Business Retention Strategy

## Executive Summary

The dataset contains 7,043 customer records, of which 1,869 customers churned. The overall churn rate is 26.54%.

The statistical analysis tested the relationship between customer attributes and churn. At a significance level of 0.01, the Chi-square tests found statistically significant associations for Contract, InternetService, PaymentMethod, TechSupport, OnlineSecurity, PaperlessBilling, and SeniorCitizen. Gender was not statistically significant.

These results identify associations, not proof that an attribute causes a customer to churn.

## 1. Key Findings

### 1. Contract

- The observed churn rate is 42.71% for month-to-month customers, 11.27% for one-year customers, and 2.83% for two-year customers.
- The Chi-square test found a statistically significant association between Contract and Churn (chi-square = 1184.6, p = 5.86e-258).
- The analysis script calculates the ratio of the month-to-month churn rate to the long-term-contract churn rate. This is a **relative risk ratio**, not an odds ratio.

### 2. Internet Service

- Observed churn rates are 41.89% for Fiber optic, 18.96% for DSL, and 7.40% for customers with no internet service.
- InternetService is significantly associated with Churn (chi-square = 732.31, p = 9.57e-160).

### 3. Payment Method

- Electronic check customers have an observed churn rate of 45.29%.
- PaymentMethod is significantly associated with Churn (chi-square = 648.14, p = 3.68e-140).
- This supports investigating billing experience and offering convenient automatic-payment options. It does not prove that changing payment method will reduce churn.

### 4. Support and Security Services

- TechSupport is significantly associated with Churn (chi-square = 828.2, p = 1.44e-180).
- OnlineSecurity is significantly associated with Churn (chi-square = 850.0, p = 2.66e-185).
- The descriptive analysis also indicates higher churn among customers without these services. The association does not establish that adding a service will itself prevent churn.

### 5. Paperless Billing and Senior Citizen

- PaperlessBilling is significantly associated with Churn (chi-square = 258.28, p = 4.07e-58).
- SeniorCitizen is significantly associated with Churn (chi-square = 159.43, p = 1.51e-36).
- These results show associations. They do not, by themselves, explain the direction or practical size of the differences.

### 6. Gender

- Gender is not significantly associated with Churn in this test (chi-square = 0.48, p = 0.4866).
- Do not present gender as a statistically supported churn driver based on this analysis.

### 7. Tenure and Support Tickets

- The Python script also performs two-sample Welch t-tests comparing retained and churned customers for tenure, MonthlyCharges, numTechTickets, and numAdminTickets.
- The CSV contains only the Chi-square results; it does not contain the t-test means, statistics, or p-values.
- Numerical claims about these t-tests should only be included after checking the script's console output or saving the t-test results separately.

## 2. Actionable Retention Recommendations

These are practical actions suggested by the observed patterns. They are recommendations to test, not outcomes proven by the statistical tests.

1. **Contract Migration Incentive:** Test contract renewal offers or clear incentives for migrating month-to-month customers to longer-term plans. Monitor conversion, churn, and revenue.

2. **Fiber Optic Customer Experience:** Investigate installation, service reliability, complaints, and support contacts. Identify specific problems affecting customer satisfaction.

3. **Automatic Payment Incentives:** Examine payment failures and billing friction. Test optional automatic-payment incentives and compare results.

4. **Support and Security Bundling:** Evaluate whether customers understand the available Tech Support and Online Security services. Test targeted offers and measure subsequent churn.

5. **Early Customer Retention:** Use tenure cohort analysis and t-test results to identify whether early-tenure customers need additional onboarding and support.

## 3. Statistical Test Summary

| Feature | Chi-square statistic | p-value | Significant at 0.01? |
|---|---:|---:|---|
| Contract | 1184.60 | 5.86e-258 | Yes |
| InternetService | 732.31 | 9.57e-160 | Yes |
| PaymentMethod | 648.14 | 3.68e-140 | Yes |
| TechSupport | 828.20 | 1.44e-180 | Yes |
| OnlineSecurity | 850.00 | 2.66e-185 | Yes |
| PaperlessBilling | 258.28 | 4.07e-58 | Yes |
| SeniorCitizen | 159.43 | 1.51e-36 | Yes |
| gender | 0.48 | 0.4866 | No |

## 4. Important Limitations

- A small p-value indicates evidence of an association; it does not measure the size or business importance of that association.
- Chi-square results alone do not establish causation or prove that a retention action will work.
- The CSV currently records categorical Chi-square results only. The script's t-test results are printed but are not saved in that CSV.
- The contract comparison calculates a relative risk ratio, not an odds ratio.
- Financial impact estimates, such as ARR saved or expected churn reduction, should not be included unless supported by a documented calculation, forecast, or experiment.

## 5. Conclusion

Contract type, internet service, payment method, Tech Support, Online Security, Paperless Billing, and Senior Citizen status are statistically associated with customer churn in this dataset. Gender is not statistically significant.

The strongest next step is to use these findings to prioritize retention experiments, then measure whether those interventions actually reduce churn and protect revenue.
