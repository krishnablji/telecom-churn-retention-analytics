"""
Statistical Hypothesis Testing & Churn Driver Analysis
Author: Data Analytics Portfolio
Purpose: Perform Chi-Square tests of independence, ANOVA/t-tests on continuous variables,
         and compute Odds Ratios to statistically validate root drivers of customer attrition.
"""

import os
import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency, ttest_ind

def run_statistical_tests():
    print("=" * 65)
    print("TELECOM CUSTOMER CHURN: STATISTICAL INFERENCE & DRIVER ANALYSIS")
    print("=" * 65)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, ".."))
    data_path = os.path.join(project_root, "data", "processed", "customer_churn_enriched.csv")

    if not os.path.exists(data_path):
        data_path = os.path.join(project_root, "02 Customer Churn-Dataset.xlsx")
        df = pd.read_excel(data_path)
    else:
        df = pd.read_csv(data_path)

    df["ChurnBinary"] = df["Churn"].apply(lambda x: 1 if str(x).strip().lower() == "yes" else 0)

    # 1. Chi-Square Test of Independence for Categorical Variables
    categorical_vars = [
        "Contract", 
        "InternetService", 
        "PaymentMethod", 
        "TechSupport", 
        "OnlineSecurity", 
        "PaperlessBilling", 
        "SeniorCitizen", 
        "gender"
    ]

    print("\n--- 1. Chi-Square Tests of Independence (Categorical Variables vs Churn) ---")
    print(f"{'Feature':<20} | {'Chi2 Stat':<10} | {'p-value':<12} | {'Significance (alpha=0.01)'}")
    print("-" * 65)

    chi_results = []
    for var in categorical_vars:
        if var in df.columns:
            contingency_table = pd.crosstab(df[var], df["ChurnBinary"])
            chi2, p_val, dof, _ = chi2_contingency(contingency_table)
            is_significant = "Significant (p < 0.01)" if p_val < 0.01 else "Not Significant"
            print(f"{var:<20} | {chi2:<10.2f} | {p_val:<12.2e} | {is_significant}")
            chi_results.append({
                "Feature": var,
                "Chi2_Statistic": round(chi2, 2),
                "p_value": p_val,
                "Significant": p_val < 0.01
            })

    # 2. Continuous Variables: T-Tests (Stayed vs Churned)
    print("\n--- 2. Two-Sample T-Tests (Continuous Metrics: Retained vs Churned) ---")
    continuous_vars = ["tenure", "MonthlyCharges", "numTechTickets", "numAdminTickets"]
    
    retained = df[df["ChurnBinary"] == 0]
    churned = df[df["ChurnBinary"] == 1]

    print(f"{'Metric':<18} | {'Retained Mean':<14} | {'Churned Mean':<14} | {'t-stat':<8} | {'p-value'}")
    print("-" * 65)

    for var in continuous_vars:
        if var in df.columns:
            # Drop NaN if any
            r_vals = retained[var].dropna()
            c_vals = churned[var].dropna()
            t_stat, p_val = ttest_ind(r_vals, c_vals, equal_var=False)
            print(f"{var:<18} | {r_vals.mean():<14.2f} | {c_vals.mean():<14.2f} | {t_stat:<8.2f} | {p_val:.2e}")

    # 3. Odds Ratio Analysis for Highest Risk Driver (Month-to-Month Contract)
    print("\n--- 3. Risk Ratio: Month-to-Month vs Long-Term Contracts ---")
    m2m = df[df["Contract"] == "Month-to-month"]
    long_term = df[df["Contract"] != "Month-to-month"]

    churn_m2m = m2m["ChurnBinary"].mean() * 100
    churn_long_term = long_term["ChurnBinary"].mean() * 100
    relative_risk = churn_m2m / churn_long_term

    print(f"Month-to-Month Churn Rate   : {churn_m2m:.2f}%")
    print(f"Long-Term Contract Churn Rate: {churn_long_term:.2f}%")
    print(f"Relative Risk Ratio         : {relative_risk:.2f}x higher attrition probability!")

    # 4. Save results to docs
    docs_dir = os.path.join(project_root, "docs")
    os.makedirs(docs_dir, exist_ok=True)
    summary_df = pd.DataFrame(chi_results)
    summary_df.to_csv(os.path.join(docs_dir, "statistical_test_results.csv"), index=False)
    print(f"\nSaved statistical test results to {os.path.join(docs_dir, 'statistical_test_results.csv')}")
    print("=" * 65)

if __name__ == "__main__":
    run_statistical_tests()
