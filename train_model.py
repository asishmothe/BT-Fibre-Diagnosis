import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

# Load the synthetic dataset
df = pd.read_csv("data/fibre_faults.csv")

# Select input features
X = df.drop(columns=["fault_type"])

# Select the target variable
y = df["fault_type"]

# Split the dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create the Random Forest model
model = GaussianNB()

# Train the model
model.fit(X_train, y_train)

# Predict using the testing dataset
y_pred = model.predict(X_test)

# Calculate model accuracy
accuracy = accuracy_score(y_test, y_pred)

# Display evaluation results
print("Model trained successfully!")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print(f"\nModel accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test, y_pred, labels=model.classes_
))

print("\nClass order:")
print(model.classes_)

# Create the models directory
Path("models").mkdir(exist_ok=True)

# Save the trained model
joblib.dump(model, "models/fibre_fault_model.pkl")

print("\nModel saved successfully!")