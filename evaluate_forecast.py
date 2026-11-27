import pandas as pd
from sklearn.metrics import mean_absolute_error

from backend.simulation.simulator import (
    generate_historical_data,
    generate_station_data,
)
from backend.forecasting.forecasting import EnergyForecaster

# 1. Train on 90 days of data
train_data = generate_historical_data(days=90, seed=42)

# 2. Test on 10 NEW days the model has never seen
test_data = pd.concat(
    [generate_station_data(seed=s) for s in range(100, 110)],
    ignore_index=True,
)

forecaster = EnergyForecaster()
forecaster.train(train_data)
forecast = forecaster.predict(test_data)

# 3. Compare predictions with the true values
checks = [
    ("Solar", "solar_available_kw", "solar_forecast_kw"),
    ("Wind", "wind_available_kw", "wind_forecast_kw"),
    ("Demand", "demand_kw", "demand_forecast_kw"),
]

for name, actual_col, forecast_col in checks:
    mae = mean_absolute_error(test_data[actual_col], forecast[forecast_col])
    average = test_data[actual_col].mean()
    print(f"{name}: MAE = {mae:.2f} kW  (average value = {average:.1f} kW)")