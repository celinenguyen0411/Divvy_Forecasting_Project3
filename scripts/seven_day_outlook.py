"""Reproduce the Dec 1 Chicago outlook and its historical diagnostic."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = DATA / "processed"
ISSUE = pd.Timestamp("2026-12-01")


def features(dates, high, low):
    phase = 2 * np.pi * dates.dt.dayofyear / 365.25
    return pd.DataFrame({"high_c": high, "low_c": low, "weekday": dates.dt.weekday,
                         "annual_sin": np.sin(phase), "annual_cos": np.cos(phase)})


def main():
    history = pd.read_csv(OUT / "daily_ridership_weather_202211-202610.csv", parse_dates=["date"])
    history = history.loc[history.date < ISSUE].sort_values("date")
    x = features(history.date, history.temperature_max_c, history.temperature_min_c)
    y = history.total_rides
    test = history.date.between("2025-10-01", "2025-12-31")
    train = history.date < "2025-10-01"
    model = HistGradientBoostingRegressor(random_state=42, max_iter=120, max_leaf_nodes=15)
    model.fit(x.loc[train], y.loc[train])
    errors = model.predict(x.loc[test]) - y.loc[test]
    print(f"Historical-weather diagnostic ({len(errors)} days): MAE {errors.abs().mean():,.0f}, bias {errors.mean():+,.0f}")
    forecast = pd.read_csv(DATA / "chicago_forecast_2026-12-01.csv", parse_dates=["date"])
    expected = pd.date_range(ISSUE + pd.Timedelta(days=1), periods=7)
    if not pd.DatetimeIndex(forecast.date).equals(expected):
        raise ValueError("Expected seven consecutive dates after issue.")
    future = features(forecast.date, (forecast.high_f-32)*5/9, (forecast.low_f-32)*5/9)
    model.fit(x, y)
    forecast["predicted_rides"] = np.maximum(0, model.predict(future)).round().astype(int)
    forecast.insert(0, "outlook_issue_date_chicago", ISSUE.date())
    forecast.to_csv(OUT / "seven_day_outlook.csv", index=False)
    print(forecast.to_string(index=False))


if __name__ == "__main__":
    main()
