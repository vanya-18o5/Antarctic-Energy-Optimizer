# from fastapi import FastAPI

# from fastapi.middleware.cors import CORSMiddleware

# from backend.simulation.simulator import (
#     generate_station_data,
# )

# from backend.optimization.optimizer import (
#     EnergyConfig,
#     optimize_dispatch,
# )


# app = FastAPI(
#     title="Antarctic Renewable Energy Optimizer",

#     description=(
#         "Synthetic/demo energy simulation. "
#         "Not real Maitri station data."
#     ),

#     version="1.0.0",
# )


# app.add_middleware(

#     CORSMiddleware,

#     allow_origins=["*"],

#     allow_credentials=True,

#     allow_methods=["*"],

#     allow_headers=["*"],
# )


# @app.get("/")
# def home():

#     return {

#         "message":
#             "Antarctic Renewable Energy Optimizer API is running",

#         "note":
#             "All station data is synthetic/demo data.",
#     }


# @app.get("/simulate")
# def simulate(seed: int = 42):

#     # Generate synthetic station data

#     data = generate_station_data(
#         seed=seed
#     )

#     # Run optimization

#     dispatch = optimize_dispatch(

#         data,

#         EnergyConfig(),
#     )

#     # Calculate summary statistics

#     total_diesel = round(

#         sum(
#             item["diesel_fuel_liters"]
#             for item in dispatch
#         ),

#         2,
#     )

#     average_renewable = round(

#         sum(
#             item["renewable_pct"]
#             for item in dispatch
#         )
#         / len(dispatch),

#         2,
#     )

#     total_unmet = round(

#         sum(
#             item["unmet_demand_kw"]
#             for item in dispatch
#         ),

#         2,
#     )

#     return {

#         "summary": {

#             "total_diesel_liters":
#                 total_diesel,

#             "average_renewable_percentage":
#                 average_renewable,

#             "total_unmet_demand_kwh":
#                 total_unmet,

#             "final_battery_soc_pct":
#                 dispatch[-1]["battery_soc_pct"],
#         },

#         "weather_and_generation":
#             data.to_dict(
#                 orient="records"
#             ),

#         "dispatch":
#             dispatch,
#     }
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.simulation.simulator import (
    generate_station_data,
    generate_historical_data,
)

from backend.forecasting.forecasting import (
    EnergyForecaster,
)

from backend.optimization.optimizer import (
    EnergyConfig,
    optimize_dispatch,
)


app = FastAPI(
    title="Antarctic Renewable Energy Optimizer",
    description=(
        "AI-assisted renewable energy forecasting "
        "and optimization using synthetic/demo data."
    ),
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message": (
            "Antarctic Renewable Energy "
            "Optimizer API is running"
        ),
        "note": (
            "All station data is synthetic/demo data."
        ),
    }


@app.get("/simulate")
def simulate(seed: int = 42):

    data = generate_station_data(
        seed=seed
    )

    dispatch = optimize_dispatch(
        data,
        EnergyConfig(),
    )

    total_diesel = round(
        sum(
            item["diesel_fuel_liters"]
            for item in dispatch
        ),
        2,
    )

    average_renewable = round(
        sum(
            item["renewable_pct"]
            for item in dispatch
        )
        / len(dispatch),
        2,
    )

    total_unmet = round(
        sum(
            item["unmet_demand_kw"]
            for item in dispatch
        ),
        2,
    )

    return {

        "summary": {

            "total_diesel_liters":
                total_diesel,

            "average_renewable_percentage":
                average_renewable,

            "total_unmet_demand_kwh":
                total_unmet,

            "final_battery_soc_pct":
                dispatch[-1][
                    "battery_soc_pct"
                ],
        },

        "weather_and_generation":
            data.to_dict(
                orient="records"
            ),

        "dispatch":
            dispatch,
    }


@app.get("/api/forecast")
def forecast():

    # Generate historical synthetic data
    historical_data = generate_historical_data(
        days=90,
        seed=42,
    )

    # Train forecasting models
    forecaster = EnergyForecaster()

    forecaster.train(
        historical_data
    )

    # Generate simulated future conditions
    future_data = generate_station_data(
        seed=100,
    )

    # Generate 24-hour forecast
    forecast_data = forecaster.predict(
        future_data
    )

    return {
        "note": (
            "Forecast generated from "
            "synthetic historical data."
        ),
        "forecast":
            forecast_data.to_dict(
                orient="records"
            ),
    }


@app.get("/api/decision")
def decision():

    # Generate historical synthetic data
    historical_data = generate_historical_data(
        days=90,
        seed=42,
    )

    # Train ML forecasting models
    forecaster = EnergyForecaster()

    forecaster.train(
        historical_data
    )

    # Generate simulated future conditions
    future_data = generate_station_data(
        seed=100,
    )

    # Generate ML forecast
    forecast_data = forecaster.predict(
        future_data
    )

    # Prepare forecast for optimizer
    optimization_data = future_data.copy()

    optimization_data[
        "solar_available_kw"
    ] = forecast_data[
        "solar_forecast_kw"
    ]

    optimization_data[
        "wind_available_kw"
    ] = forecast_data[
        "wind_forecast_kw"
    ]

    optimization_data[
        "demand_kw"
    ] = forecast_data[
        "demand_forecast_kw"
    ]

    # Run optimization using ML forecast
    dispatch = optimize_dispatch(
        optimization_data,
        EnergyConfig(),
    )

    total_diesel = round(
        sum(
            item["diesel_fuel_liters"]
            for item in dispatch
        ),
        2,
    )

    total_unmet = round(
        sum(
            item["unmet_demand_kw"]
            for item in dispatch
        ),
        2,
    )

    average_renewable = round(
        sum(
            item["renewable_pct"]
            for item in dispatch
        )
        / len(dispatch),
        2,
    )

    return {

        "note": (
            "Optimization uses ML forecasts "
            "generated from synthetic data."
        ),

        "summary": {

            "average_renewable_percentage":
                average_renewable,

            "total_diesel_liters":
                total_diesel,

            "total_unmet_demand_kwh":
                total_unmet,

            "final_battery_soc_pct":
                dispatch[-1][
                    "battery_soc_pct"
                ],
        },

        "forecast":
            forecast_data.to_dict(
                orient="records"
            ),

        "dispatch":
            dispatch,
    }