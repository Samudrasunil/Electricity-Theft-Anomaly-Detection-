from flask import Flask, render_template
import os

# Import backend business logic
from services.analytics import (
    load_anomaly_data,
    aggregate_by_consumer,
    classify_risk
)

app = Flask(__name__)

# -------------------------------------------------
# Path configuration (safe for Windows/Linux)
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_PATH = os.path.join(
    BASE_DIR,
    "..",
    "data",
    "processed",
    "explainable_anomalies.csv"
)

# -------------------------------------------------
# Main dashboard route (Operator View)
# -------------------------------------------------
@app.route("/")
def dashboard():
    # Load explainable anomaly data
    data = load_anomaly_data(CSV_PATH)

    # Aggregate anomaly data consumer-wise
    summary = aggregate_by_consumer(data)

    # Assign risk levels (Low / Medium / High)
    summary = classify_risk(summary)

    # Compute summary statistics for dashboard cards
    total_consumers = len(summary)
    high_risk = (summary["risk_level"] == "High").sum()
    medium_risk = (summary["risk_level"] == "Medium").sum()
    low_risk = (summary["risk_level"] == "Low").sum()

    # Render dashboard
    return render_template(
        "index.html",
        tables=summary.to_html(
            classes="table",
            index=False,
            escape=False
        ),
        total=total_consumers,
        high=high_risk,
        medium=medium_risk,
        low=low_risk
    )

# -------------------------------------------------
# Application entry point
# -------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
