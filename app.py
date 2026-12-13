from flask import Flask, render_template, request
import pandas as pd
import joblib
import math
from pathlib import Path

# Initialise Flask application
app = Flask(__name__)

# Load the trained machine learning model
BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(
    BASE_DIR / "models/fibre_fault_model.pkl"
)

# Recommended actions for engineers
recommendations = {
    "Fibre Break": "Verify the suspected fault location using OTDR.",
    "High Loss Splice": "Inspect the suspected splice joint.",
    "Connector Fault": "Inspect and clean the fibre connector.",
    "Fibre Bending": "Inspect the cable for excessive bending.",
    "Normal Link": "Check other possible network-related issues."
}

# Homepage and prediction route
@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    recommendation = None
    error = None

    if request.method == "POST":

        try:
            distance = float(request.form["distance"])
            loss = float(request.form["loss"])
            reflectance = float(request.form["reflectance"])
            power = float(request.form["power"])
            status = int(request.form["status"])

            # Validate input measurements
            values = [distance, loss, reflectance, power]

            if not all(math.isfinite(v) for v in values):
                raise ValueError()

            if distance < 0 or loss < 0 or status not in (0, 1):
                raise ValueError()

            # Prepare input for the ML model
            sample = pd.DataFrame([{
                "fault_distance_km": distance,
                "event_loss_db": loss,
                "reflectance_db": reflectance,
                "received_power_dbm": power,
                "link_status": status
            }])

            # Predict the fault category
            prediction = model.predict(sample)[0]

            recommendation = recommendations.get(prediction)

        except (ValueError, KeyError):
            error = "Please enter valid measurement values."

    return render_template(
        "index.html",
        prediction=prediction,
        recommendation=recommendation,
        error=error
    )


# Start the Flask application
if __name__ == "__main__":
    app.run(debug=False)