from flask import Flask, render_template
import os
from services.analytics import (
    load_anomaly_data,
    aggregate_by_consumer,
    classify_risk
)

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_PATH = os.path.join(
    BASE_DIR,
    "..",
    "data",
    "processed",
    "explainable_anomalies.csv"
)

@app.route("/")
def dashboard():
    
    data = load_anomaly_data(CSV_PATH)
    summary = aggregate_by_consumer(data)
    summary = classify_risk(summary)
    total_consumers = len(summary)
    high_risk = (summary["risk_level"] == "High").sum()
    medium_risk = (summary["risk_level"] == "Medium").sum()
    low_risk = (summary["risk_level"] == "Low").sum()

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

if __name__ == "__main__":
    app.run(debug=True)
