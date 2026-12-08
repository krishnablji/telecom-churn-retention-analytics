
"""
Automated ETL & Customer Retention Data Pipeline

Purpose:
Clean raw telecom customer data, engineer analytical features,
and export one enriched dataset for statistical analysis.
"""

import os
import pandas as pd
import numpy as np


def run_pipeline():

    print("=" * 60)
    print("STARTING TELECOM CHURN ETL PIPELINE")
    print("=" * 60)

    # 1. Determine paths
    project_root = os.path.dirname(os.path.abspath(__file__))

    raw_path = os.path.join(
        project_root,
        "02 Customer Churn-Dataset (1).xlsx"
    )

    output_dir = os.path.join(
        project_root, "data", "processed"
    )

    os.makedirs(output_dir, exist_ok=True)

    # 2. Load raw data
    print("\n[1/3] Loading raw data...")

    if not os.path.exists(raw_path):
        raise FileNotFoundError(
            f"Excel file not found: {raw_path}"
        )

    df = pd.read_excel(raw_path, sheet_name=0)

    print(f"Loaded {len(df):,} customer records.")

    # 3. Clean data
    print("\n[2/3] Cleaning and engineering features...")

    df.drop_duplicates(subset=["customerID"], inplace=True)
    df.dropna(subset=["customerID"], inplace=True)

    for col in ["tenure", "MonthlyCharges", "TotalCharges"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["TotalCharges"] = df["TotalCharges"].fillna(0)

    df["MonthlyCharges"] = df["MonthlyCharges"].fillna(
        df["MonthlyCharges"].median()
    )

    df["tenure"] = df["tenure"].fillna(
        df["tenure"].median()
    )

    # Binary churn indicator
    df["ChurnBinary"] = (
        df["Churn"].astype(str).str.strip().str.lower() == "yes"
    ).astype(int)

    # Tenure grouping
    def assign_tenure_group(months):

        if months < 12:
            return "< 1 Year"
        elif months < 24:
            return "< 2 Years"
        elif months < 36:
            return "< 3 Years"
        elif months < 48:
            return "< 4 Years"
        elif months < 60:
            return "< 5 Years"
        else:
            return "6+ Years"

    df["TenureGroup"] = df["tenure"].apply(assign_tenure_group)

    # Annualized charges
    df["AnnualCharges"] = df["MonthlyCharges"] * 12

    # Customer risk scoring
    def calculate_risk_score(row):

        score = 0

        if row["Contract"] == "Month-to-month":
            score += 2

        if row["InternetService"] == "Fiber optic":
            score += 1

        if row["TechSupport"] == "No":
            score += 1

        if row["PaymentMethod"] == "Electronic check":
            score += 1

        if row["tenure"] < 12:
            score += 2

        return score

    df["RiskScore"] = df.apply(calculate_risk_score, axis=1)

    df["RiskTier"] = pd.cut(
        df["RiskScore"],
        bins=[-1, 2, 4, 7],
        labels=["Low Risk", "Medium Risk", "High Risk"]
    )

    # 4. Export single enriched dataset
    print("\n[3/3] Exporting processed dataset...")

    output_path = os.path.join(
        output_dir,
        "customer_churn_enriched.csv"
    )

    df.to_csv(output_path, index=False)

    print(f"\nProcessed records: {len(df):,}")
    print(f"Total columns: {len(df.columns)}")
    print(f"Output saved: {output_path}")

    print("\nETL PIPELINE COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    run_pipeline()
