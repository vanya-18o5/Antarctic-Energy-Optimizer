import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor


# ============================================================
# FORECASTING MODEL
# ============================================================

class EnergyForecaster:

    def __init__(self):
        """
        Create three ML models:

        1. Solar generation
        2. Wind generation
        3. Energy demand
        """

        self.solar_model = RandomForestRegressor(
            n_estimators=150,
            random_state=42,
            max_depth=12,
        )

        self.wind_model = RandomForestRegressor(
            n_estimators=150,
            random_state=42,
            max_depth=12,
        )

        self.demand_model = RandomForestRegressor(
            n_estimators=150,
            random_state=42,
            max_depth=12,
        )

        self.is_trained = False

    # ========================================================
    # FEATURES
    # ========================================================

    def _features(self, data: pd.DataFrame):

        return data[
            [
                "hour",
                "temperature_c",
                "solar_irradiance_wm2",
                "wind_speed_ms",
            ]
        ]

    # ========================================================
    # TRAIN
    # ========================================================

    def train(self, historical_data: pd.DataFrame):

        required_columns = [
            "hour",
            "temperature_c",
            "solar_irradiance_wm2",
            "wind_speed_ms",
            "solar_available_kw",
            "wind_available_kw",
            "demand_kw",
        ]

        for column in required_columns:

            if column not in historical_data.columns:

                raise ValueError(
                    f"Missing required column: {column}"
                )

        X = self._features(historical_data)

        # Targets

        solar_y = historical_data[
            "solar_available_kw"
        ]

        wind_y = historical_data[
            "wind_available_kw"
        ]

        demand_y = historical_data[
            "demand_kw"
        ]

        # Train models

        self.solar_model.fit(
            X,
            solar_y,
        )

        self.wind_model.fit(
            X,
            wind_y,
        )

        self.demand_model.fit(
            X,
            demand_y,
        )

        self.is_trained = True

        return self

    # ========================================================
    # PREDICT
    # ========================================================

    def predict(self, future_data: pd.DataFrame):

        if not self.is_trained:

            raise RuntimeError(
                "Model has not been trained yet."
            )

        X = self._features(future_data)

        solar_prediction = (
            self.solar_model.predict(X)
        )

        wind_prediction = (
            self.wind_model.predict(X)
        )

        demand_prediction = (
            self.demand_model.predict(X)
        )

        forecast = future_data[
            [
                "hour",
                "temperature_c",
                "solar_irradiance_wm2",
                "wind_speed_ms",
            ]
        ].copy()

        forecast[
            "solar_forecast_kw"
        ] = np.maximum(
            solar_prediction,
            0,
        )

        forecast[
            "wind_forecast_kw"
        ] = np.maximum(
            wind_prediction,
            0,
        )

        forecast[
            "demand_forecast_kw"
        ] = np.maximum(
            demand_prediction,
            0,
        )

        # Round values for API/dashboard

        forecast[
            "solar_forecast_kw"
        ] = forecast[
            "solar_forecast_kw"
        ].round(2)

        forecast[
            "wind_forecast_kw"
        ] = forecast[
            "wind_forecast_kw"
        ].round(2)

        forecast[
            "demand_forecast_kw"
        ] = forecast[
            "demand_forecast_kw"
        ].round(2)

        return forecast


# ============================================================
# SIMPLE TEST
# ============================================================

if __name__ == "__main__":

    from backend.simulation.simulator import (
        generate_station_data,
    )

    # --------------------------------------------------------
    # Generate demo data
    # --------------------------------------------------------

    data = generate_station_data(
        seed=42
    )

    # --------------------------------------------------------
    # Create model
    # --------------------------------------------------------

    forecaster = EnergyForecaster()

    # --------------------------------------------------------
    # Train
    # --------------------------------------------------------

    forecaster.train(
        data
    )

    # --------------------------------------------------------
    # Predict
    # --------------------------------------------------------

    forecast = forecaster.predict(
        data
    )

    print(
        "\n=== ENERGY FORECAST ==="
    )

    print(
        forecast.to_string(
            index=False
        )
    )