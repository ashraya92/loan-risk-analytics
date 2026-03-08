import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"H:\Project\Loan Risk & Credit Analysis\loan_data.csv")

print(df.head())
print(df.info())

# ---------------------------
# Handle Missing Values
# ---------------------------
df = df.fillna(df.median(numeric_only=True))
df = df.fillna("Unknown")

# ---------------------------
# Loan Metrics
# ---------------------------
total_apps = df["Loan_ID"].count()
print("Total Applications:", total_apps)

approved = df[df["Loan_Status"] == "Y"].shape[0]
print("Approved Loans:", approved)

rejected = df[df["Loan_Status"] == "N"].shape[0]
print("Rejected Loans:", rejected)

approval_rate = approved / total_apps * 100
print("Approval Rate:", approval_rate)

# ---------------------------
# Credit History Analysis
# ---------------------------
credit_analysis = df.groupby("Credit_History")["Loan_Status"].value_counts()

print("\nLoan Approval by Credit History")
print(credit_analysis)

# ---------------------------
# Income vs Loan Amount
# ---------------------------
plt.scatter(df["ApplicantIncome"], df["LoanAmount"])

plt.title("Income vs Loan Amount")
plt.xlabel("Applicant Income")
plt.ylabel("Loan Amount")

plt.show()

# ---------------------------
# Property Area Analysis
# ---------------------------
area_analysis = df.groupby("Property_Area")["Loan_Status"].value_counts()

print("\nLoan Approval by Area")
print(area_analysis)

# ---------------------------
# Loan Approval Chart
# ---------------------------
loan_status = df["Loan_Status"].value_counts()

loan_status.plot(kind="bar")

plt.title("Loan Approval Distribution")
plt.xlabel("Loan Status")
plt.ylabel("Applications")

plt.show()

# ---------------------------
# Education Analysis
# ---------------------------
education_analysis = df.groupby("Education")["Loan_Status"].value_counts()

print("\nLoan Approval by Education:")
print(education_analysis)

# ---------------------------
# Gender Analysis
# ---------------------------
gender_analysis = df.groupby("Gender")["Loan_Status"].value_counts()

print("\nLoan Approval by Gender:")
print(gender_analysis)

# ---------------------------
# Loan Amount Distribution
# ---------------------------
df["LoanAmount"].hist(bins=20)

plt.title("Loan Amount Distribution")
plt.xlabel("Loan Amount")
plt.ylabel("Frequency")

plt.show()