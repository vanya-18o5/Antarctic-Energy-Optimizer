import math

import numpy as np
import pandas as pd


def generate_station_data(seed: int = 42) -> pd.DataFrame:
    """
    Generate 24 hours of synthetic/demo station data.

    IMPORTANT:
    These are NOT real Maitri station measurements.
    """

    rng = np.random.default_rng(seed)

    hours = np.arange(24)

    # --------------------------------------------------
    # TEMPERATURE
    # --------------------------------------------------

    temperature = (
        -20
        + 5 * np.sin((hours - 14) * 2 * math.pi / 24)
        + rng.normal(0, 1.5, 24)
    )

    # --------------------------------------------------
    # SOLAR IRRADIANCE
    # --------------------------------------------------

    daylight = np.maximum(
        0,
        np.sin((hours - 6) * math.pi / 12)
    )

    cloud_factor = np.clip(
        rng.normal(0.8, 0.12, 24),
        0.45,
        1.0,
    )

    solar_irradiance = 650 * daylight * cloud_factor

    # --------------------------------------------------
    # WIND
    # --------------------------------------------------

    wind_speed = np.clip(
        10
        + 3 * np.sin((hours + 3) * 2 * math.pi / 24)
        + rng.normal(0, 1.5, 24),
        2,
        20,
    )

    # --------------------------------------------------
    # POWER GENERATION
    # --------------------------------------------------

    solar_generation = np.clip(
        solar_irradiance * 0.75,
        0,
        500,
    )

    wind_generation = np.clip(
        (wind_speed / 12.0) ** 3 * 140,
        0,
        220,
    )

    # --------------------------------------------------
    # STATION ENERGY DEMAND
    # --------------------------------------------------

    morning_peak = 65 * np.exp(
        -0.5 * ((hours - 8) / 2.5) ** 2
    )

    evening_peak = 85 * np.exp(
        -0.5 * ((hours - 19) / 3.0) ** 2
    )

    energy_demand = (
        220
        + morning_peak
        + evening_peak
        + rng.normal(0, 8, 24)
    )

    energy_demand = np.clip(
        energy_demand,
        180,
        None,
    )

    # --------------------------------------------------
    # CREATE DATAFRAME
    # --------------------------------------------------

    dataframe = pd.DataFrame(
        {
            "hour": hours,

            "temperature_c":
                np.round(temperature, 2),

            "solar_irradiance_wm2":
                np.round(solar_irradiance, 2),

            "wind_speed_ms":
                np.round(wind_speed, 2),

            "solar_available_kw":
                np.round(solar_generation, 2),

            "wind_available_kw":
                np.round(wind_generation, 2),

            "demand_kw":
                np.round(energy_demand, 2),
        }
    )

    return dataframe

def generate_historical_data(
    days: int = 90,
    seed: int = 42,
) -> pd.DataFrame:
    """
    Generate multiple days of synthetic historical
    energy data for ML training.

    This is simulated/demo data and is not real
    station data.
    """

    rng = np.random.default_rng(seed)

    records = []

    for day in range(days):

        # Hour of day
        hours = np.arange(24)

        # --------------------------------------------------
        # DAILY WEATHER VARIATION
        # --------------------------------------------------

        daily_temperature_offset = rng.normal(
            0,
            2,
        )

        temperature = (
            -20
            + daily_temperature_offset
            + 5 * np.sin(
                (hours - 14)
                * 2
                * math.pi
                / 24
            )
            + rng.normal(
                0,
                1.5,
                24,
            )
        )

        # --------------------------------------------------
        # SOLAR
        # --------------------------------------------------

        daylight = np.maximum(
            0,
            np.sin(
                (hours - 6)
                * math.pi
                / 12
            ),
        )

        cloud_factor = np.clip(
            rng.normal(
                0.8,
                0.15,
                24,
            ),
            0.35,
            1.0,
        )

        solar_irradiance = (
            650
            * daylight
            * cloud_factor
        )

        solar_generation = np.clip(
            solar_irradiance * 0.75,
            0,
            500,
        )

        # --------------------------------------------------
        # WIND
        # --------------------------------------------------

        wind_speed = np.clip(
            10
            + 3
            * np.sin(
                (hours + 3)
                * 2
                * math.pi
                / 24
            )
            + rng.normal(
                0,
                1.5,
                24,
            ),
            2,
            20,
        )

        wind_generation = np.clip(
            (wind_speed / 12.0) ** 3
            * 140,
            0,
            220,
        )

        # --------------------------------------------------
        # DEMAND
        # --------------------------------------------------

        morning_peak = (
            65
            * np.exp(
                -0.5
                * ((hours - 8) / 2.5) ** 2
            )
        )

        evening_peak = (
            85
            * np.exp(
                -0.5
                * ((hours - 19) / 3.0) ** 2
            )
        )

        demand = (
            220
            + morning_peak
            + evening_peak
            + rng.normal(
                0,
                8,
                24,
            )
        )

        demand = np.clip(
            demand,
            180,
            None,
        )

        # --------------------------------------------------
        # STORE DAY
        # --------------------------------------------------

        for hour in hours:

            records.append(
                {
                    "day": day + 1,

                    "hour": int(hour),

                    "temperature_c": round(
                        float(
                            temperature[hour]
                        ),
                        2,
                    ),

                    "solar_irradiance_wm2": round(
                        float(
                            solar_irradiance[hour]
                        ),
                        2,
                    ),

                    "wind_speed_ms": round(
                        float(
                            wind_speed[hour]
                        ),
                        2,
                    ),

                    "solar_available_kw": round(
                        float(
                            solar_generation[hour]
                        ),
                        2,
                    ),

                    "wind_available_kw": round(
                        float(
                            wind_generation[hour]
                        ),
                        2,
                    ),

                    "demand_kw": round(
                        float(
                            demand[hour]
                        ),
                        2,
                    ),
                }
            )

    return pd.DataFrame(
        records
    )

# if __name__ == "__main__":

#     data = generate_station_data()

#     data.to_csv(
#         "station_data.csv",
#         index=False,
#     )

#     print(data)

#     print(
#         "\nSaved synthetic data to station_data.csv"
#     )
if __name__ == "__main__":

    data = generate_historical_data(
        days=90,
        seed=42,
    )

    data.to_csv(
        "historical_station_data.csv",
        index=False,
    )

    print(data)

    print(
        "\nSaved 90 days of synthetic historical data."
    )

    print(
        f"Total rows: {len(data)}"
    )