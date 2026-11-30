from flask import jsonify
import pandas as pd


def register_routes(app):

    @app.route("/health")
    def health():

        return jsonify(
            {
                "status": "running",
                "project": "AI-Based UAV Health Monitoring System"
            }
        )

    @app.route("/drones")
    def drones():

        try:

            df = pd.read_csv(
                "../dataset/processed/final_anomaly_dataset.csv"
            )

            drone_data = []

            for drone in df["drone_id"].unique()[:10]:

                drone_df = df[df["drone_id"] == drone]

                drone_data.append(
                    {
                        "drone_id": drone,
                        "battery": round(
                            drone_df["battery_level_pct"].mean(),
                            2
                        ),
                        "health_score": round(
                            drone_df["health_score"].mean(),
                            2
                        ),
                        "risk_level": drone_df["risk_level"].mode()[0]
                    }
                )

            return jsonify(drone_data)

        except Exception as e:

            return jsonify(
                {
                    "error": str(e)
                }
            )

    @app.route("/alerts")
    def alerts():

        try:

            df = pd.read_csv(
                "../dataset/processed/final_anomaly_dataset.csv"
            )

            critical_alerts = len(
                df[df["alert_level"] == "Critical"]
            )

            warning_alerts = len(
                df[df["alert_level"] == "Warning"]
            )

            normal_alerts = len(
                df[df["alert_level"] == "Normal"]
            )

            return jsonify(
                {
                    "critical_alerts": critical_alerts,
                    "warning_alerts": warning_alerts,
                    "normal_alerts": normal_alerts
                }
            )

        except Exception as e:

            return jsonify(
                {
                    "error": str(e)
                }
            )

    @app.route("/summary")
    def summary():

        try:

            df = pd.read_csv(
                "../dataset/processed/final_anomaly_dataset.csv"
            )

            total_drones = df["drone_id"].nunique()

            total_records = len(df)

            total_anomalies = len(
                df[df["anomaly_status"] == "Anomaly"]
            )

            average_health_score = round(
                df["health_score"].mean(),
                2
            )

            return jsonify(
                {
                    "total_drones": total_drones,
                    "total_records": total_records,
                    "total_anomalies": total_anomalies,
                    "average_health_score": average_health_score
                }
            )

        except Exception as e:

            return jsonify(
                {
                    "error": str(e)
                }
            )