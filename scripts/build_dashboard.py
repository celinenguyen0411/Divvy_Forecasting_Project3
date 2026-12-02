"""Build the standalone dashboard from the saved analysis tables."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"
page = Path(__file__).with_name("dashboard_template.html").read_text()
tables = {
    "DAYS": ("clustered_days.csv", ["date", "total_rides", "temperature_mean_c", "weather_group"]),
    "OCT": ("october_2026_model_comparison.csv", ["date", "total_rides", "baseline_lag7", "pred_from_forecast"]),
    "HOLD": ("chronological_forecasts_oct_dec_2025.csv", ["date", "actual_rides", "previous_week_baseline", "ridge_prediction"]),
}
for marker, (filename, columns) in tables.items():
    rows = pd.read_csv(DATA / filename)[columns].round(2)
    page = page.replace(marker, json.dumps(rows.values.tolist(), allow_nan=False))
outlook = pd.read_csv(DATA / "seven_day_outlook.csv")
table = outlook[["date", "conditions", "predicted_rides"]].copy()
table.columns = ["Chicago date", "Forecast weather", "Expected rides"]
peak = outlook.loc[outlook.predicted_rides.idxmax()]
intro = (f"<section><h3>Seven-day staging outlook</h3><p>Issued {outlook.outlook_issue_date_chicago.iloc[0]} in Chicago. "
         f"Plan for the busiest day on {peak.date}, with about {peak.predicted_rides:,} rides. "
         "Check dock inventory and morning pickups before dispatching trucks.</p>")
page = page.replace("OUTLOOK", intro + table.to_html(index=False) +
    "<p>The model uses forecast high and low temperatures and the calendar. Rain is shown for context. "
    "With observed weather on the 2025 holdout, daily forecasts missed by about 2,250 rides on average. "
    "Forecast weather adds uncertainty.</p></section>")
metrics = pd.read_csv(ROOT / "reports/chronological_metrics.csv")
page = page.replace("METRICS", metrics.round(1).to_html(index=False))
(ROOT / "dashboard.html").write_text(page)
