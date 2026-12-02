# Chicago Divvy ridership forecast

Mai Hong Nguyen and Jeremy David Mueller · DSDA 310

### What decision does this support?

We estimate how many completed rides will start across Chicago each day. An operations manager can use the seven-day outlook to schedule rebalancing crews, then use station inventory to decide where those crews should go. Open [the dashboard](dashboard.html) in a browser or read [the December 1 operations memo](reports/executive_memo.md).

### What data did we use?

The required analysis covers January–December 2025. We assigned trips to their local start date and retained 5,552,912 rides across all 365 days. The [quality summary](reports/data_quality.json) records exclusions and missing values. The input files are the monthly Divvy trip archives and a Chicago hourly weather export attributed to Open-Meteo. The grid point is 41.862915° N, 87.64877° W. We use Celsius for temperature, millimeters for rain and centimeters for snow. Trip timestamps are treated as Chicago wall-clock times. The weather export carries a fixed UTC offset, so exact alignment on daylight-saving transitions is uncertain.

The extension uses November 2022–October 2026 to study weather groups and fit a temperature-based model. The October 2026 weather file lacks issue timestamps. Its model comparison is retrospective. We saved the seven-day Chicago weather forecast on December 1, 2026, local time. The [snapshot](data/chicago_forecast_2026-12-01.csv) includes each day’s forecast high, low, and weather conditions. The provider’s original issue time was unavailable.

### Run the project from a clean clone

Run these commands from the repository root with Python 3.11–3.13. The committed processed data and dashboard allow you to inspect the results immediately.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/prepare_milestone.py
python scripts/analyze_exploration_evaluation.py
python scripts/seven_day_outlook.py
python scripts/build_dashboard.py
```

Open dashboard.html in your browser. The dashboard starts with 2025 selected. Change the year or weather group to explore daily ridership and its relationship with temperature.

### Which notebook should I open?

| Notebook | What it does |
|---|---|
| scripts/exploratory_findings.ipynb | Explains the 2025 monthly, weekday and weather patterns. |
| scripts/chronological_evaluation.ipynb | Evaluates Ridge and the previous-week baseline on the same 92 dates in weekly blocks. |
| clustering.ipynb | Compares candidate cluster counts, describes three types of weather days, and exports the labeled days. |
| forecasting.ipynb | Trains the extended historical model, examines October errors, and exports daily model comparisons. |

To regenerate the dashboard's two extension inputs, select the project environment as your VS Code notebook kernel and run clustering.ipynb and forecasting.ipynb from the repository root, then rerun the dashboard script. The December outlook uses a separate temperature model because the forecast snapshot supplies highs and lows and the latest week of actual rides is unavailable. Its historical-weather error is a diagnostic. The 2025 baseline and Ridge evaluation uses only information available at each weekly issue date.

### Show the results

Start the live demonstration on the seven-day table, filter the historical chart to 2025, then select the cold and snowy cluster. Finish at the holdout chart and explain why a model can have a larger average miss yet handle large errors better. Each partner should be ready to explain the other's choices and where the forecast could fail.
