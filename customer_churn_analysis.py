import pandas as pd

df = pd.read_excel("Telco_Churn_Cleaned_Final.xlsx")

print(df.shape)
print(df.head())
print(df.isnull().sum())
print(df["Churn"].value_counts())
churn_rate = (df["Churn"].value_counts(normalize=True)["Yes"]) * 100

print("Churn Rate:", round(churn_rate, 2), "%")
churn_by_contract = pd.crosstab(df["Contract"], df["Churn"])

print(churn_by_contract)

churn_rate_by_contract = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

print(churn_rate_by_contract.round(2))

churn_by_internet = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

print(churn_by_internet.round(2))

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[0, 12, 24, 48, 72],
    labels=["0–12 months", "13–24 months", "25–48 months", "49–72 months"],
    include_lowest=True
)

churn_by_tenure = pd.crosstab(
    df["TenureGroup"],
    df["Churn"],
    normalize="index"
) * 100

print(churn_by_tenure.round(2))


churned_customers = df[df["Churn"] == "Yes"]

monthly_revenue_at_risk = churned_customers["MonthlyCharges"].sum()

print("Churned Customers:", len(churned_customers))
print("Monthly Revenue at Risk: $", round(monthly_revenue_at_risk, 2))

average_charges_by_churn = df.groupby("Churn")["MonthlyCharges"].mean()

print("Average Monthly Charges by Churn:")
print(average_charges_by_churn.round(2))

churn_by_payment = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"],
    normalize="index"
) * 100

print("Churn Percentage by Payment Method:")
print(churn_by_payment.round(2))

churn_by_senior = pd.crosstab(
    df["SeniorCitizen"],
    df["Churn"],
    normalize="index"
) * 100

print("Churn Percentage by Senior Citizen Status:")
print(churn_by_senior.round(2))

churn_by_support = pd.crosstab(
    df["TechSupport"],
    df["Churn"],
    normalize="index"
) * 100

print("Churn Percentage by Tech Support:")
print(churn_by_support.round(2))

churn_by_billing = pd.crosstab(
    df["PaperlessBilling"],
    df["Churn"],
    normalize="index"
) * 100

print("Churn Percentage by Paperless Billing:")
print(churn_by_billing.round(2))


summary = df.groupby("Contract").agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
    Average_Monthly_Charges=("MonthlyCharges", "mean")
).reset_index()

summary["Churn_Rate"] = (
    summary["Churned_Customers"] / summary["Total_Customers"] * 100
)

summary.to_csv("contract_churn_summary.csv", index=False)

print(summary.round(2))
print("Summary saved as contract_churn_summary.csv")

df.to_csv("Telco_Churn_Cleaned.csv", index=False)

print("Cleaned dataset exported to Telco_Churn_Cleaned.csv")