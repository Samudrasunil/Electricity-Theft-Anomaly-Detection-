import pandas as pd

def load_anomaly_data(csv_path):
    return pd.read_csv(csv_path)

def aggregate_by_consumer(df):
    df["consumer_id"] = df.index.astype(str)

    summary = df.groupby("consumer_id").agg(
        anomaly_days=("anomaly_score", "count"),
        avg_anomaly_score=("anomaly_score", "mean"),
        sample_explanation=("explanation", "first")
    ).reset_index()

    return summary

def classify_risk(df):
    mean_score = df["avg_anomaly_score"].mean()
    std_score = df["avg_anomaly_score"].std()

    def risk_level(score):
        if score >= mean_score + std_score:
            return "High"
        elif score >= mean_score:
            return "Medium"
        else:
            return "Low"

    df["risk_level"] = df["avg_anomaly_score"].apply(risk_level)
    return df

def filter_by_risk(df, level):
    return df[df["risk_level"] == level]
