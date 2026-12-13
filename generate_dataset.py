import numpy as np
import pandas as pd
from pathlib import Path

# Set random seed for reproducible results
rng = np.random.default_rng(42)

records = []

# Synthetic measurement ranges for each condition
fault_profiles = {
    "Fibre Break": (15, 40, -45, -15, -45, -30, 0.98),
    "High Loss Splice": (0.5, 5, -65, -45, -32, -18, 0.20),
    "Connector Fault": (0.5, 6, -45, -15, -32, -18, 0.25),
    "Fibre Bending": (0.3, 5, -70, -45, -32, -18, 0.15),
    "Normal Link": (0, 0.5, -70, -40, -24, -10, 0.01)
}

# Generate 200 records for each category
for fault_type, profile in fault_profiles.items():

    loss_min, loss_max, ref_min, ref_max, \
        power_min, power_max, down_prob = profile

    for i in range(200):

        records.append({
            "fault_distance_km": round(rng.uniform(0.1, 20), 2),
            "event_loss_db": round(rng.uniform(loss_min, loss_max), 2),
            "reflectance_db": round(rng.uniform(ref_min, ref_max), 2),
            "received_power_dbm": round(rng.uniform(power_min, power_max), 2),
            "link_status": int(rng.random() >= down_prob),
            "fault_type": fault_type
        })

# Convert records into a dataframe
df = pd.DataFrame(records)

# Shuffle the dataset
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Create the data directory if required
Path("data").mkdir(exist_ok=True)

# Save dataset as a CSV file
df.to_csv("data/fibre_faults.csv", index=False)

# Display dataset information
print("Dataset generated successfully!")
print("Total records:", len(df))

print("\nFault category distribution:")
print(df["fault_type"].value_counts())

print("\nFirst five records:")
print(df.head())