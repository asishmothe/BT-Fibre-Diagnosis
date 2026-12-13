import pandas as pd
import joblib

# Load the trained model
model = joblib.load("models/fibre_fault_model.pkl")

# Example synthetic OTDR measurements
sample = pd.DataFrame([{
    "fault_distance_km": 2.5,
    "event_loss_db": 25.0,
    "reflectance_db": -30.0,
    "received_power_dbm": -38.0,
    "link_status": 0
}])

# Predict the fault category
prediction = model.predict(sample)

# Display the result
print("Predicted fault:", prediction[0])