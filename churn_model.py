import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Keep random numbers consistent every time we run the code
np.random.seed(42)
total_users = 1000

# Create sample telecom customer data
months_active = np.random.randint(1, 72, size=total_users)
monthly_bill = np.round(np.random.uniform(25.0, 120.0, size=total_users), 2)
service_calls = np.random.randint(0, 10, size=total_users)
plan_type = np.random.choice([0, 1, 2], size=total_users)  # 0 = Monthly, 1 = 1-Year, 2 = 2-Year

# Decide if customer left (1) or stayed (0) based on usage patterns
churn_flag = []
for i in range(total_users):
    if (months_active[i] < 12 and service_calls[i] >= 4) or (monthly_bill[i] > 95 and plan_type[i] == 0):
        churn_flag.append(1)
    else:
        churn_flag.append(0)

# Store everything in a Pandas table
df = pd.DataFrame({
    "Months_Active": months_active,
    "Monthly_Bill": monthly_bill,
    "Service_Calls": service_calls,
    "Plan_Type": plan_type,
    "Churn": churn_flag
})

print("First 5 rows of customer data:")
print(df.head())
print("\nTotal Customers:", total_users)
print("Customers who churned:", df["Churn"].sum())

# Separate input features (X) and output target (y)
X = df[["Months_Active", "Monthly_Bill", "Service_Calls", "Plan_Type"]]
y = df["Churn"]

# Split into 80% training and 20% testing data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest model
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# Predict on test data and check accuracy
y_pred = clf.predict(X_test)
score = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {score * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Test with one new customer record
new_user = pd.DataFrame({
    "Months_Active":,
    "Monthly_Bill": [105.50],
    "Service_Calls":,
    "Plan_Type": [0]
})

result = clf.predict(new_user)
if result[0] == 1:
    print("New Customer Status: High risk of churn")
else:
    print("New Customer Status: Likely to stay")
