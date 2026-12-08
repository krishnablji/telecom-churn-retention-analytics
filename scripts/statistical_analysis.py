"""
Statistical Hypothesis Testing & Churn Driver Analysis
Purpose: Run Chi-Square tests on categorical features and Welch's t-tests on
         numeric features, then export both results to docs/ for reporting.
"""

import os
import pandas as pd
from scipy.stats import chi2_contingency, ttest_ind


def run_statistical_tests():
    print("=" * 65)
    print("TELECOM CUSTOMER CHURN: STATISTICAL ANALYSIS")
    print("=" * 65)

    # 1. Load dataset matching your current folder tree
    project_root = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(project_root, "data", "processed", "customer_churn_enriched.csv")
    xlsx_path = os.path.join(project_root, "02 Customer Churn-Dataset (1).xlsx")

    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
    else:
        df = pd.read_excel(xlsx_path)

    if "ChurnBinary" not in df.columns:
        df["ChurnBinary"] = (df["Churn"].astype(str).str.strip().str.lower() == "yes").astype(int)

    alpha = 0.01

    # 2. Chi-Square Tests (Categorical Features vs Churn)
    categorical_vars = [
        "Contract",
        "InternetService",
        "PaymentMethod",
        "TechSupport",
        "OnlineSecurity",
        "PaperlessBilling",
        "SeniorCitizen",
        "gender",
    ]

    print("\n--- 1. Chi-Square Tests (Categorical Features) ---")
    print(f"{'Feature':<20} | {'Chi2 Stat':<10} | {'p-value':<12} | {'Significant (p < 0.01)'}")
    print("-" * 65)

    chi_results = []
    for var in categorical_vars:
        if var in df.columns:
            table = pd.crosstab(df[var], df["ChurnBinary"])
            chi2, p_val, _, _ = chi2_contingency(table)
            sig = p_val < alpha
            print(f"{var:<20} | {chi2:<10.2f} | {p_val:<12.2e} | {sig}")
            chi_results.append({
                "Feature": var,
                "Chi2_Statistic": round(chi2, 2),
                "p_value": p_val,
                "Significant": sig,
            })

    # 3. Welch's Two-Sample T-Tests (Numeric Features: Retained vs Churned)
    continuous_vars = [
        "tenure",
        "MonthlyCharges",
        "TotalCharges",
        "numTechTickets",
        "numAdminTickets",
    ]

    retained = df[df["ChurnBinary"] == 0]
    churned = df[df["ChurnBinary"] == 1]

    print("\n--- 2. Two-Sample T-Tests (Numeric Features) ---")
    print(f"{'Metric':<18} | {'Retained Mean':<13} | {'Churned Mean':<12} | {'t-stat':<8} | {'p-value':<10} | {'Significant'}")
    print("-" * 80)

    ttest_results = []
    for var in continuous_vars:
        if var in df.columns:
            r_vals = pd.to_numeric(retained[var], errors="coerce").dropna()
            c_vals = pd.to_numeric(churned[var], errors="coerce").dropna()
            t_stat, p_val = ttest_ind(r_vals, c_vals, equal_var=False)
            sig = p_val < alpha
            print(f"{var:<18} | {r_vals.mean():<13.2f} | {c_vals.mean():<12.2f} | {t_stat:<8.2f} | {p_val:<10.2e} | {sig}")
            ttest_results.append({
                "Metric": var,
                "Retained_Mean": round(r_vals.mean(), 2),
                "Churned_Mean": round(c_vals.mean(), 2),
                "t_Statistic": round(t_stat, 2),
                "p_value": p_val,
                "Significant": sig,
            })

    # 4. Relative Risk Ratio (Month-to-Month vs Long-Term Contracts)
    print("\n--- 3. Relative Risk Ratio (Contract Type) ---")
    m2m_rate = df[df["Contract"] == "Month-to-month"]["ChurnBinary"].mean()
    long_term_rate = df[df["Contract"] != "Month-to-month"]["ChurnBinary"].mean()
    relative_risk = m2m_rate / long_term_rate

    print(f"Month-to-Month Churn Rate   : {m2m_rate * 100:.2f}%")
    print(f"Long-Term Contract Churn Rate: {long_term_rate * 100:.2f}%")
    print(f"Relative Risk Ratio         : {relative_risk:.2f}x")

    # 5. Export both tables to docs/
    docs_dir = os.path.join(project_root, "docs")
    os.makedirs(docs_dir, exist_ok=True)

    pd.DataFrame(chi_results).to_csv(os.path.join(docs_dir, "chi_square_results.csv"), index=False)
    pd.DataFrame(ttest_results).to_csv(os.path.join(docs_dir, "ttest_results.csv"), index=False)
    print(f"\nSaved results to:\n  - {os.path.join(docs_dir, 'chi_square_results.csv')}\n  - {os.path.join(docs_dir, 'ttest_results.csv')}")
    print("=" * 65)


if __name__ == "__main__":
    run_statistical_tests()
