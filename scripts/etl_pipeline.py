"""
Automated ETL & Customer Retention Data Pipeline
Author: Data Analytics Portfolio
Purpose: Clean raw customer transactional and demographic records, calculate retention metrics,
         and export aggregated analytical models for Power BI / Tableau reporting.
"""

import os
import pandas as pd
import numpy as np

def run_pipeline():
    print("=" * 60)
    print("STARTING TELECOM CHURN ETL & DATA PIPELINE")
    print("=" * 60)

    # 1. Determine paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, ".."))
    raw_data_path = os.path.join(project_root, "data", "raw", "customer_churn_dataset.xlsx")
    
    if not os.path.exists(raw_data_path):
        raw_data_path = os.path.join(project_root, "02 Customer Churn-Dataset.xlsx")
    
    output_dir = os.path.join(project_root, "data", "processed")
    os.makedirs(output_dir, exist_ok=True)

    print(f"[1/4] Loading raw data from: {raw_data_path}")
    df = pd.read_excel(raw_data_path, sheet_name=0)
    print(f"      Loaded {len(df):,} customer records with {len(df.columns)} attributes.")

    # 2. Data Cleaning & Validation
    print("[2/4] Cleaning data & engineering analytical features...")
    
    # Clean TotalCharges: convert empty strings/spaces to numeric
    if "TotalCharges" in df.columns:
        df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0.0)

    # Convert Churn binary indicator (1/0)
    df["ChurnBinary"] = df["Churn"].apply(lambda x: 1 if str(x).strip().lower() == "yes" else 0)

    # Tenure Buckets (Years)
    def assign_tenure_group(tenure_months):
        if tenure_months < 12:
            return "< 1 Year"
        elif tenure_months < 24:
            return "< 2 Years"
        elif tenure_months < 36:
            return "< 3 Years"
        elif tenure_months < 48:
            return "< 4 Years"
        elif tenure_months < 60:
            return "< 5 Years"
        else:
            return "< 6+ Years"

    df["TenureGroup"] = df["tenure"].apply(assign_tenure_group)

    # Calculate Annualized Revenue
    df["AnnualCharges"] = df["MonthlyCharges"] * 12

    # High Risk Score Definition:
    # Month-to-Month Contract (+2), Fiber Optic (+1), No Tech Support (+1), Electronic Check (+1), Tenure < 12 (+2)
    def calculate_risk_score(row):
        score = 0
        if row.get("Contract") == "Month-to-month":
            score += 2
        if row.get("InternetService") == "Fiber optic":
            score += 1
        if row.get("TechSupport") == "No":
            score += 1
        if row.get("PaymentMethod") == "Electronic check":
            score += 1
        if row.get("tenure", 0) < 12:
            score += 2
        return score

    df["RiskScore"] = df.apply(calculate_risk_score, axis=1)
    df["RiskTier"] = pd.cut(
        df["RiskScore"], 
        bins=[-1, 2, 4, 7], 
        labels=["Low Risk", "Medium Risk", "High Risk"]
    )

    # 3. Aggregations & Metric Calculations
    print("[3/4] Computing core business metrics & KPI tables...")

    # Churn by Contract
    contract_summary = df.groupby("Contract").agg(
        TotalCustomers=("customerID", "count"),
        ChurnedCustomers=("ChurnBinary", "sum"),
        AvgMonthlyCharges=("MonthlyCharges", "mean"),
        TotalMonthlyCharges=("MonthlyCharges", "sum")
    ).reset_index()
    contract_summary["ChurnRatePercent"] = (contract_summary["ChurnedCustomers"] / contract_summary["TotalCustomers"] * 100).round(2)

    # Churn by Internet Service
    service_summary = df.groupby("InternetService").agg(
        TotalCustomers=("customerID", "count"),
        ChurnedCustomers=("ChurnBinary", "sum"),
        AvgMonthlyCharges=("MonthlyCharges", "mean"),
        TotalAnnualCharges=("AnnualCharges", "sum")
    ).reset_index()
    service_summary["ChurnRatePercent"] = (service_summary["ChurnedCustomers"] / service_summary["TotalCustomers"] * 100).round(2)

    # Churn by Tenure Group
    tenure_summary = df.groupby("TenureGroup").agg(
        TotalCustomers=("customerID", "count"),
        ChurnedCustomers=("ChurnBinary", "sum"),
        LostMonthlyRevenue=("MonthlyCharges", lambda x: x[df.loc[x.index, "ChurnBinary"] == 1].sum())
    ).reset_index()
    tenure_summary["ChurnRatePercent"] = (tenure_summary["ChurnedCustomers"] / tenure_summary["TotalCustomers"] * 100).round(2)

    # Churn by Payment Method
    payment_summary = df.groupby("PaymentMethod").agg(
        TotalCustomers=("customerID", "count"),
        ChurnedCustomers=("ChurnBinary", "sum"),
        TotalRevenueAtRisk=("AnnualCharges", lambda x: x[df.loc[x.index, "ChurnBinary"] == 1].sum())
    ).reset_index()
    payment_summary["ChurnRatePercent"] = (payment_summary["ChurnedCustomers"] / payment_summary["TotalCustomers"] * 100).round(2)

    # 4. Save Processed Artifacts
    print(f"[4/4] Exporting processed datasets to: {output_dir}")
    contract_summary.to_csv(os.path.join(output_dir, "churn_by_contract.csv"), index=False)
    service_summary.to_csv(os.path.join(output_dir, "churn_by_service.csv"), index=False)
    tenure_summary.to_csv(os.path.join(output_dir, "churn_by_tenure.csv"), index=False)
    payment_summary.to_csv(os.path.join(output_dir, "churn_by_payment.csv"), index=False)
    
    # Save enriched dataset with risk scoring
    enriched_path = os.path.join(output_dir, "customer_churn_enriched.csv")
    df.to_csv(enriched_path, index=False)
    print(f"      Saved enriched customer dataset ({len(df):,} rows) -> customer_churn_enriched.csv")

    # Executive Summary Output
    total_cust = len(df)
    total_churn = df["ChurnBinary"].sum()
    churn_rate = (total_churn / total_cust) * 100
    monthly_rev_lost = df[df["ChurnBinary"] == 1]["MonthlyCharges"].sum()
    annual_rev_lost = df[df["ChurnBinary"] == 1]["AnnualCharges"].sum()

    print("\n" + "=" * 60)
    print("EXECUTIVE KPI SUMMARY")
    print("=" * 60)
    print(f"Total Base Customers        : {total_cust:,}")
    print(f"Total Churned Customers     : {total_churn:,}")
    print(f"Overall Churn Rate          : {churn_rate:.2f}%")
    print(f"Monthly Revenue Lost        : ${monthly_rev_lost:,.2f}")
    print(f"Annualized Revenue at Risk  : ${annual_rev_lost:,.2f}")
    print(f"High-Risk Segment Size      : {(df['RiskTier'] == 'High Risk').sum():,} customers")
    print("=" * 60)
    print("Pipeline execution completed successfully.\n")

if __name__ == "__main__":
    run_pipeline()
