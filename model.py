import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("HR_Employee_Attrition.csv")

# Select features
X = data[['Age','MonthlyIncome','YearsAtCompany']]

# Target variable
y = data['Attrition']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)

# Create model
model = RandomForestClassifier()

# Train model
model.fit(X_train,y_train)

# Save model
joblib.dump(model,"model.pkl")

print("Model trained and saved successfully!")